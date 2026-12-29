#!/usr/bin/env python3
"""Keep the licence-gap worklist in step with the catalogue.

The worklist was written by hand, with the landing page and the specific reason each
record could not be read automatically, so it is worth keeping. What it cannot be is
a snapshot that quietly rots: a reader who trusts it needs it to list today's gaps,
not November's. This check fails if the table and `datasets.json` disagree in either
direction, so filling a licence in forces the row out and adding an unlicensed record
forces a row in.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs/curation/LICENCE_GAPS.md"

records = json.loads((ROOT / "docs/datasets.json").read_text(encoding="utf-8"))
actual = {d["id"] for d in records if not d.get("license")}
listed = set(re.findall(r"^\| `([^`]+)`", DOC.read_text(encoding="utf-8"), re.M))

errors = []
for missing in sorted(actual - listed):
    errors.append(f"{missing}: has no licence but is not listed in {DOC.name}.")
for extra in sorted(listed - actual):
    errors.append(f"{extra}: listed in {DOC.name} but now has a licence; remove the row.")

if errors:
    print(f"Licence-gap worklist disagrees with the catalogue ({len(actual)} gaps):")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print(f"Licence-gap worklist matches the catalogue: {len(actual)} records listed, none missing.")
