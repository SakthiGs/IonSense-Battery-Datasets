#!/usr/bin/env python3
"""Every place that states the catalogue's size must agree with datasets.json.

The generated pages recompute their own counts, so they never drift. The banner,
the two alt texts, the README and the Phase 2 scope note are written by hand, and
they are what went stale: the page said 170 while the README and both alt texts
still said 139, three months of growth out of date. This check fails the build
rather than leaving a visitor to find the mismatch.
"""
import json, re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
records = json.loads((ROOT / "docs/datasets.json").read_text(encoding="utf-8"))
n = len(records)
counts = collections.Counter(r["category"] for r in records)
cats = len(counts)
errors = []


def need(path, text, what):
    body = (ROOT / path).read_text(encoding="utf-8")
    if text not in body:
        errors.append(f"{path}: {what} does not state {n} resources.\n    expected to find: {text!r}")


need("docs/index.html", f"{n} indexed research resources across {cats} research categories",
     "the social-card alt text and the banner alt text")
need("README.md", f"![IonSense — Battery Research Dataset Finder: {n} indexed resources in {cats} categories]",
     "the banner alt text")
need("README.md", f"**{n} entries in {cats} research categories**", "the index summary")

scope = json.loads((ROOT / "docs/phase2_all_resources.json").read_text(encoding="utf-8"))
if not scope.get("scope_note", "").startswith(f"{n} indexed research resources"):
    errors.append(f"docs/phase2_all_resources.json: scope_note does not open with {n} indexed research resources.")

# The README category table is a second copy of the catalogue's shape, so it is
# checked row by row rather than only on its total.
readme = (ROOT / "README.md").read_text(encoding="utf-8")
table = re.search(r"\| Category \| Entries \|\n\|---\|---:\|\n((?:\|.*\n)+)", readme)
if not table:
    errors.append("README.md: the category table is missing.")
else:
    stated = {}
    for line in table.group(1).splitlines():
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) != 2 or "**Total**" in cells[0]:
            continue
        stated[cells[0]] = int(cells[1])
    for cat, want in sorted(counts.items()):
        if stated.get(cat) != want:
            errors.append(f"README.md: category table says {cat} = {stated.get(cat)}, catalogue has {want}.")
    for cat in stated:
        if cat not in counts:
            errors.append(f"README.md: category table lists {cat}, which no record uses.")
    if f"| **Total** | **{n}** |" not in table.group(0):
        errors.append(f"README.md: category table total is not {n}.")

# CITATION.cff is the one stated-count surface this check did not cover, and it is the
# one that went furthest out of date: it still described 109 resources across nine
# categories while the catalogue held 187 across 15, so anyone citing IonSense was
# citing a description of a catalogue 40% smaller than the one they used. The release
# version is cross-checked too, so the cff, the on-page citation and the BibTeX block
# can never disagree about which version is being cited.
cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
if f"{n} resources across {cats} categories" not in cff:
    errors.append(f"CITATION.cff: the abstract does not state {n} resources across {cats} categories.")
m = re.search(r"^version: (\S+)", cff, re.M)
if not m:
    errors.append("CITATION.cff: no version field.")
else:
    ver = m.group(1)
    page = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    if f"(v{ver}) [Software and metadata catalogue]" not in page:
        errors.append(f"docs/index.html: the citation does not state v{ver}, which CITATION.cff declares.")
    if f"version      = {{{ver}}}" not in page:
        errors.append(f"docs/index.html: the BibTeX block does not state version {ver}.")
    # The README carries a fourth copy of the citation. It was missed when this check
    # was first extended, and it promptly went stale: CITATION.cff and the page moved
    # to v1.1.0 while the README still cited v1.0.0 and the superseded version DOI.
    if f"*IonSense: Battery Research Dataset Finder* (v{ver})" not in readme:
        errors.append(f"README.md: the citation does not state v{ver}, which CITATION.cff declares.")
    if f"version      = {{{ver}}}" not in readme:
        errors.append(f"README.md: the BibTeX block does not state version {ver}.")
    stale = "10.5281/zenodo.24902450"
    for f in ("README.md", "docs/index.html", "CITATION.cff"):
        if stale in (ROOT / f).read_text(encoding="utf-8"):
            errors.append(f"{f}: still cites the superseded v1.0.0 version DOI {stale}; "
                          "cite the concept DOI so the reference follows the newest archive.")

# The README landing table states coverage figures and a validator count. Those are the
# first numbers a visitor reads, so they are the worst ones to let rot -- and this file
# has now found stale catalogue totals in the README three separate times, in places a
# string-specific check did not cover. These are derived from the data every run.
lic = sum(1 for d in records if d.get("license"))
doi = sum(1 for d in records if d.get("doi"))
# The dashboard counts a linked publication only when it is distinct from the record's
# own URL: three records point their paper link back at themselves, which is not a
# publication a reader can follow. Counting the raw field instead gave 98 here against
# the page's 95 -- the same catalogue contradicting itself in two places. This mirrors
# paperOf() in docs/index.html, so the two cannot drift apart again.
def _http(value):
    text = str(value or "").strip()
    return text if text.startswith(("http://", "https://")) else ""

def _linked_publication(d):
    # paperOf(): first usable http link, but only if it is not the record's own URL
    link = _http(d.get("paper_url")) or _http(d.get("paper"))
    if link and link != d.get("url"):
        return True
    # the page falls through to the source type even when paperOf() came back empty
    return str(d.get("source_type") or "").startswith("publication")

paper = sum(1 for d in records if _linked_publication(d))
passports = len(json.loads((ROOT / "docs/readiness_passports.json").read_text(encoding="utf-8"))["passports"])
gaps = sum(1 for d in records if not d.get("license"))
checks = len(list((ROOT / "scripts").glob("validate_*.py"))) + 1  # + build_seo_pages --check

for label, value in (("Licence recorded", lic), ("DOI recorded", doi),
                     ("Linked publication", paper), ("Data Readiness Passport", passports)):
    if f"| {label} | **{value} of {n}**" not in readme:
        errors.append(f"README.md: the landing table does not state {label.lower()} as {value} of {n}.")
if f"| Checked in CI | **{checks} validators**" not in readme:
    errors.append(f"README.md: the landing table does not state {checks} validators.")
if f"names all {gaps} records still missing one" not in readme:
    errors.append(f"README.md: the landing text does not state {gaps} records missing a licence.")

# A catch-all for the drift this check kept missing: a catalogue total written in front of
# a noun that means "catalogue record". Per-dataset cell counts are a different thing and
# are left alone, so the nouns are listed rather than guessed at.
#
# Two kinds of line are exempt, both deliberately narrow. A line carrying a date is a
# historical statement, and history is allowed to report the total as it stood then --
# "extended to all 109 records on 5 December 2026" is true and must not be rewritten to
# 187. And the licence-gap sentence states a subset, not a total, and has its own check
# directly above.
DATED = re.compile(r"\b\d{1,2} (?:January|February|March|April|May|June|July|August|September"
                   r"|October|November|December) \d{4}\b")
SUBSET = "records still missing one"
COUNT_CLAIM = re.compile(r"\*{0,2}(\d{2,4})\*{0,2}\s+(records|resources|passports|cohorts"
                         r"|indexed resources)\b")
for line in readme.splitlines():
    if DATED.search(line) or SUBSET in line:
        continue
    for num, noun in COUNT_CLAIM.findall(line):
        if int(num) != n:
            errors.append(f"README.md: says {num} {noun}; the catalogue holds {n}.")
if errors:
    print(f"Stated counts disagree with the catalogue ({n} resources):")
    for e in errors:
        print("  - " + e)
    sys.exit(1)
print(f"Stated counts agree with the catalogue: {n} resources across {cats} categories.")
