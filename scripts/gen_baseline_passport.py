"""Build a conservative, catalogue-only Data Readiness Passport for a record.

Uses only these evidence levels: catalogue_recorded, not_assessed, not_applicable.
It never produces source_reviewed, desk_reviewed or caution_documented: those need a
person to review a source (or a relationship-graph entry) and are added by hand.
Wording mirrors the existing passports in docs/readiness_passports.json.
"""

def _join(xs):
    return ", ".join(xs)

def baseline_passport(d, flagged=False):
    url = d["url"]
    kind = d["source_type"].replace("_", " ")
    sig = [s for s in d.get("signals", []) if s]
    tasks = [t for t in d.get("tasks", []) if t]
    chem = (d.get("chemistry") or "").strip()
    chem_known = bool(chem) and chem.lower() not in {"not specified", "not stated", "unknown", "not_specified", "unspecified"}
    paper = d.get("paper") or ""
    task_url = paper if paper.startswith("https://") else url
    has_code = d["source_type"] in {"code_repository", "code_only"} or bool(d.get("code_url"))
    lic = d.get("license")
    dims = {
        "identity": dict(status="catalogue_recorded",
            finding=f"Original source link and resource identity recorded ({kind}). Version and primary-source identity not independently verified.",
            next_check="Check original creator, version, DOI, and whether this record is a dataset, software, paper, or portal.", evidence_url=url),
        "accessibility": dict(status="not_assessed",
            finding="Original landing page is linked; actual data-file download and access conditions have not been tested.",
            next_check="Try original files under the provider's permitted access route and record access date and checksums.", evidence_url=url),
        "measurements": (dict(status="catalogue_recorded",
            finding=f"Measurements listed in catalogue: {_join(sig)}. File-level signal coverage, sampling, and missingness are untested.",
            next_check="Inspect downloaded files and record columns, units, sampling frequency, completeness and cell counts.", evidence_url=url) if sig else
            dict(status="not_assessed", finding="No measurements are enumerated in the catalogue.",
            next_check="Inspect source documentation and, where permitted, raw files to identify recorded channels.", evidence_url=url)),
        "chemistry": (dict(status="catalogue_recorded",
            finding=f"Catalogue chemistry label: {chem}. Cell-level chemistries have not been independently verified.",
            next_check="Where applicable, cross-check actual cell metadata and variations within cohorts.", evidence_url=url) if chem_known else
            dict(status="not_assessed",
            finding=("Cell chemistry not established for this record." if chem.lower() == "unspecified" else "Battery chemistry is not established by the catalogue; confirm from original source files and cell specifications."),
            next_check="Where applicable, cross-check actual cell metadata and variations within cohorts.", evidence_url=url)),
        "labels_and_tasks": dict(status="catalogue_recorded",
            finding=f"Research tasks listed: {_join(tasks)}. Availability, definition and quality of ground-truth targets have not been verified.",
            next_check="Inspect target columns and original study protocol; distinguish measured labels from derived labels.", evidence_url=task_url),
        "cohort_independence": dict(status="not_assessed",
            finding="No relationship is recorded in the limited audited graph; independence is not established.",
            next_check="Audit cell and batch identifiers before pooling studies or creating train/test partitions."),
        "licensing": (dict(status="catalogue_recorded",
            finding=f"Licence recorded in catalogue: {lic}. Its applicability to each downloadable file has not been legally or source-level verified.",
            next_check="Read the source's current terms and verify commercial use, redistribution and derivative permissions.", evidence_url=d.get("license_evidence_url") or url) if lic else
            dict(status="not_assessed", finding="Licence and downstream reuse rights have not been established.",
            next_check="Check the original publisher's licence and any per-file restrictions.", evidence_url=url)),
        "reproducibility": (dict(status="catalogue_recorded",
            finding="A code resource is linked, but executable reproduction, environment, splits and numerical results have not been checked.",
            next_check="Run the provider's loader and reference scripts on permitted source data; document versions and checksums.", evidence_url=d.get("code_url") or url) if has_code else
            dict(status="not_assessed",
            finding="No independently tested loader, canonical split, checksums or reproducibility run is recorded.",
            next_check="Identify official loader/code and reproduce at least a minimal file-level integrity check.", evidence_url=url)),
    }
    return {"record_type": d["source_type"], "assessment_scope": "catalogue_metadata_only", "dimensions": dims}
