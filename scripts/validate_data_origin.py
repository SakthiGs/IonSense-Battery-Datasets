#!/usr/bin/env python3
"""Whether a dataset is original measurement is a claim, so it needs evidence.

This matters beyond bookkeeping. If a benchmark trains on one catalogue record
and tests on another, and the second re-publishes or is derived from the first,
the result is contaminated and the number means nothing. Public battery indexes
list both records side by side with no indication that they share cells, so the
mistake is easy and invisible.

A record is only marked as something other than original measurement when the
source says so, or when another record it is tied to does. The default is
not_assessed, which says nobody checked, rather than claiming the data is
original.
"""
import json, re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
records = json.loads((ROOT / "docs/datasets.json").read_text(encoding="utf-8"))
ORIGINS = {"original_measurement", "republished", "derived", "aggregated",
           "synthetic", "not_assessed"}
NEEDS_EVIDENCE = {"republished", "derived", "aggregated", "synthetic", "original_measurement"}
errors = []

for r in records:
    rid = r.get("id", "?")
    origin = r.get("data_origin")
    if origin not in ORIGINS:
        errors.append(f"{rid}: data_origin {origin!r} is not one of {sorted(ORIGINS)}.")
        continue
    if origin == "not_assessed":
        for field in ("origin_note", "origin_evidence_url"):
            if r.get(field):
                errors.append(f"{rid}: is not_assessed but carries {field}. "
                              "Say what was found, or say nothing.")
        continue
    note = str(r.get("origin_note", "")).strip()
    if len(note) < 30:
        errors.append(f"{rid}: data_origin is {origin!r} but origin_note is missing or too short "
                      "to tell a reader what was found.")
    url = r.get("origin_evidence_url")
    if url is not None and not re.match(r"^https://", str(url)):
        errors.append(f"{rid}: origin_evidence_url is not an https URL.")
    # A claim that data IS original is the strongest claim of all, so it needs a source.
    if origin == "original_measurement" and not url:
        errors.append(f"{rid}: claims original measurement with no evidence URL. "
                      "Absence of a re-publication note is not evidence of originality.")

if errors:
    print(f"Data-origin claims failed ({len(records)} records):")
    for e in errors:
        print("  - " + e)
    sys.exit(1)

c = collections.Counter(r["data_origin"] for r in records)
flagged = len(records) - c["not_assessed"]
print(f"Data origin: {flagged} of {len(records)} records are recorded as something other than "
      f"original measurement ("
      + ", ".join(f"{v} {k}" for k, v in sorted(c.items()) if k != "not_assessed")
      + f"); {c['not_assessed']} not assessed.")
