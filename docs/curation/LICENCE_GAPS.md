# Licence gaps

35 records have no `license` (as of 2026-12-26, down from 65). "No licence found" does not
mean the data is unlicensed. When you find one, add `license` and `license_evidence_url` to the
record in `docs/datasets.json` and remove its id from `scripts/metadata_gap_baseline.json`
(CI enforces this).

## What was already tried

Every record whose landing page carries a repository DOI was resolved through DataCite's
registered metadata, which is where a repository publishes the licence it assigned. That
closed 30 gaps, all of them Zenodo records. The remainder are listed below because DataCite
holds no licence for them, their DOI belongs to a journal article rather than to the data, or
the host refuses automated access.

A journal article's licence is not the dataset's licence, so a Crossref lookup is not a
substitute for reading the data's own terms.

| Record | Landing page | What to do |
|---|---|---|
| `argonne-camp-2023` | https://doi.org/10.18126/fdxq-7yul | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `battery-archive` | https://www.batteryarchive.org/ | Battery Archive states reuse terms per contributing group: open the study summary page and record the group's own policy. |
| `battery-degradation-dataset-based-on-a-forklift-mission-profile` | https://www.sciencedirect.com/science/article/pii/S2352340923009228 | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `battery-failure-databank-nrel` | https://www.nrel.gov/transportation/battery-failure.html | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `battery-imaging-library-bil` | https://batteryimaginglibrary.com/ | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `bev-energy-kuleuven` | https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi:10.48804/8KPDTW | KU Leuven RDR blocks automated access: check the "Terms" tab in a browser. |
| `calce-battery-data` | https://calce.umd.edu/battery-data | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `closed-loop-fast-charging-optimisation` | https://data.matr.io/1/ | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `cycle-aging-data-of-automotive-grade-li-ion-cells-under-realistic-conditions-vw-id-3` | https://mediatum.ub.tum.de/1748915 | mediaTUM is behind a bot wall: open in a browser and read the rights/licence field. |
| `early-cycle-life` | https://data.matr.io/1/ | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `generative-learning-assisted-state-of-health-estimation-for-battery-recycling` | https://www.nature.com/articles/s41467-024-54454-0#Sec19 | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `hirf-battery-data-set-nasa` | https://phm-datasets.s3.amazonaws.com/NASA/15.+HIRF+Battery+Data+Set.zip | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `hnei-lg-icr18650c2-variability` | https://www.batteryarchive.org/study_summaries.html | Battery Archive states reuse terms per contributing group: open the study summary page and record the group's own policy. |
| `icformer-two-real-lfp-knee-cells` | https://github.com/nahuelcostac/ICFormer | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `improving-real-world-execution-of-optimised-trading-schedules-for-large-scale-battery-storage` | https://publications.rwth-aachen.de/record/1015732 | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `li-ion-battery-pack-cycling-dataset-with-cc-cv-charging-and-wltp-constant-discharge-profiles` | https://dataverse.csuc.cat/dataset.xhtml?persistentId=doi:10.34810/data2395 | CSUC Dataverse blocked automated access: check the "Terms" tab in a browser. |
| `lithium-inventory-tracking-as-a-nondestructive-battery-evaluation-method` | https://osf.io/2w4k3/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `lithium-ion-battery-aging-dataset-based-on-ev-real-driving-profiles` | https://osf.io/qsabn/?view_only=2a03b6c78ef14922a3e244f3d549de78 | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `nasa-battery-data-set` | https://phm-datasets.s3.amazonaws.com/NASA/5.+Battery+Data+Set.zip | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `osf-battery-magnetometry-archive` | https://osf.io/cw8zv/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `prognosis-of-multivariate-battery-state-via-transformers` | https://www.materialsdatafacility.org/detail/spacetimeformer_battery_v1.2 | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `randomized-battery-usage-data-set-nasa` | https://phm-datasets.s3.amazonaws.com/NASA/11.+Randomized+Battery+Usage+Data+Set.zip | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `rate-capability-ocv-impedance-and-half-cell-data-sodium-ion-and-lfp-batteries` | https://doi.org/10.14459/2024mp1762675 | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `rwth-48-cell-cycle-ageing` | https://publications.rwth-aachen.de/record/818642 | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `sandia-commercial-cell-degradation` | https://www.batteryarchive.org/study_summaries.html | Battery Archive states reuse terms per contributing group: open the study summary page and record the group's own policy. |
| `second-life-lithium-ion-battery-aging-dataset-based-on-grid-storage-cycling` | https://osf.io/8jnr5/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `source-data-internal-sensors-in-a-smart-battery-impact-on-local-graphite-lithiation` | https://www.nature.com/articles/s41467-024-54656-6#Sec14 | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `source-data-reuse-and-recycling-pathway-of-retired-batteries` | https://github.com/RuifeiMa/Reuse-and-recycling-pathway-of-retired-batteries | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `stanford-long-term-calendar-aging-dataset` | https://osf.io/ju325/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `tum-commercial-aging` | https://mediatum.ub.tum.de/1713382 | mediaTUM is behind a bot wall: open in a browser and read the rights/licence field. |
| `uconn-lco-gr-battery-fast-charging-dataset` | https://digitalcommons.lib.uconn.edu/reil_datasets/4/ | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
| `ul-purdue-degradation-safety` | https://www.batteryarchive.org/study_summaries.html | Battery Archive states reuse terms per contributing group: open the study summary page and record the group's own policy. |
| `umich-battery-expansion` | https://www.batteryarchive.org/study_summaries.html | Battery Archive states reuse terms per contributing group: open the study summary page and record the group's own policy. |
| `umich-formation-protocols` | https://www.batteryarchive.org/study_summaries.html | Battery Archive states reuse terms per contributing group: open the study summary page and record the group's own policy. |
| `vito-module-driving-profile-ageing` | https://data.4tu.nl/datasets/3b2f7917-0448-4860-8ab9-579e8874429d | Landing page stated no licence, or needs JavaScript. Check the page or the paper in a browser; if none is stated, record that explicitly. |
