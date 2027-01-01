# How IonSense research directions are produced

This page states how the entries in the Research Gaps view were made, who or what made
each part, and what the method cannot establish. It exists so that a reader can judge
the directions without taking anything here on trust.

Every figure below is computed from the catalogue and checked by
`scripts/validate_research_gap_method.py`, which fails the build if this page and the
data disagree.

## What a research direction is here

A research direction is a question recorded against a published paper, together with a
suggested experiment and an explicit note of how far the question was checked.

It is **not** a verified omission in the literature, and it is not a claim of novelty.
Absence of an answer from this catalogue is not evidence that the answer does not exist.

## The pipeline, block by block

| Step | What produces it | What it can conclude |
| --- | --- | --- |
| Paper recorded against a dataset | Curator, by hand | That the paper used the dataset, to the standard of the catalogue's own evidence field |
| First question written | 27 regular expressions over a fixed rule table | Nothing. It is a template filled from keywords |
| Question rewritten | A large language model, in sessions directed by the curator | What the cited sources say, at the depth those sources were read |
| Novelty search | The same model, issuing web-search queries | That the recorded queries returned the recorded hits on the recorded date |
| Screen accepted or rejected | `screenIsSound`, plain code | That the screen records all eight required fields. Not that the search was good |
| Preparation score | Arithmetic with fixed weights | How much documentation and dataset readiness evidence exists |
| Independent audit | Nothing. This step has never been performed | — |

No machine learning model is trained, fitted or called anywhere in this project. The
published site runs regular expressions and arithmetic only; it makes no network calls to
any model. The language model's output was written once, by hand-directed conversation,
and is stored as static text in `docs/index.html`.

### The 27 rules

The first, unreviewed question comes from pattern matching, not from reading:

- 12 rules matched against the paper's recorded research task
- 8 rules matched against its title, task, reported use and method, used only when no
  task rule fires, ending in a catch-all
- 7 rules matched against its recorded method, which may add a second question

A rule that matches returns a question written in advance. Every paper matching the same
rule receives the same question. These are labelled E0 and are excluded from the default
view.

## The evidence rungs

| Rung | Meaning |
| --- | --- |
| E0 | Generated from keyword rules. Nothing was read |
| E1 | Catalogue evidence and the publication identifier only |
| E2 | The publication record, abstract or excerpts were checked |
| E3 | E2, plus a novelty search recorded under the full protocol |

A direction can only be lifted one rung, at one point: `effectiveGapLevel` promotes E2 to
E3 and nothing else. It refuses to promote when the screen's own conclusion is that the
question has already been answered. No rung asserts novelty.

The rungs were corrected on 2027-01-01. E2 previously read "original-paper analysis",
which 107 of the 127 review scopes contradict in their own words.

## Whether the original paper was opened

This is tracked as its own flag, `source_opened`, because it is not the same question as
how far the review went. **20 of 127 entries opened the original full text.** The other
107 rest on the publication record, an abstract, an indexed summary or excerpts, and each
one says so in its `review_scope` field.

The flag is shown on every reviewed direction in the Research Gaps view, outside the
collapsed detail, because it qualifies every claim in that entry.

## Novelty screening

Two kinds of record exist, and they are not equivalent:

- **25 papers** carry a novelty screening record: a query, a finding, and sources.
- **4 of those** carry a screen under the current protocol, which requires at least two
  queries, a named database, a positive count of hits examined, at least one related-work
  entry with a URL and a relation from a fixed list, a conclusion from a fixed list, a
  statement of limitations, and a date. Only these four can reach E3.

Every screen names its database as web search over indexed scholarly sources. **No screen
used Scopus, Web of Science or any controlled-vocabulary database**, and several say in
their own limitations field that such a search should be run before any novelty claim is
made in print.

Screens read titles, abstracts and snippets. None compared full texts.

## The preparation score

Out of 100: up to 30 for review documentation, up to 30 for plan documentation, up to 40
for dataset readiness evidence drawn from the readiness passports.

Within the review component, a scoped review earns 20 and a catalogue-only review earns
10. **The remaining 10 points cannot currently be earned by any entry.** They are
reserved for independently audited review evidence, which does not exist. The score is
therefore capped at 90 by design, and the gap is the audit named in the table above.

The score does not measure novelty, feasibility or computational cost. Those three fields
are returned as `not_assessed` and are not estimated.

## What has never been done

- No entry has been independently audited or peer reviewed.
- No controlled-vocabulary literature search has been run.
- No full-text comparison against prior work has been made.
- No direction has been tested experimentally.
- The catalogue's study lists are a floor, not a citation record: a dataset with no
  recorded study may still have been used.

## How to check any single entry

Open a direction in the Research Gaps view and expand **Reviewed sources and scope**. It
gives the review date, the review scope in plain words, and every source consulted with
its URL and what was found there. Where a novelty screen exists, its queries, databases,
hit count, related work, conclusion and limitations are shown in full.

If the scope text and the rung disagree, the scope text is the one to believe, and the
disagreement is a bug worth reporting as an issue.

## Known limitations of this method

The rewritten questions were produced by a language model reading, in most cases, an
abstract. A model reading an abstract can misstate what a paper did. The review entries
name their sources so that this is checkable, but naming a source is not the same as
having verified the claim against it.

A single curator directed every session. There is no second reader anywhere in the
pipeline.
