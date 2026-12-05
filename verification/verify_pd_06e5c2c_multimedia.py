#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import pikepdf
from familybook.production.pdf_structural_inspection import inspect_structural_objects

with pikepdf.Pdf.new() as pdf:
    page = pdf.add_blank_page()
    assert inspect_structural_objects(pdf.Root).multimedia_object_count == 0
    for subtype in ('3D', 'Movie', 'Sound', 'Screen', 'RichMedia'):
        page.obj['/Annots'] = pikepdf.Array([pikepdf.Dictionary(Subtype=pikepdf.Name('/'+subtype))])
        result = inspect_structural_objects(pdf.Root)
        assert result.multimedia_object_count == 1 and not result.issues, result
    del page.obj['/Annots']
    for action in ('Movie', 'Sound', 'Rendition', 'RichMediaExecute', 'GoTo3DView'):
        nested = pdf.make_indirect(pikepdf.Dictionary(S=pikepdf.Name('/'+action)))
        page.obj['/AA'] = pikepdf.Dictionary(O=pikepdf.Dictionary(S=pikepdf.Name('/Named'), Next=nested), C=nested)
        result = inspect_structural_objects(pdf.Root)
        assert result.multimedia_object_count == 1 and not result.issues, result
    del page.obj['/AA']
    page.obj['/Annots'] = pikepdf.Array([pikepdf.Dictionary(RichMediaContent=pikepdf.Dictionary())])
    assert inspect_structural_objects(pdf.Root).multimedia_object_count == 1
print('[PASS] PD-06E5-C2C multimedia inventory')
