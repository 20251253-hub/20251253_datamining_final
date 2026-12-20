"""Collect the full activity record, the approved labels and the trial registrations.

Three layers of depth around the same compounds.

ChEMBL was queried earlier for human-target activity only. That subset answers the
target question but understates how much has been measured. This takes every activity
record for the screened compounds, whatever the organism or assay type, so coverage
can be stated from the whole record rather than from the slice the analysis used.

openFDA drug labels carry the interaction warnings the regulator approved. Those are
the existing position on these combinations, against which the data can be read.

ClinicalTrials.gov carries the registered studies, which say what has been tested in
people rather than in assays.

Outputs:
  data/processed/depth_chembl_activities.csv
  data/processed/depth_chembl_coverage.csv
  data/processed/depth_labels.csv
  data/processed/depth_label_interactions.csv
  data/processed/depth_trials.csv
  experiment/results/depth_sources.json

Run:
  python experiment/acquire_depth_sources.py
  python experiment/acquire_depth_sources.py --offline
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from http_cache import JsonCache, RetrievalError, write_text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CHEMBL = "https://www.ebi.ac.uk/chembl/api/data/activity.json"
LABELS = "https://api.fda.gov/drug/label.json"
TRIALS = "https://clinicaltrials.gov/api/v2/studies"
PARTNER_NAME = "fluvoxamine"
PAGE = 1000
TRIAL_PAGE = 100
MAX_ACTIVITIES = 20000
PARTNER_PATTERN = re.compile(r"fluvoxamin", re.I)


def load(relative):
    path = ROOT / relative
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def screened():
    """The class members that resolved to ChEMBL, plus the partner."""
    out = {}
    for row in load("data/processed/benzo_class_molecules.csv"):
        if row.get("molecule_chembl_id"):
            out[row["molecule_chembl_id"]] = row["incb_name"].lower()
    out.setdefault("CHEMBL814", PARTNER_NAME)
    # A renamed column would leave this nearly empty and the run would still finish, writing
    # a summary that quietly describes one compound. The screen resolved 32, so refuse to
    # proceed on a handful rather than report a number that looks like a result.
    if len(out) < 10:
        raise RetrievalError(
            f"Only {len(out)} compounds resolved from benzo_class_molecules.csv; "
            "expected the screened class. Check the molecule_chembl_id column.")
    return out


def fetch(cache, source, label, url, params):
    payload, _, ref = cache.get(source, label, url, params=params, empty_on_404=True)
    return payload, ref


def activities_for(cache, chembl_id, name):
    rows, offset, total = [], 0, None
    while offset < MAX_ACTIVITIES:
        payload, ref = fetch(cache, "chembl", f"activity-{chembl_id}-{offset}", CHEMBL,
                             {"molecule_chembl_id": chembl_id, "limit": PAGE, "offset": offset})
        if payload is None:
            break
        page = payload.get("activities", [])
        for item in page:
            rows.append({
                "chembl_id": chembl_id, "compound": name,
                "activity_id": item.get("activity_id"),
                "assay_chembl_id": item.get("assay_chembl_id"),
                "assay_type": item.get("assay_type"),
                "assay_description": (item.get("assay_description") or "")[:300],
                "target_chembl_id": item.get("target_chembl_id"),
                "target_pref_name": item.get("target_pref_name"),
                "target_organism": item.get("target_organism"),
                "standard_type": item.get("standard_type"),
                "standard_relation": item.get("standard_relation"),
                "standard_value": item.get("standard_value"),
                "standard_units": item.get("standard_units"),
                "pchembl_value": item.get("pchembl_value"),
                "activity_comment": item.get("activity_comment"),
                "document_chembl_id": item.get("document_chembl_id"),
                "src_id": item.get("src_id"), "raw_path": ref})
        total = (payload.get("page_meta") or {}).get("total_count", 0)
        offset += PAGE
        if not page or offset >= total:
            break
    return rows, total or 0


def label_rows(cache, name):
    payload, ref = fetch(cache, "openfda", f"label-{name}", LABELS,
                         {"search": f'openfda.generic_name:"{name}"', "limit": 10})
    rows, interactions = [], []
    for item in (payload or {}).get("results", []):
        openfda = item.get("openfda") or {}
        set_id = item.get("set_id")
        rows.append({
            "compound": name, "set_id": set_id,
            "effective_time": item.get("effective_time"),
            "brand_name": "|".join(openfda.get("brand_name", [])[:5]),
            "generic_name": "|".join(openfda.get("generic_name", [])[:5]),
            "manufacturer_name": "|".join(openfda.get("manufacturer_name", [])[:3]),
            "route": "|".join(openfda.get("route", [])[:3]),
            "has_drug_interactions_section": bool(item.get("drug_interactions")),
            "has_boxed_warning": bool(item.get("boxed_warning")), "raw_path": ref})
        for field in ("drug_interactions", "boxed_warning", "warnings_and_cautions", "warnings"):
            for text in item.get(field) or []:
                mentions = bool(PARTNER_PATTERN.search(text))
                interactions.append({
                    "compound": name, "set_id": set_id, "section": field,
                    "mentions_partner": mentions,
                    "text_characters": len(text), "excerpt": text[:600], "raw_path": ref})
    return rows, interactions


def trial_rows(cache, name):
    rows, token, page = [], None, 0
    while page < 5:
        params = {"query.intr": name, "pageSize": TRIAL_PAGE,
                  "fields": ("NCTId|BriefTitle|OverallStatus|Phase|StudyType|Condition"
                             "|InterventionName|EnrollmentCount|StartDate|CompletionDate")}
        if token:
            params["pageToken"] = token
        payload, ref = fetch(cache, "clinicaltrials", f"trials-{name}-{page}", TRIALS, params)
        if payload is None:
            break
        for study in payload.get("studies", []):
            protocol = study.get("protocolSection") or {}
            ident = protocol.get("identificationModule") or {}
            status = protocol.get("statusModule") or {}
            design = protocol.get("designModule") or {}
            arms = protocol.get("armsInterventionsModule") or {}
            conditions = protocol.get("conditionsModule") or {}
            names = [i.get("name") for i in arms.get("interventions") or [] if i.get("name")]
            rows.append({
                "query_compound": name, "nct_id": ident.get("nctId"),
                "brief_title": (ident.get("briefTitle") or "")[:300],
                "overall_status": status.get("overallStatus"),
                "study_type": design.get("studyType"),
                "phases": "|".join(design.get("phases") or []),
                "enrollment": (design.get("enrollmentInfo") or {}).get("count"),
                "start_date": (status.get("startDateStruct") or {}).get("date"),
                "completion_date": (status.get("completionDateStruct") or {}).get("date"),
                "conditions": "|".join((conditions.get("conditions") or [])[:6]),
                "interventions": "|".join(names[:6]),
                "mentions_partner": any(PARTNER_PATTERN.search(n) for n in names),
                "raw_path": ref})
        token = payload.get("nextPageToken")
        page += 1
        if not token:
            break
    return rows


def save(relative, rows, columns):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--request-budget", type=int, default=900)
    args = parser.parse_args()

    JsonCache.max_requests = args.request_budget
    cache = JsonCache(ROOT, offline=args.offline, log_name="depth_requests.jsonl",
                      raw_root="data/raw/depth")
    spent = len(cache.history)

    selected = screened()
    activities, coverage = [], []
    for chembl_id, name in sorted(selected.items(), key=lambda kv: kv[1]):
        rows, total = activities_for(cache, chembl_id, name)
        activities.extend(rows)
        organisms = Counter(r["target_organism"] for r in rows if r["target_organism"])
        coverage.append({
            "chembl_id": chembl_id, "compound": name, "records_reported": total,
            "records_retrieved": len(rows),
            "distinct_targets": len({r["target_chembl_id"] for r in rows if r["target_chembl_id"]}),
            "distinct_assays": len({r["assay_chembl_id"] for r in rows if r["assay_chembl_id"]}),
            "distinct_documents": len({r["document_chembl_id"] for r in rows
                                       if r["document_chembl_id"]}),
            "human_records": organisms.get("Homo sapiens", 0),
            "distinct_organisms": len(organisms),
            "with_pchembl": sum(1 for r in rows if r["pchembl_value"])})
        print(f"  {name:22s} {len(rows):>6,} of {total:>6,} records")

    print()
    labels, label_interactions = [], []
    for name in sorted(set(selected.values())):
        rows, interactions = label_rows(cache, name)
        labels.extend(rows)
        label_interactions.extend(interactions)
    partner_mentions = sum(1 for r in label_interactions if r["mentions_partner"])
    print(f"labels: {len(labels)}   warning sections: {len(label_interactions)}   "
          f"naming the partner: {partner_mentions}")

    trials = []
    for name in sorted(set(selected.values())):
        trials.extend(trial_rows(cache, name))
    print(f"trials: {len(trials)}   naming the partner in an intervention: "
          f"{sum(1 for r in trials if r['mentions_partner'])}")

    written = {
        "depth_chembl_activities.csv": save("data/processed/depth_chembl_activities.csv",
            activities, ["chembl_id", "compound", "activity_id", "assay_chembl_id", "assay_type",
                         "assay_description", "target_chembl_id", "target_pref_name",
                         "target_organism", "standard_type", "standard_relation",
                         "standard_value", "standard_units", "pchembl_value", "activity_comment",
                         "document_chembl_id", "src_id", "raw_path"]),
        "depth_chembl_coverage.csv": save("data/processed/depth_chembl_coverage.csv", coverage,
            ["chembl_id", "compound", "records_reported", "records_retrieved", "distinct_targets",
             "distinct_assays", "distinct_documents", "human_records", "distinct_organisms",
             "with_pchembl"]),
        "depth_labels.csv": save("data/processed/depth_labels.csv", labels,
            ["compound", "set_id", "effective_time", "brand_name", "generic_name",
             "manufacturer_name", "route", "has_drug_interactions_section", "has_boxed_warning",
             "raw_path"]),
        "depth_label_interactions.csv": save("data/processed/depth_label_interactions.csv",
            label_interactions, ["compound", "set_id", "section", "mentions_partner",
                                 "text_characters", "excerpt", "raw_path"]),
        "depth_trials.csv": save("data/processed/depth_trials.csv", trials,
            ["query_compound", "nct_id", "brief_title", "overall_status", "study_type", "phases",
             "enrollment", "start_date", "completion_date", "conditions", "interventions",
             "mentions_partner", "raw_path"]),
    }

    human = sum(r["human_records"] for r in coverage)
    summary = {
        "status": "depth_sources_complete",
        "chembl": {
            "compounds": len(coverage),
            "records_retrieved": len(activities),
            "human_records": human,
            "records_reported": sum(r["records_reported"] for r in coverage),
            "distinct_targets": len({r["target_chembl_id"] for r in activities
                                     if r["target_chembl_id"]}),
            "distinct_assays": len({r["assay_chembl_id"] for r in activities
                                    if r["assay_chembl_id"]}),
            "distinct_documents": len({r["document_chembl_id"] for r in activities
                                       if r["document_chembl_id"]}),
            "assay_types": dict(Counter(r["assay_type"] for r in activities if r["assay_type"])),
            "top_organisms": dict(Counter(r["target_organism"] for r in activities
                                          if r["target_organism"]).most_common(8)),
            "retrieval_was_complete": all(r["records_retrieved"] == r["records_reported"]
                                          for r in coverage),
            "reading": "The analysis used the human-target subset. This is the whole record, "
                "which says how much of the measured evidence that subset represents.",
            "not_the_same_count_as_the_class_screen": (
                "The class screen counted human-target activity for the subset of compounds it "
                "resolved and filtered to its own assay criteria. This counts every record "
                "whose target organism is human, across all screened compounds. The two are "
                "different measurements of different sets and must not be presented as one "
                "number or compared as if one contradicted the other.")},
        "labels": {
            "labels_retrieved": len(labels),
            "with_drug_interactions_section": sum(1 for r in labels
                                                  if r["has_drug_interactions_section"]),
            "with_boxed_warning": sum(1 for r in labels if r["has_boxed_warning"]),
            "warning_sections": len(label_interactions),
            "sections_naming_the_partner": partner_mentions,
            "reading": "Approved label text is the existing regulatory position, not a result "
                "measured here."},
        "trials": {
            "registrations": len(trials),
            "naming_the_partner": sum(1 for r in trials if r["mentions_partner"]),
            "by_status": dict(Counter(r["overall_status"] for r in trials
                                      if r["overall_status"]).most_common(8)),
            "with_enrollment": sum(1 for r in trials if r["enrollment"]),
            "reading": "A registration records that a study was planned, not that it reported "
                "a result or that the result applies to this combination."},
        "rows_written": written,
        "total_rows_written": sum(written.values()),
        "requests_used_this_run": len(cache.history) - spent,
        "interpretation_limit": (
            "Retrieval is bounded per compound. Where the retrieved count equals the reported "
            "count the layer holds every record the resource lists; elsewhere it is a floor and "
            "not a census. Activity records mix assay types, organisms and "
            "activity standards, so they must not be pooled into one potency claim. Label text "
            "and trial registrations are documents, not measurements made in this project."),
    }
    out = ROOT / "experiment/results/depth_sources.json"
    write_text(out, json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(f"\nwrote {out.relative_to(ROOT)}")
    print(f"rows written: {summary['total_rows_written']:,}")
    print(f"requests used this run: {summary['requests_used_this_run']}")


if __name__ == "__main__":
    try:
        main()
    except RetrievalError as exc:
        raise SystemExit(f"Retrieval failed: {exc}")
