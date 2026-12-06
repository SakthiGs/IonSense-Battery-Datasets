# Research Gap Intelligence — evidence policy

IonSense generates E0 candidate research questions from each dataset–paper association in `docs/research_uses.json` and the matching resource metadata. The rule-based engine runs locally in the browser without an external AI service, and future paper records are included automatically. DOI or normalized title identifies papers; context may differ by dataset. Each panel records paper tasks, methods, use, evaluation split (when recorded), catalogue evidence and a source link. The research manifest includes the same candidates.

E0 means **suggested**, not a verified limitation or novel gap. Rules select task-specific and, when available, method-specific experiments. No full-paper or subsequent-literature review was performed for this initial feature. Never infer that a method, experiment or result is absent from a paper merely because it is missing from catalogue metadata. No label, data access, feasibility, novelty or experimental success is guaranteed. Before pursuing an idea, inspect original and later studies and verify source files, permissions, labels and cohort provenance. Later reviewed evidence should be maintained separately from generated hypotheses.

Run `node scripts/validate_research_gaps.mjs` from the repository root to verify coverage and labelling. The current snapshot has 156 associations and 127 unique DOI/title keys. The counts may change with the catalogue.

## Explorer

Use `?view=gaps#results` or the Research Gaps view in the main toolbar. Dataset search and facets restrict its source records; the separate opportunity search matches paper metadata and question/experiment text. Category and evidence filters and paginated paper groups avoid displaying duplicate question cards for identical questions linked to multiple datasets. Counts distinguish unique papers, grouped questions and dataset-linked instances. Each question includes dataset links and expandable source context. Export filtered opportunities downloads the matching instance rows as JSON with the E0 caveat and selection parameters. No external API or new data retrieval is performed.

## Source-reviewed research directions — initial pilot, 6 December 2026

The explorer defaults to E1/E2 and retains E0 under the evidence filter. A source-reviewed direction replaces generic questions for the same paper. The reviewed ledger is `REVIEWED_RESEARCH_GAPS` in the dashboard engine; it records original and related source URLs and locators, scope, already-completed work, rationale, falsifiable experiment, prerequisites and success/failure criteria. E1 denotes an author-documented premise or limitation, not author endorsement of the proposed extension. E2 denotes a direction supported by original-paper analysis. Neither means the proposal is novel or validated. E3 requires a documented systematic subsequent-literature search with explicit coverage and date; E4 requires actual experiments. The targeted checks in this pilot do not justify E3. No source dataset was downloaded or evaluated. The initial pilot reviews four papers (14 associations); remaining papers are unreviewed E0. Only promote an entry when its actual evidence satisfies the tier. If a linked dataset lacks required measurements or labels, do not claim feasibility. Browser and export show the same reviewed evidence.

### Batch 2 — 6 December 2026

Five additional source-reviewed papers: impedance-spectrum forecasting (budget and uncertainty), relaxation voltage (adaptive diagnostic stopping), heat-release variability (retrospective applicability gate), Bayesian physics-informed prognosis (reference-test scheduling), and internal-resistance elbows (label reliability). Source review scopes are recorded per paper; accessible abstract or indexed discussion evidence is explicitly distinguished from full text. No experimental validation or exhaustive novelty search has been performed. The explorer now covers nine reviewed papers. Each batch replaces generic hypotheses only for matched paper keys.

### Batch 3 — 6 December 2026

Five source-reviewed directions: closed-loop protocol ranking, interpretable feature stability, SambaMixer causal observation-window audit, EISGAN unlabeled adaptation and trajectory-level uncertainty calibration. Four E2 directions use indexed original-method evidence; one E1 uses the original abstract and later benchmark. Full-text access was incomplete and no E3 novelty verification or experiments are claimed. Fourteen unique papers are now source-reviewed; 109 reviewed papers is the current milestone, distinct from the 109 indexed resource records.

### Batch 4 — 6 December 2026

Five source-reviewed directions: KAN-PINN model misspecification, HHO-LSTM tuning-budget fairness, causal degradation-stage assignment, quantum anomaly attribution, and operational indicator availability. Two E2 and three E1 entries, with original-source excerpts and targeted related literature. Complete methods/code and anomaly label provenance remain to be verified where specified; no E3 novelty claim or experimental validation. Nineteen unique papers are now source-reviewed.

### Batch 5 — 6 December 2026

Five source-reviewed directions: diagnostic exposure confounding in the NMC/C-SiO dataset, early current-sharing prognosis in parallel packs, PV degradation-mode identifiability, internal-sensor representativeness, and discharge-profile descriptor transfer. Three E1 and two E2 entries. Reviewed full-text sections where accessible and explicitly labelled indexed-text limitations; no experimental validation or systematic novelty search. Included the 2026 correction to Dynamic cycling enhances battery lifetime. Twenty-four distinct records now have source-reviewed directions.

### Batch 6 — 6 December 2026

Five source-reviewed directions: incident-aware aging benchmarks, cross-chemistry residual calibration, thermal-alert calibration under normal variation, hysteresis characterization efficiency, and BatLiNet reference-library availability. Two E1 and three E2 entries; original full text where accessible, otherwise indexed methods explicitly identified. BatLiNet's journal version is linked under the existing preprint key to avoid double counting. Twenty-nine distinct records now have source-reviewed directions. No raw data, experiments or exhaustive novelty search were completed.

### Batch 7 — 6 December 2026

Five source-reviewed directions: incomplete-follow-up sensitivity in the Stanford EV cohort, missing first-life history robustness, late enrollment without the original reference curve, warranty-cohort alert calibration, and joint lab-to-field operating-condition coverage. Four E1 and one E2; source access scope recorded explicitly, including blocked full texts and indexed methods. Existing first-life-informed prediction, sparse-cycle transfer and lab-to-field studies are acknowledged. No raw-data validation or exhaustive novelty search. Thirty-four unique paper records now have source-reviewed directions.

### Batch 8 — 6 December 2026

Five source-reviewed directions: BatteryLife censor-aware benchmark comparability, EVBattery vehicle-level observation budgets, ARCANA public-data transfer reproducibility, independent-cell calibration budgets, and within-batch early degradation ranking. Three E2 and two E1; source scope explicitly identifies preprint versions and indexed transcription, with visual PDF checks for ARCANA and Roman et al. No raw-data audit, experimental validation or exhaustive novelty search. Thirty-nine distinct paper records now have source-reviewed directions.

### Batch 9 — 6 December 2026

Five source-reviewed directions: seasonal home-storage capacity-estimation availability, retirement SOC distribution information budgets for generative learning, adequacy of compact aging-history representations, energy-service ranking sensitivity to incomplete observations, and eVTOL mission versus capacity endpoint concordance. Three E2 and two E1. Original full text where accessible, indexed article excerpts otherwise; blocked full text explicitly recorded. Subsequent coupled-aging and eVTOL multi-constraint work acknowledged. Forty-four distinct paper records now have source-reviewed directions. No raw-data audits, experiments or exhaustive novelty search.

### Batch 10 — 6 December 2026

Five source-supported directions: accelerated calendar-aging forecast reliability, missing reference diagnostic visits, continual-update resource budgets, equivalent-circuit feature reliability, and multivariate diagnostic availability. Three E2 and two E1. Publisher indexed method excerpts and directly accessible abstracts were checked; original full text/PDF access was blocked for these papers, and no visual PDF review or raw-data audit was possible. E1 directions are based on documented premises rather than verified omissions. No comprehensive novelty search or experimental validation. Forty-nine unique paper records now have source-reviewed directions.

### Batch 11 — 6 December 2026

Five source-supported E1 directions: PulseBat diagnostic observation budgets, second-life enrollment calibration, Discovery Learning design-ranking reliability, incremental formation-diagnostic information, and formation protocol replicate uncertainty. All use documented premises from published abstracts and indexed source text; direct full-text retrieval was blocked, and no claim is made that the proposed experiment is absent from the full papers. Original files, cohort overlap and experimental feasibility have not been audited. Fifty-four distinct paper records now have source-reviewed directions. No E2 promotion for this batch, systematic novelty claim, or experimental validation.

### Batch 12 — 6 December 2026

Five source-supported directions: unknown future-use information in impedance forecasting, property-specific extraction verification, DFN parameter provenance compatibility, cross-manufacturer alert calibration, and lithium inventory inference uncertainty. One E2 based on directly accessible original PMC methods and results; four E1 based on documented premises in accessible abstracts and indexed excerpts. Full original text unavailable for four entries; proposed omissions are not certified. Subsequent research is acknowledged. Fifty-nine unique paper records now have source-reviewed directions. No raw-data audit, experiments or systematic novelty verification.

### Batch 13 — 6 December 2026

Five E2 directions based on accessible original HTML methods/results: OCV alignment identifiability, stale degradation-state coupling in DIICAN, target calibration regime coverage in SOC transfer, multi-fidelity blended-electrode diagnosis, and field telemetry eligibility for lead-acid prognosis. Later related studies are acknowledged; preprint versions are explicitly identified and not counted as separate publications. Sixty-four unique catalogue paper records now have source-reviewed directions. No raw-data audit, experimental validation or comprehensive novelty search.
