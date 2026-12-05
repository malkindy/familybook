#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import pikepdf
from familybook.production.pdf_structural_inspection import inspect_structural_objects

with pikepdf.Pdf.new() as pdf:
    page = pdf.add_blank_page()
    clean = inspect_structural_objects(pdf.Root)
    assert not any((clean.has_embedded_files, clean.has_javascript, clean.has_additional_actions, clean.transfer_function_count, clean.alternate_image_count, clean.issues)), clean
    print('[PASS] Clean catalog')
    page.obj['/AA'] = pikepdf.Dictionary(O=pikepdf.Dictionary(S=pikepdf.Name('/JavaScript'), JS=pikepdf.String('')))
    page.obj['/AF'] = pikepdf.Array([pikepdf.Dictionary(Type=pikepdf.Name('/Filespec'), EF=pikepdf.Dictionary())])
    form = pdf.make_stream(b'')
    form['/Subtype'] = pikepdf.Name('/Form')
    form['/Resources'] = pikepdf.Dictionary(ExtGState=pikepdf.Dictionary(GS=pikepdf.Dictionary(TR2=pikepdf.Name('/Default'))), XObject=pikepdf.Dictionary(Im=pikepdf.Dictionary(Subtype=pikepdf.Name('/Image'), Alternates=pikepdf.Array())))
    page.obj['/Resources'] = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Fm=form, Alias=form))
    result = inspect_structural_objects(pdf.Root)
    assert result.has_embedded_files and result.has_javascript and result.has_additional_actions, result
    assert result.transfer_function_count == result.alternate_image_count == 1, result
    assert not result.issues, result
    print('[PASS] Nested resources, actions, attachments and shared references')
print('[PASS] PD-06E5-C2A structural inventory')
