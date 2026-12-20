"""Collect FDA adverse event reports for the benzodiazepine-fluvoxamine combinations.

Everything the report says so far about the two combinations comes from
pharmacokinetics: enzyme routes, clearance, half-life. None of it says whether
anything was ever reported in patients taking both. openFDA's FAERS holds
spontaneous reports, and both core combinations appear in it, so the question
can at least be asked of real-world data.

What a spontaneous report system can and cannot answer governs every column
here. Report counts are counts of reports. They carry reporting behaviour,
prescription volume and media attention, so they are not incidence, not risk,
and not evidence that a drug caused the event. Two combinations cannot be
ranked by their report totals. What the counts do support is a description of
which events were reported, how serious the reporters judged them, and in whom.

This is a separate layer, like the class screen: its own request ledger, its own
raw directory, and no path into the frozen public subset that
`verify_raw_normalization.py` replays.

Outputs:
  data/processed/faers_pair_counts.csv        co-reporting totals, class-wide
  data/processed/faers_reports.csv            one row per report
  data/processed/faers_report_drugs.csv       one row per report x drug
  data/processed/faers_report_reactions.csv   one row per report x reaction
  data/processed/faers_reaction_profiles.csv  reaction term distribution per pair
  data/processed/faers_demographics.csv       age, sex and outcome distributions
  experiment/results/faers_screen.json

Run:
  python experiment/acquire_faers.py
  python experiment/acquire_faers.py --offline
"""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from http_cache import JsonCache, RetrievalError, write_text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.fda.gov/drug/event.json"
PARTNER = "FLUVOXAMINE"
CORE = ["DIAZEPAM", "LORAZEPAM", "ALPRAZOLAM"]
PAGE = 100
MAX_REPORTS_PER_PAIR = 1000

# FAERS codes kept as labels so no row in the output needs the codebook to be read.
SERIOUS = {"1": "serious", "2": "non-serious"}
OUTCOMES = {"seriousnessdeath": "death", "seriousnesshospitalization": "hospitalisation",
            "seriousnesslifethreatening": "life-threatening",
            "seriousnessdisabling": "disabling", "seriousnesscongenitalanomali": "congenital anomaly",
            "seriousnessother": "other serious condition"}
SEX = {"1": "male", "2": "female"}
AGE_UNIT = {"800": "decade", "801": "year", "802": "month", "803": "week", "804": "day", "805": "hour"}


def pair_query(drug):
    return (f'patient.drug.medicinalproduct:"{drug}" '
            f'AND patient.drug.medicinalproduct:"{PARTNER}"')


def fetch(cache, label, params, *, allow_missing=False):
    """openFDA answers 404 for an empty result set, which is data, not an error.

    The cache stores that emptiness, so an offline replay reproduces the same result
    instead of stopping at the first query that matched nothing.
    """
    payload, _, ref = cache.get("openfda", label, API, params=params,
                                empty_on_404=allow_missing)
    return (payload, ref) if payload is not None else (None, None)


def total_for(cache, label, search):
    payload, ref = fetch(cache, label, {"search": search, "limit": 1}, allow_missing=True)
    if payload is None:
        return 0, None
    return payload.get("meta", {}).get("results", {}).get("total", 0), ref


def counted(cache, label, search, field, limit=100):
    payload, ref = fetch(cache, label, {"search": search, "count": field, "limit": limit},
                         allow_missing=True)
    if payload is None:
        return [], None
    return payload.get("results", []), ref


def age_in_years(patient):
    value, unit = patient.get("patientonsetage"), patient.get("patientonsetageunit")
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    factor = {"800": 10.0, "801": 1.0, "802": 1 / 12, "803": 1 / 52, "804": 1 / 365,
              "805": 1 / 8760}.get(unit)
    return round(value * factor, 1) if factor else None


def age_band(years):
    if years is None:
        return "not reported"
    for upper, label in ((18, "under 18"), (45, "18-44"), (65, "45-64"), (75, "65-74")):
        if years < upper:
            return label
    return "75 and over"


def reports_for(cache, drug):
    """Pull the reports themselves, bounded, so demographics are not taken on trust."""
    search, collected, skip = pair_query(drug), [], 0
    while skip < MAX_REPORTS_PER_PAIR:
        payload, ref = fetch(cache, f"reports-{drug.lower()}-{skip}",
                             {"search": search, "limit": PAGE, "skip": skip},
                             allow_missing=True)
        if payload is None:
            break
        page = payload.get("results", [])
        for item in page:
            collected.append((item, ref))
        total = payload.get("meta", {}).get("results", {}).get("total", 0)
        skip += PAGE
        if not page or skip >= total:
            break
    return collected


def flatten(drug, records):
    reports, drugs, reactions = [], [], []
    for item, ref in records:
        patient = item.get("patient") or {}
        years = age_in_years(patient)
        outcomes = [name for key, name in OUTCOMES.items() if str(item.get(key)) == "1"]
        report_id = item.get("safetyreportid")
        listed = patient.get("drug") or []
        terms = patient.get("reaction") or []
        reports.append({
            "pair": f"{drug.lower()}+{PARTNER.lower()}", "safetyreportid": report_id,
            "receivedate": item.get("receivedate"), "occurcountry": item.get("occurcountry"),
            "primarysource_qualification": (item.get("primarysource") or {}).get("qualification"),
            "serious": SERIOUS.get(str(item.get("serious")), "not reported"),
            "outcomes": "|".join(outcomes), "patient_sex": SEX.get(str(patient.get("patientsex")),
                                                                  "not reported"),
            "patient_age_years": years, "patient_age_band": age_band(years),
            "reported_drug_count": len(listed), "reported_reaction_count": len(terms),
            "raw_path": ref})
        for entry in listed:
            drugs.append({
                "pair": f"{drug.lower()}+{PARTNER.lower()}", "safetyreportid": report_id,
                "medicinalproduct": entry.get("medicinalproduct"),
                "drugcharacterization": entry.get("drugcharacterization"),
                "drugindication": entry.get("drugindication"),
                "drugstructuredosagenumb": entry.get("drugstructuredosagenumb"),
                "drugstructuredosageunit": entry.get("drugstructuredosageunit"),
                "actiondrug": entry.get("actiondrug"), "raw_path": ref})
        for entry in terms:
            reactions.append({
                "pair": f"{drug.lower()}+{PARTNER.lower()}", "safetyreportid": report_id,
                "reactionmeddrapt": entry.get("reactionmeddrapt"),
                "reactionoutcome": entry.get("reactionoutcome"), "raw_path": ref})
    return reports, drugs, reactions


def class_members():
    path = ROOT / "data/processed/benzo_class_molecules.csv"
    if not path.exists():
        return [{"incb_name": name} for name in CORE]
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def save_csv(relative, rows, columns):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Cached responses only.")
    parser.add_argument("--request-budget", type=int, default=400)
    args = parser.parse_args()

    JsonCache.max_requests = args.request_budget
    cache = JsonCache(ROOT, offline=args.offline, log_name="faers_requests.jsonl",
                      raw_root="data/raw/faers")
    spent = len(cache.history)

    partner_total, _ = total_for(cache, "partner-total",
                                 f'patient.drug.medicinalproduct:"{PARTNER}"')
    print(f"{PARTNER} reports: {partner_total}")

    pair_rows = []
    for member in class_members():
        name = (member.get("incb_name") or "").upper()
        if not name:
            continue
        alone, _ = total_for(cache, f"alone-{name.lower()}",
                             f'patient.drug.medicinalproduct:"{name}"')
        together, _ = total_for(cache, f"pair-{name.lower()}", pair_query(name))
        pair_rows.append({
            "benzodiazepine": name.lower(), "partner": PARTNER.lower(),
            "reports_with_benzodiazepine": alone, "reports_with_partner": partner_total,
            "reports_with_both": together,
            "share_of_benzodiazepine_reports": round(together / alone, 5) if alone else None,
            "share_of_partner_reports": round(together / partner_total, 5) if partner_total else None,
            "incb_ids_code": member.get("incb_ids_code", ""),
            "incb_schedule": member.get("incb_schedule", "")})
    pair_rows.sort(key=lambda r: -r["reports_with_both"])
    co_reported = [r for r in pair_rows if r["reports_with_both"]]
    print(f"class members co-reported with {PARTNER.lower()}: "
          f"{len(co_reported)} / {len(pair_rows)}")

    reports, drugs, reactions, profiles, demographics = [], [], [], [], []
    for drug in CORE:
        records = reports_for(cache, drug)
        r, d, x = flatten(drug, records)
        reports += r
        drugs += d
        reactions += x
        pair = f"{drug.lower()}+{PARTNER.lower()}"
        terms, _ = counted(cache, f"reactions-{drug.lower()}", pair_query(drug),
                           "patient.reaction.reactionmeddrapt.exact")
        total_terms = sum(t["count"] for t in terms) or 1
        for rank, term in enumerate(terms[:50], 1):
            profiles.append({"pair": pair, "rank": rank, "reaction_term": term["term"],
                             "reports": term["count"],
                             "share_of_pair_reaction_mentions": round(term["count"] / total_terms, 5)})
        band = Counter(row["patient_age_band"] for row in r)
        sex = Counter(row["patient_sex"] for row in r)
        serious = Counter(row["serious"] for row in r)
        outcome = Counter(name for row in r for name in row["outcomes"].split("|") if name)
        for group, counts in (("age band", band), ("sex", sex), ("seriousness", serious),
                              ("serious outcome", outcome)):
            for key, value in sorted(counts.items(), key=lambda kv: -kv[1]):
                demographics.append({"pair": pair, "grouping": group, "category": key,
                                     "reports": value,
                                     "share_of_pair_reports": round(value / len(r), 5) if r else None})
        print(f"  {pair}: {len(r)} reports, {len(x)} reaction rows, {len(terms)} distinct terms")

    counts = {
        "faers_pair_counts.csv": save_csv("data/processed/faers_pair_counts.csv", pair_rows,
            ["benzodiazepine", "partner", "reports_with_benzodiazepine", "reports_with_partner",
             "reports_with_both", "share_of_benzodiazepine_reports", "share_of_partner_reports",
             "incb_ids_code", "incb_schedule"]),
        "faers_reports.csv": save_csv("data/processed/faers_reports.csv", reports,
            ["pair", "safetyreportid", "receivedate", "occurcountry",
             "primarysource_qualification", "serious", "outcomes", "patient_sex",
             "patient_age_years", "patient_age_band", "reported_drug_count",
             "reported_reaction_count", "raw_path"]),
        "faers_report_drugs.csv": save_csv("data/processed/faers_report_drugs.csv", drugs,
            ["pair", "safetyreportid", "medicinalproduct", "drugcharacterization",
             "drugindication", "drugstructuredosagenumb", "drugstructuredosageunit",
             "actiondrug", "raw_path"]),
        "faers_report_reactions.csv": save_csv("data/processed/faers_report_reactions.csv", reactions,
            ["pair", "safetyreportid", "reactionmeddrapt", "reactionoutcome", "raw_path"]),
        "faers_reaction_profiles.csv": save_csv("data/processed/faers_reaction_profiles.csv", profiles,
            ["pair", "rank", "reaction_term", "reports", "share_of_pair_reaction_mentions"]),
        "faers_demographics.csv": save_csv("data/processed/faers_demographics.csv", demographics,
            ["pair", "grouping", "category", "reports", "share_of_pair_reports"]),
    }

    shared_terms = {}
    for pair in {row["pair"] for row in profiles}:
        shared_terms[pair] = {row["reaction_term"] for row in profiles if row["pair"] == pair}
    pairs = sorted(shared_terms)
    common = set.intersection(*shared_terms.values()) if shared_terms else set()

    summary = {
        "status": "faers_screen_complete",
        "source": "openFDA drug/event (FDA Adverse Event Reporting System)",
        "partner": PARTNER.lower(), "partner_reports": partner_total,
        "class_members_queried": len(pair_rows),
        "class_members_co_reported": len(co_reported),
        "co_reporting_totals": {r["benzodiazepine"]: r["reports_with_both"] for r in co_reported},
        "core_pairs_retrieved": {row: sum(1 for r in reports if r["pair"] == row)
                                 for row in sorted({r["pair"] for r in reports})},
        "rows_written": counts,
        "total_rows_written": sum(counts.values()),
        "reaction_terms_in_all_core_pairs": sorted(common),
        "pairs_compared": pairs,
        "requests_used_this_run": len(cache.history) - spent,
        "interpretation_limit": (
            "FAERS holds spontaneous reports. A count is a count of reports, shaped by "
            "reporting behaviour, prescription volume and attention, so it is not an "
            "incidence, not a risk, and not evidence that a drug caused the event. Reports "
            "listing two drugs do not establish an interaction, and the two combinations "
            "cannot be ranked against each other by their totals. Age and sex are reported "
            "fields and are frequently absent."),
    }
    out = ROOT / "experiment/results/faers_screen.json"
    write_text(out, json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(f"\nwrote {out.relative_to(ROOT)}")
    print(f"rows written: {summary['total_rows_written']}")
    print(f"requests used this run: {summary['requests_used_this_run']}")


if __name__ == "__main__":
    try:
        main()
    except RetrievalError as exc:
        raise SystemExit(f"Retrieval failed: {exc}")
