#!/usr/bin/env python3
"""Keep the research gap method page honest about the data it describes.

The method page states counts that are only true while the entries agree with it.
This refuses the build when any of them drifts:

  * every review entry carries an explicit ``source_opened`` boolean
  * ``source_opened`` agrees with that entry's own ``review_scope`` wording
  * the full-text count, entry count, rule counts and screen counts stated in the
    page match what is in ``docs/index.html``
  * the E2 rung is not described anywhere as original-paper analysis again
  * the page is reachable from the README and from the Research Gaps view
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "docs" / "index.html"
METHOD = ROOT / "docs" / "curation" / "RESEARCH_GAP_METHOD.md"
README = ROOT / "README.md"

# Wording in a review_scope that means the original was not fully opened. Kept in step
# with the expression that generated the stored flag.
NOT_OPENED = re.compile(
    r"not independently (reopened|opened)"
    r"|not (independently )?(reopened|opened|inspected)"
    r"|abstract|indexed|excerpt|institutional record|publication record",
    re.I,
)

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def review_entries(html: str) -> list[tuple[str, dict]]:
    """Every entry of REVIEWED_RESEARCH_GAPS, by brace matching."""
    base = html.index("const REVIEWED_RESEARCH_GAPS")
    out = []
    for m in re.finditer(r'\n  "([^"]+)":\s*\{', html[base:]):
        start = html.index("{", m.start() + base)
        depth = 0
        end = None
        for n in range(start, len(html)):
            if html[n] == "{":
                depth += 1
            elif html[n] == "}":
                depth -= 1
                if depth == 0:
                    end = n + 1
                    break
        if end is None:
            fail(f"review entry {m.group(1)} is not brace balanced")
            continue
        try:
            obj = json.loads(html[start:end])
        except json.JSONDecodeError as exc:
            fail(f"review entry {m.group(1)} is not valid JSON: {exc}")
            continue
        if "evidence_level" not in obj:
            break
        out.append((m.group(1), obj))
    return out


def bracket_rule_count(block: str, name: str) -> int:
    i = block.index(f"const {name}=")
    start = block.index("[", i)
    depth = 0
    for n in range(start, len(block)):
        if block[n] == "[":
            depth += 1
        elif block[n] == "]":
            depth -= 1
            if depth == 0:
                return block[start : n + 1].count("\n    [")
    fail(f"could not measure the {name} rule table")
    return -1


def stated(md: str, pattern: str, what: str) -> int | None:
    m = re.search(pattern, md)
    if not m:
        fail(f"the method page no longer states {what}")
        return None
    return int(m.group(1))


def main() -> int:
    for path in (PAGE, METHOD, README):
        if not path.exists():
            print(f"FAIL missing {path.relative_to(ROOT)}")
            return 1

    html = PAGE.read_text(encoding="utf-8")
    md = METHOD.read_text(encoding="utf-8")
    readme = README.read_text(encoding="utf-8")

    entries = review_entries(html)
    if not entries:
        fail("no review entries were found in docs/index.html")
        print_errors()
        return 1

    # 1. every entry carries the flag, and it agrees with its own scope text
    missing = [k for k, o in entries if not isinstance(o.get("source_opened"), bool)]
    if missing:
        fail(
            f"{len(missing)} review entries have no boolean source_opened flag, "
            f"first: {missing[0]}"
        )
    for key, obj in entries:
        if not isinstance(obj.get("source_opened"), bool):
            continue
        scope = str(obj.get("review_scope", ""))
        expected = not NOT_OPENED.search(scope)
        if obj["source_opened"] != expected:
            fail(
                f"{key}: source_opened is {obj['source_opened']} but its review scope "
                f"reads {'as not fully opened' if not expected else 'as opened'}"
            )

    opened = sum(1 for _, o in entries if o.get("source_opened") is True)

    # 2. the counts the page states
    checks = [
        (r"\*\*(\d+) of 127 entries opened the original full text", opened, "the full-text count"),
        (r"(\d+) of the 127 review scopes contradict", len(entries) - opened, "the contradicting-scope count"),
        (r"- \*\*(\d+) papers\*\* carry a novelty screening record", None, "the screening-record count"),
        (r"- \*\*(\d+) of those\*\* carry a screen under the current protocol", None, "the full-screen count"),
    ]
    for pattern, actual, what in checks:
        value = stated(md, pattern, what)
        if value is not None and actual is not None and value != actual:
            fail(f"{what} says {value}, the data says {actual}")

    if f"of {len(entries)} entries opened" not in md and len(entries) != 127:
        fail(f"the method page is written for 127 entries but there are {len(entries)}")

    # rule tables
    engine = html[
        html.index("function researchGapCandidates") : html.index("/* RESEARCH_GAP_ENGINE_END */")
    ]
    rule_counts = {
        "rules": (bracket_rule_count(engine, "rules"), r"- (\d+) rules matched against the paper's recorded research task"),
        "other": (bracket_rule_count(engine, "other"), r"- (\d+) rules matched against its title"),
        "methodRules": (bracket_rule_count(engine, "methodRules"), r"- (\d+) rules matched against its recorded method"),
    }
    total = 0
    for name, (actual, pattern) in rule_counts.items():
        total += max(actual, 0)
        value = stated(md, pattern, f"the {name} count")
        if value is not None and value != actual:
            fail(f"the {name} table holds {actual} rules, the page says {value}")
    value = stated(md, r"### The (\d+) rules", "the total rule count")
    if value is not None and value != total:
        fail(f"there are {total} rules in total, the page says {value}")
    if f"comes from {total} regular expressions" not in html and f"{total} regular expressions" not in html:
        fail(f"the Research Gaps view no longer states the {total}-rule figure")

    # screen counts
    v2 = html[html.index("const NOVELTY_SCREENS_V2") : html.index("const screenV2Of")]
    full_screens = len(re.findall(r'\n    "([^"]+)":\s*\{', v2))
    older = html[html.index("const NOVELTY_SCREENINGS") : html.index("const NOVELTY_SCREENS_V2")]
    any_screens = len(re.findall(r'\n  "([^"]+)":\s*\{', older))
    for pattern, actual, what in (
        (r"- \*\*(\d+) papers\*\* carry a novelty screening record", any_screens, "the screening-record count"),
        (r"- \*\*(\d+) of those\*\* carry a screen under the current protocol", full_screens, "the full-screen count"),
    ):
        value = stated(md, pattern, what)
        if value is not None and value != actual:
            fail(f"{what} says {value}, the data says {actual}")

    # 3. the corrected rung must not come back
    for label, where in (("original-paper analysis", "docs/index.html"),):
        if label in html:
            fail(f"{where} describes E2 as {label!r} again; 107 review scopes contradict it")
    if "E2 · publication record checked" not in html:
        fail("the E2 rung label in docs/index.html is no longer the corrected wording")

    # 4. the page must stay reachable
    if "docs/curation/RESEARCH_GAP_METHOD.md" not in readme:
        fail("README.md no longer links the research gap method page")
    if "RESEARCH_GAP_METHOD.md" not in html:
        fail("the Research Gaps view no longer links the research gap method page")
    # Phrased exactly, because "independently audited" also appears in the score rubric
    # and would otherwise satisfy this check after the disclosure itself was softened.
    for claim in (
        "Written with AI assistance under single-curator direction",
        "no entry has been independently audited or peer reviewed",
    ):
        if claim not in html:
            fail(f"the Research Gaps disclosure no longer states {claim!r}")

    if errors:
        print_errors()
        return 1
    print(
        f"OK research gap method: {len(entries)} entries, {opened} opened the full text, "
        f"{total} rules, {any_screens} screening records, {full_screens} full screens"
    )
    return 0


def print_errors() -> None:
    print(f"FAIL research gap method ({len(errors)} problems)")
    for e in errors:
        print(f"  - {e}")


if __name__ == "__main__":
    sys.exit(main())
