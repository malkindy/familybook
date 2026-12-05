#!/usr/bin/env python3
"""Combined conditional requirement and isolated readiness acceptance."""
from dataclasses import replace
from types import SimpleNamespace
from familybook.production.artifact_inspection import ImageInspection, TotalInkCoverageEvidence
from familybook.production.compliance_checker import ProductionComplianceChecker
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.printer_marks import PrinterMarkObservation, PrinterMarksEvidence
from familybook.production.stroke_geometry_evidence import StrokeGeometryEvidence, StrokeMeasurement, STROKE_KINDS
from familybook.production.print_readiness import assess_print_readiness
from familybook.db.contracts import ProductionFindingHistoryRecord, ProductionEvaluationHistoryRecord


def main():
    sha = 'a'*64
    box = (0., 0., 600., 800.)
    base = dict(pdfx_version=None, encrypted=False, has_embedded_files=False,
        has_acroform=False, has_javascript=False, has_open_action=False, has_additional_actions=False,
        has_collection=False, three_d_annotation_count=0, movie_annotation_count=0,
        sound_annotation_count=0, screen_annotation_count=0, live_transparency_count=0,
        transfer_function_count=0, alternate_image_count=0, output_intent_count=1,
        embedded_icc=True, embedded_icc_sha256='b'*64, page_count=1,
        media_boxes=(box,), trim_boxes=(box,), bleed_boxes=(box,), fonts=(),
        image_artifact_sha256=sha, image_coverage_complete=True, image_inspection_issues=())
    codes = ('MINIMUM_IMAGE_DPI','MINIMUM_LINE_WIDTH','MAXIMUM_TOTAL_INK_COVERAGE','PRINTER_MARKS')
    props = tuple(ProductionPropertyRecord(code, group, typ, unit, value) for code,group,typ,unit,value in zip(codes,
        ('IMAGES','GEOMETRY','COLOR','FINISHING'), ('DECIMAL','DECIMAL','DECIMAL','ENUM'),
        ('dpi','pt','percent',None), (300., .25, 300., 'CROP_MARKS')))
    tac = TotalInkCoverageEvidence(artifact_sha256=sha, source='synthetic fixture', tool_version='test',
        configuration='synthetic CMYK', output_condition='synthetic output', created_at='2026-10-17T00:00:00Z',
        limit_percent=300., observed_max_percent=290., uncertainty_percent=1., coverage_complete=True,
        authoritative=True, evidence_integrity_reference='synthetic-only')
    marks = PrinterMarksEvidence(sha, (PrinterMarkObservation(1,'CROP',True,True,True),
        PrinterMarkObservation(1,'REGISTRATION',False,None,True)), (1,), True, True)
    def stroke(width):
        return StrokeGeometryEvidence(sha,'FAMILYBOOK_RENDER_GEOMETRY',tuple(StrokeMeasurement(k,width,True) for k in sorted(STROKE_KINDS)))
    def check(label, properties, expected, readiness, *, dpi=300., ink=tac, line=stroke(.3), mark=marks, digest=sha):
        profile = ProductionProfileDefinition('Conditional acceptance',None,None,properties)
        inspection = SimpleNamespace(**base, images=(ImageInspection(page_number=1,pixel_width=1200,pixel_height=1200,effective_dpi_x=dpi,effective_dpi_y=dpi),), total_ink_coverage_evidence=ink)
        result = ProductionComplianceChecker().check(profile,inspection,artifact_sha256=digest,stroke_evidence=line,printer_marks_evidence=mark)
        findings = [f for f in result.findings if f.requirement_code in codes]
        assert len(findings)==len(expected), (label,findings)
        assert {f.requirement_code:f.status for f in findings}==expected,(label,findings)
        assert all(f.blocks_approval==(f.status!='PASS') for f in findings)
        if findings:
            records=tuple(ProductionFindingHistoryRecord(i,1,f.requirement_code,f.status,f.severity,f.blocks_approval,None,None,None,'PREFLIGHT',None,f.message,'now') for i,f in enumerate(findings,1))
            evaluation=ProductionEvaluationHistoryRecord(1,3,'PASS','Test','1','now','profile',None,records)
            actual=assess_print_readiness(artifact_id=3,profile=profile,evaluation=evaluation,artifact_verified=True,evaluation_profile_verified=True,coverage_verified=True)
            assert actual.status==readiness,(label,actual)
        print('[PASS]',label)
    p,n,f='PASS','NOT_EVALUATED','FAIL'
    check('Omitted requirements despite supplied evidence',(),{},None)
    check('Combined partial stroke coverage',props,dict(zip(codes,(p,n,p,p))),'INCOMPLETE')
    check('All applicable evidence except optional stroke',tuple(x for x in props if x.code!=codes[1]),dict(zip((codes[0],codes[2],codes[3]),(p,p,p))),'READY')
    check('Missing evidence',props,dict(zip(codes,(n,n,n,n))),'INCOMPLETE',digest='c'*64,ink=None,line=None,mark=None)
    check('Confirmed image and stroke violations override incomplete TAC',props,dict(zip(codes,(f,f,n,p))),'NOT_READY',dpi=299.,line=stroke(.2),ink=None)
    check('Confirmed TAC violation despite partial coverage',props,dict(zip(codes,(p,n,f,p))),'NOT_READY',ink=replace(tac,observed_max_percent=320.,coverage_complete=False))
    check('Non-authoritative TAC cannot approve',props,dict(zip(codes,(p,n,n,p))),'INCOMPLETE',ink=replace(tac,authoritative=False))
    check('Wrong artifact evidence',props,dict(zip(codes,(n,n,n,n))),'INCOMPLETE',digest='c'*64)
    print('[PASS] PD-06E5-E6 consolidated conditional requirements acceptance')

if __name__=='__main__':
    main()
