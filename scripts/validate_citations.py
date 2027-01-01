#!/usr/bin/env python3
"""Check docs/citations.json against the catalogue.

The counts themselves come from OpenAlex and cannot be checked here. What can be
checked is that every record points at something real, says how it was matched,
and does not quietly claim more than a citation count can support.

The ``papers`` section is written by a workflow run rather than by hand, so its
absence is reported and tolerated; once present it is checked strictly.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def paper_key(p: dict) -> str:
    """The key the page's paperOf() builds, replicated exactly."""
    doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", (p.get("doi") or "").strip(), flags=re.I).lower()
    return doi or (p.get("title") or "").strip().lower()


def main() -> int:
    cites = json.loads((DOCS / "citations.json").read_text(encoding="utf-8"))
    datasets = json.loads((DOCS / "datasets.json").read_text(encoding="utf-8"))
    uses = json.loads((DOCS / "research_uses.json").read_text(encoding="utf-8")).get("datasets", {})

    ids = {d["id"] for d in datasets}
    known = {}
    for rec in uses.values():
        for p in rec.get("papers") or []:
            if p and p.get("title"):
                known.setdefault(paper_key(p), p)

    for field in ("source", "updated", "note", "datasets"):
        if field not in cites:
            fail(f"citations.json has no {field!r}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(cites.get("updated", ""))):
        fail(f"updated is not an ISO date: {cites.get('updated')!r}")


    ds = cites.get("datasets") or {}
    for key, rec in ds.items():
        if key not in ids:
            fail(f"datasets[{key}] is not a record in the catalogue")
        if not isinstance(rec.get("count"), int) or rec["count"] < 0:
            fail(f"datasets[{key}] has a count that is not a non-negative integer")
        if not str(rec.get("openalex", "")).startswith("https://openalex.org/"):
            fail(f"datasets[{key}] has no OpenAlex work id")

    papers = cites.get("papers")
    if papers is None:
        # Written by a workflow run, not by hand. Absence is tolerated; errors are not.
        if errors:
            print_errors()
            return 1
        print(
            f"OK citations: {len(ds)} datasets. No papers section yet — it is written by "
            "the update-citations workflow, which has not run since the fetcher was extended."
        )
        return 0

    # A citation count is attention and age. Once the fetcher has run, its note must not
    # let the number be read as a measure of quality.
    if "not quality" not in str(cites.get("note", "")):
        fail("the note no longer says a citation count is not a measure of quality")

    if not isinstance(papers, dict):
        fail("papers is not an object")
        print_errors()
        return 1

    by_match = {"doi": 0, "arxiv": 0, "title": 0}
    for key, rec in papers.items():
        if key not in known:
            fail(f"papers[{key}] is not a paper recorded against any dataset")
        if not isinstance(rec.get("count"), int) or rec["count"] < 0:
            fail(f"papers[{key}] has a count that is not a non-negative integer")
        if not str(rec.get("openalex", "")).startswith("https://openalex.org/"):
            fail(f"papers[{key}] has no OpenAlex work id")
        how = rec.get("matched_by")
        if how not in by_match:
            fail(f"papers[{key}] does not say how it was matched (got {how!r})")
        else:
            by_match[how] += 1
        year = rec.get("year")
        if year is not None and not (isinstance(year, int) and 1900 < year < 2100):
            fail(f"papers[{key}] has an implausible year: {year!r}")

    if len(papers) > len(known):
        fail(f"{len(papers)} paper citation records for only {len(known)} known papers")

    if errors:
        print_errors()
        return 1
    print(
        f"OK citations: {len(ds)} datasets, {len(papers)} of {len(known)} papers "
        f"(by DOI {by_match['doi']}, by arXiv {by_match['arxiv']}, by title {by_match['title']}); "
        f"updated {cites['updated']}"
    )
    return 0


def print_errors() -> None:
    print(f"FAIL citations ({len(errors)} problems)")
    for e in errors:
        print(f"  - {e}")


if __name__ == "__main__":
    sys.exit(main())
