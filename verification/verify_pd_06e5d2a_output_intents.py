#!/usr/bin/env python3
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import pikepdf
from familybook.production.pdf_output_intent import inspect_output_intents

with pikepdf.Pdf.new() as pdf:
    pdf.add_blank_page()
    inspect = lambda: inspect_output_intents(pdf.Root)
    assert inspect().count == 0 and not inspect().issues
    other = pikepdf.Dictionary(S=pikepdf.Name('/GTS_PDFA1'))
    data = b'test profile bytes (not a valid ICC profile)'
    target = pikepdf.Dictionary(S=pikepdf.Name('/GTS_PDFX'), OutputConditionIdentifier=pikepdf.String('Test'), DestOutputProfile=pdf.make_stream(data))
    pdf.Root.OutputIntents = pikepdf.Array([other, target])
    result = inspect()
    assert result.count == 2 and result.pdfx_count == 1 and not result.issues, result
    assert result.identifier == 'Test' and result.embedded_icc
    assert result.size == len(data) and result.sha256 == hashlib.sha256(data).hexdigest()
    pdf.Root.OutputIntents = pikepdf.Array([other])
    assert inspect().pdfx_count == 0 and not inspect().embedded_icc
    pdf.Root.OutputIntents = pikepdf.Array([target, target])
    assert inspect().issues and not inspect().embedded_icc
    pdf.Root.OutputIntents = pikepdf.Dictionary()
    assert inspect().issues
    pdf.Root.OutputIntents = pikepdf.Array([42, target])
    assert inspect().issues and inspect().embedded_icc
    target.DestOutputProfile = pikepdf.String('invalid')
    pdf.Root.OutputIntents = pikepdf.Array([target])
    assert inspect().issues and not inspect().embedded_icc
print('[PASS] PD-06E5-D2A output intent inventory')
