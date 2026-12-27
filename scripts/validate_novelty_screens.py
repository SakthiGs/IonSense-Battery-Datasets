#!/usr/bin/env python3
"""The E3 tier claims a question was searched for and still looks open.

That claim is only worth anything if the screen is reproducible and honest about
its own reach, so this enforces the contract rather than trusting the label:
at least two distinct queries against named sources, a count of what was read,
the related work found with how each piece relates to the question, and a
stated limitation. Related work is recorded by relation, not by verdict: a
screen run from titles and abstracts is not entitled to publish a judgement on
somebody's paper, and does not need one. A screen whose conclusion is "answered" describes a closed question,
not a gap, and may not sit on a direction the catalogue still presents.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
home = (ROOT / "docs/index.html").read_text(encoding="utf-8")


def js_object(name):
    start = home.index(f"const {name} =") + len(f"const {name} =")
    depth, i = 0, home.index("{", start)
    for k in range(i, len(home)):
        if home[k] == "{":
            depth += 1
        elif home[k] == "}":
            depth -= 1
            if depth == 0:
                return json.loads(home[i:k + 1])
    raise SystemExit(f"{name}: unterminated object")


screens = js_object("NOVELTY_SCREENS_V2")
ledger = js_object("REVIEWED_RESEARCH_GAPS")
CONCLUSIONS = {"open", "partially_answered", "answered"}
RELATIONS = {"same_question", "narrower_scope", "adjacent_setting",
             "method_available", "background"}
errors = []

for key, sc in screens.items():
    def bad(msg):
        errors.append(f"{key}: {msg}")

    review = ledger.get(key)
    if not review:
        bad("screened, but there is no reviewed direction with this key.")
    elif review.get("evidence_level") != "E2":
        bad(f"screened, but its direction is {review.get('evidence_level')}, not E2. "
            "A screen lifts a paper analysis; it does not replace one.")

    queries = [q for q in sc.get("queries", []) if isinstance(q, str) and q.strip()]
    if len(queries) < 2:
        bad(f"only {len(queries)} usable query; at least two distinct queries are required.")
    if len(set(q.strip().lower() for q in queries)) != len(queries):
        bad("the same query is listed twice.")
    if not [d for d in sc.get("databases", []) if isinstance(d, str) and d.strip()]:
        bad("no database or source named, so the screen cannot be repeated.")
    hits = sc.get("hits_examined")
    if not isinstance(hits, int) or isinstance(hits, bool) or hits <= 0:
        bad(f"hits_examined is {hits!r}; it must be a positive count of what was actually read.")

    if sc.get("protocol") != 3:
        bad(f"protocol is {sc.get('protocol')!r}; this checker enforces protocol 3.")
    prior = sc.get("related_work")
    if not isinstance(prior, list) or not prior:
        bad("no related work recorded. A screen that found nothing at all has not searched.")
    else:
        for n, w in enumerate(prior, 1):
            if not isinstance(w, dict):
                bad(f"related work {n} is not an object."); continue
            if not re.match(r"^https://", str(w.get("url", ""))):
                bad(f"related work {n} has no https URL, so the reader cannot check it.")
            if not str(w.get("what", "")).strip():
                bad(f"related work {n} does not say what the work does.")
            if w.get("relation") not in RELATIONS:
                bad(f"related work {n} has relation {w.get('relation')!r}, "
                    f"not one of {sorted(RELATIONS)}.")
            if "why_not" in w:
                bad(f"related work {n} carries a why_not verdict. Protocol 3 records "
                    "how work relates, not whether it falls short.")

    if sc.get("conclusion") not in CONCLUSIONS:
        bad(f"conclusion {sc.get('conclusion')!r} is not one of {sorted(CONCLUSIONS)}.")
    if sc.get("conclusion") == "answered":
        bad("conclusion is 'answered'. That is a closed question, not a gap; "
            "retire the direction or record what remains open.")
    if len(str(sc.get("limitations", "")).strip()) < 40:
        bad("limitations is missing or too short. A screen must say what it could not rule out.")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(sc.get("screened_on", ""))):
        bad(f"screened_on {sc.get('screened_on')!r} is not an ISO date.")

if errors:
    print(f"Novelty screens failed the E3 contract ({len(screens)} screens):")
    for e in errors:
        print("  - " + e)
    sys.exit(1)

by = {}
for sc in screens.values():
    by[sc["conclusion"]] = by.get(sc["conclusion"], 0) + 1
print(f"Novelty screens pass the E3 contract: {len(screens)} screens "
      + ", ".join(f"{v} {k}" for k, v in sorted(by.items()))
      + f"; {sum(s['hits_examined'] for s in screens.values())} results examined in total.")
