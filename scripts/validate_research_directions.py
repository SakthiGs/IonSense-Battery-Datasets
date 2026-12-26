"""Check that every published research direction still says what it is.

These pages make claims about open problems, and a claim travels further than the
page it is on. Each one must carry its evidence tier and the sentence that says the
tier is not a novelty claim; if a page ever loses that, this fails.

Run: python scripts/validate_research_directions.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "docs" / "research-directions"
DASHBOARD = ROOT / "docs" / "index.html"
SITEMAP = ROOT / "docs" / "sitemap.xml"

REQUIRED = [
    "Source-supported research direction",   # never "verified gap"
    "Neither tier means the direction is novel",
    "would require experiments",
]
FORBIDDEN = [
    "verified gap",
    "novel research gap",
    "nobody has",
    "has never been studied",
]


def ledger():
    src = DASHBOARD.read_text(encoding="utf-8")
    marker = "const REVIEWED_RESEARCH_GAPS = "
    start = src.index(marker) + len(marker)
    depth, end = 0, start
    while end < len(src):
        if src[end] == "{":
            depth += 1
        elif src[end] == "}":
            depth -= 1
            if depth == 0:
                break
        end += 1
    return json.loads(src[start:end + 1])


def main():
    entries = ledger()
    errors = []
    if not PAGES.is_dir():
        print("No research-direction pages found; run node scripts/build_seo_pages.mjs", file=sys.stderr)
        return 1
    pages = sorted(p for p in PAGES.glob("*/index.html"))
    if len(pages) != len(entries):
        errors.append(f"{len(entries)} reviewed directions but {len(pages)} pages; regenerate.")

    sitemap = SITEMAP.read_text(encoding="utf-8")
    for page in pages:
        html = page.read_text(encoding="utf-8")
        name = page.parent.name
        for phrase in REQUIRED:
            if phrase not in html:
                errors.append(f"{name}: missing required wording {phrase!r}")
        for phrase in FORBIDDEN:
            if re.search(re.escape(phrase), html, re.I):
                errors.append(f"{name}: claims more than the evidence supports ({phrase!r})")
        if not re.search(r"Evidence E[12]\b", html):
            errors.append(f"{name}: no evidence tier stated")
        if f"research-directions/{name}/" not in sitemap:
            errors.append(f"{name}: not listed in the sitemap")
    if "research-directions/" not in (ROOT / "docs" / "index.html").read_text(encoding="utf-8"):
        errors.append("The dashboard does not link to the research directions.")

    if errors:
        print("Research direction pages are not safe to publish:", file=sys.stderr)
        for e in errors[:25]:
            print("  - " + e, file=sys.stderr)
        if len(errors) > 25:
            print(f"  ... and {len(errors) - 25} more", file=sys.stderr)
        return 1
    tiers = {}
    for v in entries.values():
        tiers[v["evidence_level"]] = tiers.get(v["evidence_level"], 0) + 1
    print(f"{len(pages)} research directions published, every one stating its tier: "
          + ", ".join(f"{n} {t}" for t, n in sorted(tiers.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
