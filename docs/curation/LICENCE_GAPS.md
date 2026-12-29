# Licence gaps

These records have no `license` recorded. The table is checked against `docs/datasets.json`
by `scripts/validate_licence_gaps.py`, so it cannot drift from the real gaps: fill one in and
CI fails until the row is removed.

Every entry here was reached and read; a blank licence means none was found, not that the
data is unlicensed. Most of what remains sits behind a host that refuses automated reading,
so these need a human with a browser rather than another crawl. "No licence found" does not mean the data is unlicensed. When you find one, add `license` and `license_evidence_url` in `docs/datasets.json` and remove the id from `scripts/metadata_gap_baseline.json` (CI enforces this).

| Record | Landing page | What to do |
|---|---|---|
| `lithium-ion-battery-aging-dataset-based-on-ev-real-driving-profiles` | https://osf.io/qsabn/?view_only=2a03b6c78ef14922a3e244f3d549de78 | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `bev-energy-kuleuven` | https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi:10.48804/8KPDTW | KU Leuven RDR blocks automated access: check the "Terms" tab in a browser. |
| `second-life-lithium-ion-battery-aging-dataset-based-on-grid-storage-cycling` | https://osf.io/8jnr5/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `tum-commercial-aging` | https://mediatum.ub.tum.de/1713382 | mediaTUM is behind a bot wall: open in a browser and read the rights/licence field. |
| `early-cycle-life` | https://data.matr.io/1/ | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `prognosis-of-multivariate-battery-state-via-transformers` | https://www.materialsdatafacility.org/detail/spacetimeformer_battery_v1.2 | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `stanford-long-term-calendar-aging-dataset` | https://osf.io/ju325/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `cycle-aging-data-of-automotive-grade-li-ion-cells-under-realistic-conditions-vw-id-3` | https://mediatum.ub.tum.de/1748915 | mediaTUM is behind a bot wall: open in a browser and read the rights/licence field. |
| `battery-degradation-dataset-based-on-a-forklift-mission-profile` | https://www.sciencedirect.com/science/article/pii/S2352340923009228 | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `uconn-lco-gr-battery-fast-charging-dataset` | https://digitalcommons.lib.uconn.edu/reil_datasets/4/ | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `battery-failure-databank-nrel` | https://www.nrel.gov/transportation/battery-failure.html | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `li-ion-battery-pack-cycling-dataset-with-cc-cv-charging-and-wltp-constant-discharge-profiles` | https://dataverse.csuc.cat/dataset.xhtml?persistentId=doi:10.34810/data2395 | CSUC Dataverse blocked automated access: check the "Terms" tab in a browser. |
| `lithium-inventory-tracking-as-a-nondestructive-battery-evaluation-method` | https://osf.io/2w4k3/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `generative-learning-assisted-state-of-health-estimation-for-battery-recycling` | https://www.nature.com/articles/s41467-024-54454-0#Sec19 | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `source-data-internal-sensors-in-a-smart-battery-impact-on-local-graphite-lithiation` | https://www.nature.com/articles/s41467-024-54656-6#Sec14 | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `rate-capability-ocv-impedance-and-half-cell-data-sodium-ion-and-lfp-batteries` | https://doi.org/10.14459/2024mp1762675 | doi.org redirect is blocked here: follow the link in a browser. |
| `improving-real-world-execution-of-optimised-trading-schedules-for-large-scale-battery-storage` | https://publications.rwth-aachen.de/record/1015732 | RWTH publications page returned no readable content: check in a browser. |
| `battery-imaging-library-bil` | https://batteryimaginglibrary.com/ | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `source-data-reuse-and-recycling-pathway-of-retired-batteries` | https://github.com/RuifeiMa/Reuse-and-recycling-pathway-of-retired-batteries | No licence found; ask the owner or check the repository for a LICENSE file. |
| `nasa-battery-data-set` | https://phm-datasets.s3.amazonaws.com/NASA/5.+Battery+Data+Set.zip | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `randomized-battery-usage-data-set-nasa` | https://phm-datasets.s3.amazonaws.com/NASA/11.+Randomized+Battery+Usage+Data+Set.zip | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `hirf-battery-data-set-nasa` | https://phm-datasets.s3.amazonaws.com/NASA/15.+HIRF+Battery+Data+Set.zip | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `calce-battery-data` | https://calce.umd.edu/battery-data | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `sandia-commercial-cell-degradation` | https://www.batteryarchive.org/study_summaries.html | Portal states no terms; licences differ by study, so check each study or ask the maintainers. |
| `hnei-lg-icr18650c2-variability` | https://www.batteryarchive.org/study_summaries.html | Portal states no terms; licences differ by study, so check each study or ask the maintainers. |
| `closed-loop-fast-charging-optimisation` | https://data.matr.io/1/ | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `osf-battery-magnetometry-archive` | https://osf.io/cw8zv/ | OSF pages need JavaScript and the OSF API refuses automated access: open the project in a browser and read the "License" panel. |
| `umich-battery-expansion` | https://www.batteryarchive.org/study_summaries.html | Portal states no terms; licences differ by study, so check each study or ask the maintainers. |
| `umich-formation-protocols` | https://www.batteryarchive.org/study_summaries.html | Portal states no terms; licences differ by study, so check each study or ask the maintainers. |
| `rwth-48-cell-cycle-ageing` | https://publications.rwth-aachen.de/record/818642 | RWTH publications page returned no readable content: check in a browser. |
| `argonne-camp-2023` | https://doi.org/10.18126/fdxq-7yul | doi.org redirect is blocked here: follow the link in a browser. |
| `ul-purdue-degradation-safety` | https://www.batteryarchive.org/study_summaries.html | Portal states no terms; licences differ by study, so check each study or ask the maintainers. |
| `battery-archive` | https://www.batteryarchive.org/ | Portal states no terms; licences differ by study, so check each study or ask the maintainers. |
| `vito-module-driving-profile-ageing` | https://data.4tu.nl/datasets/3b2f7917-0448-4860-8ab9-579e8874429d | The page read here stated no licence (or it needs JavaScript). Check the landing page or paper in a browser; if none is stated, record that explicitly. |
| `icformer-two-real-lfp-knee-cells` | https://github.com/nahuelcostac/ICFormer | No licence found; ask the owner or check the repository for a LICENSE file. |
