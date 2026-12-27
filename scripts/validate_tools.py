#!/usr/bin/env python3
"""Tools are held to their own contract, not the dataset one.

Code has no chemistry, no cells and no deposit DOI, so running it through the
dataset schema would produce a record that is mostly "not applicable" and an
evidence layer that means nothing. What can be checked for a tool is different:
that it points at a real repository, that its purpose is written out, that any
dataset it claims to work with is actually in the catalogue, and that its
licence was machine-read rather than typed in by someone who might be wrong.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
doc = json.loads((ROOT / "docs/tools.json").read_text(encoding="utf-8"))
tools = doc["tools"]
records = {r["id"] for r in json.loads((ROOT / "docs/datasets.json").read_text(encoding="utf-8"))}
KINDS = {"Modelling", "Data processing", "Format reader", "Benchmark"}
errors, seen = [], set()

for t in tools:
    tid = t.get("id", "?")

    def bad(msg):
        errors.append(f"{tid}: {msg}")

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", str(tid)):
        bad("id must be lower-case kebab-case.")
    if tid in seen:
        bad("duplicate id.")
    seen.add(tid)
    if not str(t.get("name", "")).strip():
        bad("no name.")
    if not re.match(r"^https://", str(t.get("repo", ""))):
        bad("repo is not an https URL.")
    if t.get("kind") not in KINDS:
        bad(f"kind {t.get('kind')!r} is not one of {sorted(KINDS)}.")
    if len(str(t.get("purpose", "")).strip()) < 40:
        bad("purpose is missing or too short to tell a reader what the tool does.")
    paper = t.get("paper")
    if paper is not None and not re.match(r"^https://doi\.org/", str(paper)):
        bad("paper must be a https://doi.org/ link or null.")

    for ds in t.get("works_with", []):
        if ds not in records:
            bad(f"claims to work with {ds!r}, which is not a catalogue record.")

    # Licence must come from the machine, never from a person.
    for field in ("license", "licence", "license_spdx", "language"):
        if field in t:
            bad(f"carries a hand-entered {field}. Licence and language are written "
                "only by scripts/fetch_tool_metadata.py, into repo_metadata.")
    md = t.get("repo_metadata")
    if md is not None:
        status = md.get("status")
        if status not in {"verified", "stale", "not_github"}:
            bad(f"repo_metadata status {status!r} is not recognised.")
        if status == "verified":
            for field in ("checked_on", "source", "language"):
                if not md.get(field):
                    bad(f"repo_metadata is verified but has no {field}.")
            if not re.match(r"^https://api\.github\.com/", str(md.get("source", ""))):
                bad("repo_metadata source is not a GitHub API URL.")

if errors:
    print(f"Tools failed their contract ({len(tools)} tools):")
    for e in errors:
        print("  - " + e)
    sys.exit(1)

verified = sum(1 for t in tools if (t.get("repo_metadata") or {}).get("status") == "verified")
linked = sum(1 for t in tools if t.get("works_with"))
print(f"Tools pass: {len(tools)} tools, {verified} with machine-read repository metadata, "
      f"{linked} linked to catalogue records, "
      f"{sum(1 for t in tools if t.get('paper'))} with a paper.")
