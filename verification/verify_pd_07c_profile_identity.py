from dataclasses import replace
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from familybook.production.model import ProductionProfileDefinition, ProductionPropertyRecord
from familybook.production.profile_identity import profile_requirements_reference as ref

p = ProductionPropertyRecord("DPI", "IMAGE", "INTEGER", "dpi", 300)
q = ProductionPropertyRecord("STANDARD", "PDF", "TEXT", None, "PDF/X-4")
profile = ProductionProfileDefinition("Test", None, "Printer", (p, q))
original = ref(1, profile)
assert original == ref(1, replace(profile, properties=(q, p)))
assert original != ref(2, profile)
assert original != ref(1, replace(profile, properties=(replace(p, value=301), q)))
assert original != ref(1, replace(profile, properties=(p,)))
assert original != ref(1, replace(profile, printer_name="Other"))
assert original != "Current publication profile #1: Test"
for invalid in ((p, p), (replace(p, value=float("nan")),)):
    try:
        ref(1, replace(profile, properties=invalid))
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid profile accepted")
print("[PASS] PD-07C profile identity, order independence, currency and invalid input")
