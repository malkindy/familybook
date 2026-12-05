#!/usr/bin/env python3
"""Retained report integrity is distinct from source PDF identity."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from familybook.production.acrobat_preflight_evidence_storage import (
    verify_retained_report_integrity, read_profile_comparison_attestation,
)

with TemporaryDirectory() as directory:
    root = Path(directory)
    folder = root / 'production/preflight'
    folder.mkdir(parents=True)
    report = folder / ('acrobat-' + 'a' * 32 + '.pdf')
    data = b'%PDF-1.6\ncontrolled integrity fixture'
    report.write_bytes(data)
    ref = report.relative_to(root).as_posix()
    digest = hashlib.sha256(data).hexdigest()
    report.with_suffix('.attestation.json').write_text(json.dumps({
        'retained_report_reference': ref, 'retained_report_sha256': digest,
        'profile_comparison': 'MATCH',
    }))
    assert verify_retained_report_integrity(root, ref, digest)
    assert read_profile_comparison_attestation(root, ref, digest)['profile_comparison'] == 'MATCH'
    assert not verify_retained_report_integrity(root, ref, None)
    assert not verify_retained_report_integrity(root, str(report), digest)
    assert not verify_retained_report_integrity(root, 'production/preflight/../preflight/' + report.name, digest)
    report.write_bytes(data + b'changed')
    assert not verify_retained_report_integrity(root, ref, digest)
    assert read_profile_comparison_attestation(root, ref, digest) is None
    report.unlink()
    assert not verify_retained_report_integrity(root, ref, digest)
    target = root / 'target.pdf'
    target.write_bytes(data)
    report.symlink_to(target)
    assert not verify_retained_report_integrity(root, ref, digest)
    report.unlink()
    report.write_bytes(data)
    moved = root / 'moved'
    folder.rename(moved)
    folder.symlink_to(moved, target_is_directory=True)
    assert not verify_retained_report_integrity(root, ref, digest)
print('[PASS] PD-07D retained report integrity and historical comparison safeguards')
