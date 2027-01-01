# IonSense — Battery Research Dataset Finder

[![DOI](https://zenodo.org/badge/github/1166513583.svg)](https://doi.org/10.5281/zenodo.24902449)

![IonSense — Battery Research Dataset Finder: 187 indexed resources in 15 categories](battery_banner.svg)

**187 battery research resources, each one checked rather than simply listed.**
Licence, DOI, chemistry and publication are read from the original source and recorded
with the evidence behind them — or recorded as absent. Nothing is inferred to fill a gap.

[**Explore the catalogue**](https://sakthigs.github.io/IonSense-Battery-Datasets/) · [**Coverage**](https://sakthigs.github.io/IonSense-Battery-Datasets/?view=coverage) · [**Research gaps**](https://sakthigs.github.io/IonSense-Battery-Datasets/?view=gaps) · [**Tools**](https://sakthigs.github.io/IonSense-Battery-Datasets/?view=tools) · [**Suggest a dataset**](https://github.com/SakthiGs/IonSense-Battery-Datasets/issues/new)

### What makes this different from a list of links

| | |
|---|---|
| Licence recorded | **152 of 187**, each with the page it was read from |
| DOI recorded | **151 of 187** |
| Linked publication | **95 of 187**, counting only a publication distinct from the record itself |
| Data Readiness Passport | **187 of 187**, across eight dimensions |
| Checked in CI | **16 validators**, which fail a merge that states a number the data does not support |

Every figure carries its own denominator, and "not found" is recorded as not found. The
gaps are published rather than hidden: the [licence worklist](docs/curation/LICENCE_GAPS.md)
names all 35 records still missing one, and the reason each could not be read, and the
[research gap method](docs/curation/RESEARCH_GAP_METHOD.md) states how the 127 research
directions were produced, including that they are AI-written under single-curator
direction, that 20 of 127 opened the original full text, and that none has been
independently audited.

## About

IonSense is a **curated discovery catalogue**, not an EV-only dataset collection and not a host of third-party data. It helps researchers locate and compare links to battery datasets and associated research resources, then navigate to the original publishers and authors.

The current index contains **187 entries in 15 research categories**. It covers real-world battery telemetry, experimental cell testing, electrochemical characterisation, imaging, second-life studies, synthetic data and certain related code or model resources. **An indexed record does not automatically mean a downloadable or independently verified dataset.**

## What you can do

- **Discover** resources with text search and faceted filters for **application domain, research category, chemistry, research task, measurements and resource type**.
- **Compare up to three entries** side-by-side using the metadata available, including access status and documentation.
- **Explore coverage** by research task and catalogue category; switch among cards, table, and coverage views.
- **Export a research manifest** for all matching records as timestamped JSON, including the applied search and filters, original source URLs, citation references, licence fields, and known cohort-relationship cautions. The export is a *metadata snapshot*, not an independent dataset or a reproducibility certificate.
- **Inspect related datasets** when source records share a portal, one collection hosts another, or a study reports reusing aged cells. Curated relationships appear in dataset detail panels and as warnings when comparing linked records; unlisted relationships have not been audited.
- **See Phase 2 audit status for all 187 indexed resources**, including source-review evidence, local-file inspection status, historical landing-page checks and original-provider authentication. Fifteen records have source-level reviews; only three have locally inspected file subsets. **None has a complete original-publisher-authenticated audit.**
- **Inspect a Data Readiness Passport** for every one of the 187 indexed resources. Eight dimensions separate source-reviewed evidence, desk audits, catalogue-only claims, known cautions and unassessed fields. Export any passport as JSON; research-manifest exports include the relevant passports.
- **Inspect metadata coverage** for each search or filter result: chemistry labels reviewed against sources, records with licence metadata, and resources with an identified application domain. These counts describe catalogue documentation, not independently verified data access.
- **Review pending candidates** using the open GitHub Issues queue; discovered suggestions are not included in the catalogue until curated.
- **Visit original sources** and linked publications. Source owners retain control of their data and licensing terms.
- **Suggest corrections or new records** through GitHub Issues.

## Research gap intelligence (evidence levels E0-E3)

Open the [Research Gaps explorer](https://sakthigs.github.io/IonSense-Battery-Datasets/?view=gaps#results) to search candidate questions by paper, task, method or category and export matching opportunities. Alternatively, expand **Research Gap Intelligence** below any paper in a dataset's **Used in research** section. IonSense proposes task- and method-aware research questions and possible experiments using existing catalogue metadata. The research manifest also exports these suggestions. The explorer defaults to the source-reviewed E1/E2 directions (64 papers), which include source locators, existing work, prerequisites and success/failure criteria. All remaining hypotheses are E0 and accessible via the evidence filter. They are **not verified novel literature gaps or claims of novelty**; check full papers and later literature, source access, labels and feasibility before pursuing them. See the [evidence policy](docs/RESEARCH_GAP_METHOD.md).

## Data Readiness Passports

Each of the **187 indexed resources** has a passport in its detail view. Passports added with later records start from a conservative baseline and are raised only when a source is reviewed. Each passport covers identity/provenance, data-file accessibility, measurements, chemistry, ground-truth labels/tasks, cohort independence, licensing and reproducibility. Individual passports and filtered research manifests can be downloaded as JSON.

**Do not interpret the 187 passports as fully verified datasets.** The initial passports were generated from existing catalogue fields, 58 previously source-reviewed chemistry annotations, 13 existing knee desk audits, and three documented relationships affecting six records. None of the 187 data access records has been marked as file-downloaded or verified; the code/model/paper/portal entries are not automatically raw datasets. Missing checks are deliberately shown as **Not assessed**, not as failures or implicit approvals.

See the [readiness assessment rubric and future verification protocol](docs/READINESS_METHOD.md). Researchers must verify original files, labels, reuse terms and cell-level independence before training and reporting benchmarks.

## Application domains vs research categories

**Application domain** describes an explicitly indicated end-use or context such as electric mobility, stationary storage, industrial/portable batteries, aerospace, or second-life and recycling. Many laboratory datasets do not specify a particular application; these remain **Not specified**, not automatically labelled EV. A dataset can relate to multiple application domains when the catalogue description supports them.

**Research category** describes the type or purpose of the record (for example ageing, state estimation, safety, imaging). It is separate from application domain.

### Current catalogue by research category

| Category | Entries |
|---|---:|
| Field & Real-World | 15 |
| Safety & Failure | 8 |
| Second-Life & Recycling | 11 |
| Battery Manufacturing | 6 |
| Lab Aging & Degradation | 56 |
| Electrochemical Characterisation | 7 |
| State Estimation & Health Monitoring | 27 |
| Charging & Energy Management | 7 |
| Synthetic & Derived Battery Datasets | 8 |
| Battery Modelling & Simulation | 7 |
| Emerging Battery Technologies | 15 |
| Battery Imaging | 4 |
| Aerospace & Specialised | 5 |
| Materials Discovery | 6 |
| Self-Driving Laboratories | 5 |
| **Total** | **187** |

**Catalogue additions (28 November 2026):** Three publisher-sourced records were added: [symmetric bipolar-pulse battery capacity diagnostics](https://zenodo.org/records/23634967) (709 candidate cells), [NASA RW9–RW11 derived event-level SOH features](https://zenodo.org/records/23180066) (141,455 events; not a new independent source cohort), and [Offenburg 180 Ah LFP stationary-storage ageing](https://zenodo.org/records/22939281) (12 cells). Their publisher landing pages were inspected; original files and cohort independence have not been independently validated. **The Phase 2 audit register and readiness passports were extended to all 109 records on 5 December 2026; the three additions remain pending formal source and file audits.**

**Newly source-reviewed (14 November 2026):** [Bayreuth three-electrode NMC/graphite ageing with degradation-mode and impedance labels](https://doi.org/10.57880/rdspace-ubt-54) (9 months, 11 checkups, CC BY-SA 4.0) and [RWTH Aachen NMC622 EIS/SOH under variable ageing conditions](https://doi.org/10.18154/RWTH-2026-10225) (published raw EIS and cycling data, CC BY 4.0). Neither is represented as a validated knee-onset benchmark; original files and cell-level IDs still need auditing.

**Contributor curation:** [Review of 11 GitHub issues submitted by Pavan (Pxvan09), #10–#20](docs/curation/pavan_issues_2026-11-14.md) records which suggestions are already indexed, which are supporting software/cohorts, and which yielded a distinct new resource.

## Knee-onset and knee-point research

The catalogue links to **original sources** and documents which resources may be suitable for deriving knee-onset labels. A capacity-fade trajectory alone is **not** proof that a well-defined knee onset occurs, and a knee point is not identical to its onset. **None of these additions is promoted to a validated, ready-labelled knee-onset benchmark without downloaded, independently checked per-cell onset targets.**

| Resource | Experimental or simulated | Knee-onset suitability |
|---|---|---|
| [Samsung INR18650-30Q, 60 cells](https://data.mendeley.com/datasets/zn82y35zr8/4) | Experimental | Direct knee-point study; derive onset labels separately and account for the post-80% SOH protocol change |
| [Chalmers NMC811, 5 simulated trajectories](https://data.mendeley.com/datasets/ry6g9cc5bw/1) | Synthetic | Explicitly cracking-induced knees; controlled test for onset-identification algorithms |
| [ICFormer, 2 real A123 LFP cells](https://github.com/nahuelcostac/ICFormer) | Experimental cases and accompanying simulations | Public real-cell knee examples; check data and software licences and sample-label conventions |
| [SNU dynamic-usage dataset, 130 cells](https://data.mendeley.com/datasets/npjy7vdgky/1) | Experimental | RUL and cycling data under variable charging; candidate for retrospective onset labels |
| [SNU LG MJ1 dataset, 81 cells](https://data.mendeley.com/datasets/p5vbbytz3x/1) | Experimental | Capacity retention and relaxation diagnostics; candidate for detecting transition to accelerated fade |
| [MIT–Stanford–TRI (MATR)](https://data.matr.io/1/) | Experimental | Previously indexed: original data for the [published knee-point/onset identification code](https://github.com/pfermined/knee_identification) |
| [Sandia NMC subset (22 of 32 cells)](https://www.batteryarchive.org/study_summaries.html) | Experimental | Published [2024 curvature-based knee-onset study](https://doi.org/10.1016/j.jpowsour.2024.234619); subset selection must be reconstructed; 4 no-observed-knee/EOL and 6 corrupted cells were excluded |
| [Stanford Aging Matrix (363 NCA cells)](https://data.matr.io/11/) | Experimental | 2025 paper publishes a [Bacon–Watts knee-onset fitting method](https://www.rsc.org/suppdata/d4/ee/d4ee05609d/d4ee05609d1.pdf); onset labels not independently validated; **CC BY-NC 4.0**; processed data offered alongside ~178 GiB raw archive |
| [Birmingham LFP C-rate ageing (2026)](https://doi.org/10.5281/zenodo.22286449) | Experimental | Six charge/discharge-rate conditions, but **knee onset unproven**; 50–100-cycle checkpoint spacing limits timing accuracy |
| [Bath/TEMPEST LFP 280 Ah (700 cycles)](https://zenodo.org/records/20813753) | Experimental | Single large-format prismatic cell; raw data and reference tests; **no confirmed knee onset**, licence pending source check |

For defensible BMS research, inspect full per-cell capacity trajectories, specify the knee-onset definition, quantify uncertainty when knees are weak or unobserved, and split by battery cell and preferably by cycling protocol to prevent leakage.

### Knee-onset evidence quality (source-audited)

IonSense maintains a **separate, machine-readable desk audit** at [`docs/knee_quality.json`](docs/knee_quality.json), reviewed 31 October 2026. It includes **thirteen** knee-relevant records, each linked to primary evidence, while preserving the distinction between source-confirmed knees, source-confirmed knee-onset studies, and ordinary unlabelled ageing datasets. The public dashboard includes **Knee onset** as an option within the **Research task** filter (12 research-suitable records). A separately audited aggregate benchmark is not tagged for this task until its constituent cohorts are checked. The source-evidence classifications, label availability, capacity sampling resolution and caveats remain visible **inside the dataset details**, not as a separate top-level filter.

| Evidence tier | Audited records | Correct interpretation |
|---|---:|---|
| Published knee-onset study | 4 | Published knee-onset analysis exists; **does not imply pre-labelled per-cell onset targets are downloadable** |
| Published knee-point study | 1 | Knee-point-specific measurements or analysis; knee onset is not interchangeable with the later knee point |
| Real-cell knee demonstration | 1 | Small experimental case study; insufficient for generalization claims |
| Unlabelled ageing candidate | 6 | Cycling/retention information exists; knee presence, prevalence and onset labels have **not** been established |
| Aggregate benchmark, not audited | 1 | Source overlap must be resolved before treating samples as independent |

**2026 knee-collection additions:** Stanford’s [363-cell Aging Matrix](https://data.matr.io/11/) contributes published knee-onset fitting evidence and multiple operating protocols. [Birmingham’s experimental LFP ageing](https://doi.org/10.5281/zenodo.22286449) adds coarse 50–100-cycle checkups; [Bath/TEMPEST’s 280 Ah LFP cell](https://zenodo.org/records/20813753) adds a practical large-format BMS case. The latter two are candidates, **not positive knee-onset labels**. Validate per-cell capacity trajectories, censoring and licensing before any supervised experiment.

**New Sandia qualification:** The source publication identified knee onsets in **22 selected LG HG2 NMC cells**, excluding **10 of the original 32**. The Sandia catalogue entry covers a broader multi-chemistry collection. These 22 cells must not be counted as a separate dataset, and exclusions must be documented to avoid biased knee prevalence estimates. The paper's identified knee-onset events are not a publicly verified label file. 

The **Knee onset** task is a research-discovery tag, **not** a guarantee that an observed knee or downloadable onset labels exist. Select the task and read each dataset's evidence and target-status notes before choosing training data.

**Not assessed** means we have not reviewed a dataset for knee-onset research; it does not mean the dataset has no knees. A desk audit is not a reproducibility or download test.

**Protocol for promoting any record to a validated knee-onset benchmark**

1. **Provenance:** download the original per-cell capacity data; record DOI/version, licence, raw-file hashes, unit and protocol details; never redistribute files without permission.
2. **Eligibility:** graph each cell's entire capacity-vs-cycle history, identify missing or repeated cycles, temperature/charge-protocol shifts and whether degradation is observable long enough to show a knee.
3. **Definitions:** report the mathematical knee-**onset** and knee-**point** definitions and parameters separately; compare at least two fitting methods (for example Bacon–Watts and degradation curvature) and report disagreement.
4. **Event uncertainty:** represent uncertain onset time with cycle intervals, and cells without an observed event as **right-censored/no confirmed knee**, not made-up knee dates; do not impose a knee at 80% SOH.
5. **Leakage control:** split by **cell**, preferably by batch, laboratory and cycling protocol; any labels estimated from the full curve are permitted only as *offline supervision*, never as online features.
6. **BMS usefulness:** withhold future data at inference time; evaluate error in cycles, lead time, false alarms, uncertainty calibration and whether a warning arrives early enough to alter operation.
7. **Promotion gate:** only mark labels **verified** when the derived target file, script, per-cell provenance, method parameters, inclusion and censoring rules, and independent verification are stored or publicly linked.

The automated validator [`scripts/validate_knee_quality.py`](scripts/validate_knee_quality.py) checks evidence category consistency and source-link integrity. **It cannot verify raw file correctness or physical knee-event truth.**



Category counts are for indexed **records**, not confirmed independent datasets or verified downloads. The index can include publications, repositories, code or model resources; potential overlaps and duplicates need source-level review.

## Phase 2 — evidence tracking across all 187 resources

The [Phase 2 register](docs/phase2_all_resources.json) covers **all 187 of the 187** IonSense records. Records added after the original audit snapshot carry conservative baseline entries and remain pending formal source and file audits. This is **tracking coverage, not completed scientific verification**. Each entry has a landing-page monitor snapshot, evidence-backed source-review state, local-file inspection state, original-provider authentication state, and a resource-specific next verification action.

| Audit milestone | Completed | Important interpretation |
|---|---:|---|
| Resources with explicit Phase 2 audit status | **187 / 187** | Every indexed resource is accounted for; missing evidence is marked pending |
| Original-source documentation reviews | **15 / 187** | Primary publications/repository descriptions were inspected, not the raw files |
| Records with locally inspected file subsets | **3 / 187** | NASA, OSF magnetometry and MagBridge staging/source inputs, from connected Drive copies |
| Locally inspected resources among the original 15-resource pilot | **2 / 15** | NASA and MagBridge; OSF was outside that initial pilot |
| Canonical publisher-file checksum comparisons | **0 / 187** | No complete official-release authentication established |
| Fully validated datasets for a specified research task | **0** | Labels, licences, original cell IDs and reproducibility remain unproven |

The [landing-page monitor snapshot](docs/link_status.json), dated **29 November 2026**, reported **93 reachable, 8 inconclusive and 8 flagged** links. Landing-page reachability is **not** a successful original data-file download, and a 403/429 result does not establish that the data are inaccessible to researchers. [Source-link recovery candidates](docs/curation/PHASE2_LINK_RECOVERY_2026-11-15.md) document the flagged NLR Battery Failure Databank and Bayreuth records without prematurely marking their raw files verified.

The [15-resource source-review register](docs/phase2_source_audit_2026-11-15.json) documents original-source claims and limitations. The separate [local file evidence register](docs/phase2_file_evidence_2026-11-15.json) records actual byte-level checks from connected storage. None of the original-provenance hashes has been matched to a publisher-hosted archive in this phase. The MagBridge local **staging** split differs from the officially published Zenodo split; do not treat them as interchangeable.

**What counts as a completed raw-data audit:** obtain the canonical provider release with its version, recompute and compare its hashes, read original measurements and labels, establish cell and batch identities, verify any split-leakage claims, inspect the applicable data licence, and document task-specific reproducibility. For portals, code repositories and research papers, first identify which distinct underlying experimental dataset is being evaluated; the catalogue contains research **resources**, not 187 independent cohorts.

Use the [Phase 2 audit protocol](docs/curation/PHASE2_AUDIT_PROTOCOL.md), `python scripts/audit_local_archive.py /path/to/permitted-original-file.zip` for local inventories, and validators:
`python scripts/validate_phase2_source_audit.py`,
`python scripts/validate_phase2_file_evidence.py`, and
`python scripts/validate_phase2_all_resources.py`.
These validators check **audit consistency only**; they are not substitutes for original data verification.

**Key observed leakage caution:** Stanford's published second-life programme reused cells V4, W8, W9, V5, W10 and G1 from the earlier EV-driving experiment. Do not claim independence from study names alone; check source cell IDs before defining train/test partitions. See the [original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11639452/).

## Data and website files

- [`docs/datasets.json`](docs/datasets.json) — structured catalogue and source URLs; metadata may be incomplete or provisional.
- [`docs/index.html`](docs/index.html) — the static GitHub Pages explorer, including filtering, comparison and coverage views.
- [`docs/relationships.json`](docs/relationships.json) — source-reviewed relationships between catalogue records; they do not establish cell-level duplicates or guarantee independent cohorts.
- [`docs/phase2_source_audit_2026-11-15.json`](docs/phase2_source_audit_2026-11-15.json) — findings for the 15-record Phase 2 documentation pilot; raw archive inspections remain pending.
- [`docs/phase2_file_evidence_2026-11-15.json`](docs/phase2_file_evidence_2026-11-15.json) — subsequent locally inspected source-copy evidence for NASA, OSF and MagBridge staging; publisher archive matching remains pending.
- [`docs/phase2_all_resources.json`](docs/phase2_all_resources.json) — 187-resource Phase 2 audit tracking snapshot; missing checks remain explicitly unverified.
- [`scripts/validate_phase2_all_resources.py`](scripts/validate_phase2_all_resources.py) — cross-check the 187-record register with the catalogue and recorded source/file evidence.
- [`docs/tools.json`](docs/tools.json) — open-source software for working with battery data, indexed separately from the datasets. Licence, language and last-push are machine-read from the GitHub API by `scripts/fetch_tool_metadata.py`; the validator refuses a hand-entered licence.
- [`research/novelty-screens-pending.json`](research/novelty-screens-pending.json) — novelty screens awaiting review. Not served: GitHub Pages publishes `docs/` only. Each is held to the same protocol 3 contract as a published screen; moving one into `NOVELTY_SCREENS_V2` promotes its direction from E2 to E3 on the site.
- [`docs/readiness_passports.json`](docs/readiness_passports.json) — 187 resource passports (eight evidence-graded dimensions each; metadata-only initial assessment).
- [`docs/READINESS_METHOD.md`](docs/READINESS_METHOD.md) — assessment rubric, limitations, verification protocol and maintenance rules.
- [`scripts/validate_readiness_passports.py`](scripts/validate_readiness_passports.py) — passport coverage and evidence-integrity validator.
- [`metadata/`](metadata/) — separate research-oriented quantum-readiness metadata and example tables; do not interpret its scores as experimentally proven quantum advantage.
- [`scripts/check_links.py`](scripts/check_links.py) — link-checking utility; HTTP reachability alone does not establish downloadable data or rights to reuse.
- [`CONTRIBUTING.md`](CONTRIBUTING.md) — contribution guidance.

**Running the finder locally:** from the repository root, run `python3 -m http.server 8000` and open `http://localhost:8000/docs/`. GitHub Pages is published from `main /docs`.

## Metadata quality and research cautions

1. **Original sources first.** Read the dataset owner's description, licence, documentation, and associated papers before using or redistributing data. Cite **the original dataset creators**.
2. **Application labels are provisional.** The new application filter is based on information already present in the catalogue; it has **not** been independently verified for all 187 records. Uncertain end-uses are marked **Not specified**.
3. **Chemistry is not guessed.** An unknown cathode chemistry is not inferred merely from lithium-ion or from a battery product name.
4. **Access is not guaranteed.** Links may lead to a paper, software repository or landing page rather than raw measurements. An accessible URL is not proof that a dataset can be downloaded or reused.
5. **Synthetic data is identified as such.** For example, MagBridge-Battery is a synthetic research resource, not an experimental magnetometry recording.
6. **Potential classification conflict:** the indexed “Electric Vehicle Usage Data Set for Battery Aging Studies” entry describes portable 24 V systems. Its application domain is left unassigned pending verification at the original source.

## Contributing

We welcome dataset suggestions, corrections to domain or chemistry labels, source updates, missing licences and documentation, and reports of duplicate or unavailable records. Please [open a GitHub issue](https://github.com/SakthiGs/IonSense-Battery-Datasets/issues/new) and include a link supporting the requested change. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citing IonSense

If you use the **dashboard/catalogue** to discover, compare, or select research resources, cite the software and metadata catalogue:

> Gunasekar, S. P. (2026). *IonSense: Battery Research Dataset Finder* (v1.1.0) [Software and metadata catalogue]. Zenodo. https://doi.org/10.5281/zenodo.24902449

```bibtex
@misc{gunasekar2026ionsensedashboard,
  title        = {{IonSense}: Battery Research Dataset Finder},
  author       = {Gunasekar, Sakthi Prabhu},
  year         = {2026},
  version      = {1.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24902449},
  url          = {https://doi.org/10.5281/zenodo.24902449},
  note         = {Original dataset creators must also be cited.}
}
```

The [project DOI](https://doi.org/10.5281/zenodo.24902449) always resolves to the most recent archived version, so a citation to it does not go stale as the catalogue grows. To pin one fixed snapshot for reproducibility, use the version DOI shown on that Zenodo record. The related [IonSense-QKG quantum-readiness preprint](https://arxiv.org/abs/2607.01286) is a distinct methodological contribution and should not be presented as the citation for the broader dashboard. **Always cite the original dataset creators** for any data you use. Machine-readable software citation metadata is in [`CITATION.cff`](CITATION.cff).

## Licensing and attribution

Repository code is distributed under the terms in [LICENSE](LICENSE) (GNU GPL v3). **Third-party datasets, source material, images, publications and linked resources retain their respective original licences**; this repository licence does not override them. This directory does not rehost the third-party datasets.
