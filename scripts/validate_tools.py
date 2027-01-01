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

    # A tool-dataset association is a claim about what the tool supports, so it may not
    # rest on a shared programme or a guessed file format. It is recorded only where the
    # tool's own documentation names the dataset, and the evidence must travel with it.
    BASES = {"named_in_tool_docs"}
    links = t.get("works_with", []) or []
    for ds in links:
        if ds not in records:
            bad(f"claims to work with {ds!r}, which is not a catalogue record.")
    if len(set(links)) != len(links):
        bad("works_with repeats a record.")
    ev = ("works_with_basis", "works_with_source", "works_with_checked_on", "works_with_note")
    if links:
        if t.get("works_with_basis") not in BASES:
            bad(f"works_with needs works_with_basis, one of {sorted(BASES)}.")
        src = str(t.get("works_with_source", ""))
        if not src.startswith("https://"):
            bad("works_with needs works_with_source, an https link to the documentation that "
                "names the datasets.")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(t.get("works_with_checked_on", ""))):
            bad("works_with needs works_with_checked_on as an ISO date.")
        if len(str(t.get("works_with_note", "")).strip()) < 60:
            bad("works_with needs works_with_note saying what the documentation names and how "
                "it was matched to catalogue records.")
    else:
        for field in ev:
            if field in t:
                bad(f"carries {field} but claims no works_with associations.")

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
            for field in ("checked_on", "source"):
                if not md.get(field):
                    bad(f"repo_metadata is verified but has no {field}.")
            src = str(md.get("source", ""))
            if not re.match(r"^https://(api\.github\.com/|gitlab\.com/api/v4/)", src):
                bad("repo_metadata source is not a GitHub or GitLab API URL.")
            # GitHub reports a language and an SPDX id; GitLab's project endpoint reports
            # neither, so a verified record must carry a licence under whichever name its
            # host uses, and only GitHub records are required to name a language.
            if src.startswith("https://api.github.com/") and not md.get("language"):
                bad("repo_metadata is verified from GitHub but has no language.")
            if md.get("license_spdx") and md.get("license_name"):
                bad("repo_metadata carries both license_spdx and license_name; "
                    "record the identifier the host actually returned, not both.")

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
