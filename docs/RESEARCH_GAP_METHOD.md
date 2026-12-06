# Research Gap Intelligence — evidence policy

IonSense generates E0 candidate research questions from each dataset–paper association in `docs/research_uses.json` and the matching resource metadata. The rule-based engine runs locally in the browser without an external AI service, and future paper records are included automatically. DOI or normalized title identifies papers; context may differ by dataset. Each panel records paper tasks, methods, use, evaluation split (when recorded), catalogue evidence and a source link. The research manifest includes the same candidates.

E0 means **suggested**, not a verified limitation or novel gap. Rules select task-specific and, when available, method-specific experiments. No full-paper or subsequent-literature review was performed for this initial feature. Never infer that a method, experiment or result is absent from a paper merely because it is missing from catalogue metadata. No label, data access, feasibility, novelty or experimental success is guaranteed. Before pursuing an idea, inspect original and later studies and verify source files, permissions, labels and cohort provenance. Later reviewed evidence should be maintained separately from generated hypotheses.

Run `node scripts/validate_research_gaps.mjs` from the repository root to verify coverage and labelling. The current snapshot has 156 associations and 127 unique DOI/title keys. The counts may change with the catalogue.

## Explorer

Use `?view=gaps#results` or the Research Gaps view in the main toolbar. Dataset search and facets restrict its source records; the separate opportunity search matches paper metadata and question/experiment text. Category and evidence filters and paginated paper groups avoid displaying duplicate question cards for identical questions linked to multiple datasets. Counts distinguish unique papers, grouped questions and dataset-linked instances. Each question includes dataset links and expandable source context. Export filtered opportunities downloads the matching instance rows as JSON with the E0 caveat and selection parameters. No external API or new data retrieval is performed.
