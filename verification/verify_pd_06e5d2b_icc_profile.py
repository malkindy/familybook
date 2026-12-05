#!/usr/bin/env python3
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from familybook.production.pdf_icc_profile import validate_icc_profile

# Minimal binary envelope, not a functional colour transform.
data = bytearray(152)
struct.pack_into('>I', data, 0, len(data))
data[8] = 4
data[12:24] = b'prtrCMYKLab '
data[36:40] = b'acsp'
struct.pack_into('>I4sII', data, 128, 1, b'desc', 144, 8)
assert not validate_icc_profile(bytes(data), 4)
for offset, replacement in [(0,b'\0'*4),(8,b'\x09'),(12,b'link'),(16,b'xxxx'),(20,b'xxxx'),(36,b'xxxx'),(128,b'\xff'*4),(136,b'\0'*4),(140,b'\xff'*4)]:
    bad = data.copy()
    bad[offset:offset+len(replacement)] = replacement
    assert validate_icc_profile(bytes(bad), 4), offset
assert validate_icc_profile(bytes(data), 3)
assert validate_icc_profile(bytes(data), None)
assert validate_icc_profile(bytes(data[:128]), 4)
print('[PASS] ICC binary envelope validation')
import pikepdf
from familybook.production.pdf_output_intent import inspect_output_intents
with pikepdf.Pdf.new() as pdf:
    profile = pdf.make_stream(bytes(data))
    profile.N = 4
    pdf.Root.OutputIntents = pikepdf.Array([pikepdf.Dictionary(S=pikepdf.Name('/GTS_PDFX'), OutputConditionIdentifier=pikepdf.String('Test'), DestOutputProfile=profile)])
    assert inspect_output_intents(pdf.Root).icc_validation_issues == ()
    profile.N = 3
    assert inspect_output_intents(pdf.Root).icc_validation_issues
    del pdf.Root.OutputIntents
    assert inspect_output_intents(pdf.Root).icc_validation_issues is None
print('[PASS] PD-06E5-D2B ICC output intent integration')
