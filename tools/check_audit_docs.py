"""Read-only documentation policy checks; no network or publication."""
from pathlib import Path
import re
import sys

def check(root):
    errors = []
    docs = root / "docs"
    policy = (docs / "AUDIT-GOVERNANCE.md").read_text(encoding="utf-8")
    roadmap = (docs / "ROADMAP.md").read_text(encoding="utf-8")
    for term in ("AdSense alene", "Kladde-først", "Verificeret"):
        if term not in policy:
            errors.append("Missing policy: " + term)
    if "AUDIT-GOVERNANCE.md" not in roadmap:
        errors.append("Roadmap missing governance link")
    if "hybridmodel: Google AdSense" in roadmap:
        errors.append("Conflicting monetization policy")
    unified = docs / "UNIFIED-90-DAY-EXECUTION-PLAN.md"
    if unified.exists():
        body = unified.read_text(encoding="utf-8")
        count = re.search(r"26 af (\d+) punkter", roadmap)
        old = re.search(r"\x60ROADMAP.md\x60\): (\d+) tekniske", body)
        if count and old and count.group(1) != old.group(1):
            errors.append("Roadmap item count mismatch")
    return errors

if __name__ == "__main__":
    errors = check(Path(__file__).resolve().parents[1])
    for error in errors:
        print(error)
    print("FAIL" if errors else "PASS")
    sys.exit(bool(errors))
