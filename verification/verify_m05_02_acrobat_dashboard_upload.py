#!/usr/bin/env python3
"""FB-M05-02B3B: dashboard import wiring smoke verification."""
from pathlib import Path
from jinja2 import Environment
root = Path(__file__).resolve().parents[1]
route = (root / 'web/routes/publication.py').read_text()
template = (root / 'web/templates/publication/index.html').read_text()
Environment().parse(template)
assert '@publication.post("/production/import-acrobat-report")' in route
assert 'GetProductionArtifactRequest(artifact_id)' in route
assert 'AcrobatPreflightImportService(' in route
assert 'ListPreflightFindingsRequest(run.production_preflight_run_id)' in route
assert 'TemporaryDirectory(' in route
assert 'operator_confirmed") != "yes"' in route
assert 'enctype="multipart/form-data"' in template
assert 'name="report_pdf"' in template
assert 'name="operator_confirmed"' in template
assert 'name="known_wrong_document"' in template
assert 'name="filename_difference_confirmed"' in template
assert 'name="filename_difference_explanation"' in template
assert '{{ artifact.filename }}' in template
assert 'known_wrong_document=known_wrong_document' in route
assert 'filename_difference_confirmed=filename_difference_confirmed' in route
assert 'filename_difference_explanation=filename_difference_explanation' in route
assert 'finding.original_message' in template
assert 'finding.affected_pages' in template
assert 'read_profile_comparison_attestation(' in route
assert 'preflight_profile_comparisons=preflight_profile_comparisons' in route
assert 'profile_evidence.profile_comparison' in template
assert 'Preflight profile mismatch:' in template
assert 'Historical profile comparison: unavailable' in template

# Verify actual dashboard rendering for matching and mismatching profiles.
start = template.index("{% set profile_evidence =")
end = template.index("<p>Executed (UTC):", start)
fragment = Environment().from_string(template[start:end])

run = {"production_preflight_run_id": 1}

for outcome, warning_expected in (("MATCH", False), ("MISMATCH", True)):
    evidence = {
        "configured_preflight_profile": "Configured profile",
        "acrobat_reported_profile": "Reported profile",
        "profile_comparison": outcome,
    }
    html = fragment.render(
        run=run,
        preflight_profile_comparisons={1: evidence},
    )
    assert f"<strong>{outcome}</strong>" in html
    assert ("Preflight profile mismatch:" in html) == warning_expected
    assert "Configured profile" in html
    assert "Reported profile" in html
    print(f"[PASS] Dashboard renders {outcome} correctly")

print('[PASS] Acrobat dashboard upload, confirmation and findings wiring')
