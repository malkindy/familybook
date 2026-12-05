#!/usr/bin/env python3
"""E5D real Prince probe: render configured marks and report inspection gaps."""
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import pikepdf
from familybook.publisher.production_stylesheet_builder import ProductionStylesheetBuilder
from familybook.production.printer_marks import resolve_printer_marks
from familybook.production.printer_marks_inspector import inspect_printer_marks
from familybook.production.printer_marks_evaluator import evaluate_printer_marks


def main():
    prince = shutil.which('prince')
    if prince is None:
        raise RuntimeError('Prince executable not found')
    print(subprocess.check_output([prince, '--version'], text=True).strip())
    gaps = []
    with TemporaryDirectory(prefix='fb-e5d-') as tmp:
        root = Path(tmp)
        for bleed in (0, 3):
            for mode in ('NONE', 'CROP_MARKS', 'REGISTRATION_MARKS', 'CROP_AND_REGISTRATION_MARKS'):
                values = [SimpleNamespace(code='PRINTER_MARKS', value_text=mode)]
                values.extend(SimpleNamespace(code='BLEED_' + side, value_decimal=float(bleed))
                              for side in ('TOP', 'RIGHT', 'BOTTOM', 'LEFT'))
                css = ProductionStylesheetBuilder().build(SimpleNamespace(values=tuple(values)))
                html = root / 'probe.html'
                pdf = root / 'probe.pdf'
                html.write_text('<html><head><style>@page{size:A4;margin:20mm;}' + css +
                                '</style></head><body>Printer marks probe</body></html>', encoding='utf-8')
                subprocess.run([prince, str(html), '-o', str(pdf)], check=True)
                digest = sha256(pdf.read_bytes()).hexdigest()
                with pikepdf.Pdf.open(pdf) as doc:
                    assert len(doc.pages) == 1
                    page = doc.pages[0]
                    # PDF defaults: CropBox -> MediaBox; TrimBox and BleedBox -> CropBox.
                    media = tuple(float(v) for v in page.mediabox)
                    crop = tuple(float(v) for v in page.cropbox)
                    trim = tuple(float(v) for v in page.obj['/TrimBox']) if '/TrimBox' in page.obj else crop
                    bleedbox = tuple(float(v) for v in page.obj['/BleedBox']) if '/BleedBox' in page.obj else crop
                    print('Explicit boxes:', {name: name in page.obj for name in
                                              ('/TrimBox', '/BleedBox')})
                    assert abs(trim[2]-trim[0]-210*72/25.4) < 0.2, trim
                    assert abs(trim[3]-trim[1]-297*72/25.4) < 0.2, trim
                    for outer, inner in ((media, bleedbox), (bleedbox, trim)):
                        assert all(outer[i] <= inner[i]+0.06 for i in (0,1))
                        assert all(outer[i] >= inner[i]-0.06 for i in (2,3))
                    print(f'\n{mode}, bleed={bleed} mm: Media={media}, Trim={trim}, Bleed={bleedbox}')
                    ops = list(pikepdf.parse_content_stream(page))
                    print('Operators:', ' '.join(str(op.operator) for op in ops))
                    for op in ops:
                        if str(op.operator) in ('m','l','c','w','S'):
                            print(str(op.operator), tuple(float(v) for v in op.operands))
                evidence = inspect_printer_marks(pdf)
                status, detail = evaluate_printer_marks(resolve_printer_marks(mode).requirements,
                    evidence, artifact_sha256=digest, page_count=1)
                assert sha256(pdf.read_bytes()).hexdigest() == digest
                print('Observations:', [(o.kind,o.present) for o in evidence.observations])
                print('Inspection issues:', evidence.unsupported_configurations)
                print('Compliance:', status, detail)
                if status != 'PASS':
                    gaps.append((mode, bleed, status))
                print('[PASS] Trim dimensions, box containment and PDF integrity')
        print('\nInspection gaps:', gaps)
        if gaps:
            print('[INCOMPLETE] E5D printer marks inspection acceptance')
        else:
            print('[PASS] E5D printer marks inspection acceptance')


if __name__ == '__main__':
    main()
