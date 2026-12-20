"""Collect the comparison cohort for the adverse event layer: the same drugs without the partner.

The pair layer says what is reported when a benzodiazepine and fluvoxamine appear in
the same report. On its own that says nothing, because a reaction common to the pair
may be just as common for the benzodiazepine by itself. This collects reports that
name the drug but not the partner, which is the comparison the pair counts need.

The result is a per-term table of how often a reaction appears in the pair and how
often in the background, so a difference can be read instead of a raw count. A
difference in reporting is still a difference in what gets reported. It is not a
difference in risk, and the comparison carries that limit with it.

Written as a separate layer so the verified pair tables stay byte-identical.

Outputs:
  data/processed/faers_background_reports.csv
  data/processed/faers_background_reactions.csv
  data/processed/faers_profile_comparison.csv
  experiment/results/faers_background.json

Run:
  python experiment/acquire_faers_background.py
  python experiment/acquire_faers_background.py --offline
"""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from http_cache import JsonCache, RetrievalError, write_text  # noqa: E402
from acquire_faers import (API, PARTNER, PAGE, SERIOUS, OUTCOMES, SEX,  # noqa: E402
                           age_in_years, age_band)

ROOT = Path(__file__).resolve().parent.parent
COHORTS = ["DIAZEPAM", "LORAZEPAM", "ALPRAZOLAM", PARTNER]
MIN_TERM_COUNT = 5
FIRST_YEAR = 2004
LAST_YEAR = 2025


def background_query(drug):
    """Reports naming the drug and not naming the partner."""
    other = PARTNER if drug != PARTNER else "DIAZEPAM"
    clause = f'patient.drug.medicinalproduct:"{drug}"'
    if drug == PARTNER:
        clause += (' AND NOT (patient.drug.medicinalproduct:"DIAZEPAM"'
                   ' OR patient.drug.medicinalproduct:"LORAZEPAM"'
                   ' OR patient.drug.medicinalproduct:"ALPRAZOLAM")')
    else:
        clause += f' AND NOT patient.drug.medicinalproduct:"{other}"'
    return clause


def fetch(cache, label, params):
    payload, _, ref = cache.get("openfda", label, API, params=params, empty_on_404=True)
    return (payload, ref) if payload is not None else (None, None)


def collect(cache, drug, per_year):
    """Draw the cohort across years instead of from one end of the service's order.

    The whole-population count endpoint needs an API key this project does not use, so
    the background is a sample. Taking the first N reports would sample one end of
    whatever order the service returns, and reporting practice changes over the years.
    Drawing a fixed number from each year spreads the sample over the period the pair
    reports also span, which is what makes the two sides comparable.
    """
    base, rows, per_year_counts = background_query(drug), [], {}
    total, _ = fetch(cache, f"background-total-{drug.lower()}", {"search": base, "limit": 1})
    reported = ((total or {}).get("meta", {}).get("results", {}) or {}).get("total", 0)
    for year in range(FIRST_YEAR, LAST_YEAR + 1):
        search = f"{base} AND receivedate:[{year}0101 TO {year}1231]"
        drawn, skip = 0, 0
        while drawn < per_year:
            payload, ref = fetch(cache, f"background-{drug.lower()}-{year}-{skip}",
                                 {"search": search, "limit": min(PAGE, per_year - drawn),
                                  "skip": skip})
            if payload is None:
                break
            page = payload.get("results", [])
            rows.extend((item, ref) for item in page)
            drawn += len(page)
            skip += PAGE
            year_total = payload.get("meta", {}).get("results", {}).get("total", 0)
            if not page or skip >= year_total:
                break
        per_year_counts[year] = drawn
    return rows, reported, per_year_counts


def flatten(drug, records):
    reports, reactions = [], []
    cohort = f"{drug.lower()} without partner"
    for item, ref in records:
        patient = item.get("patient") or {}
        years = age_in_years(patient)
        report_id = item.get("safetyreportid")
        terms = patient.get("reaction") or []
        reports.append({
            "cohort": cohort, "safetyreportid": report_id,
            "receivedate": item.get("receivedate"), "occurcountry": item.get("occurcountry"),
            "serious": SERIOUS.get(str(item.get("serious")), "not reported"),
            "outcomes": "|".join(name for key, name in OUTCOMES.items()
                                 if str(item.get(key)) == "1"),
            "patient_sex": SEX.get(str(patient.get("patientsex")), "not reported"),
            "patient_age_years": years, "patient_age_band": age_band(years),
            "reported_drug_count": len(patient.get("drug") or []),
            "reported_reaction_count": len(terms), "raw_path": ref})
        for entry in terms:
            reactions.append({"cohort": cohort, "safetyreportid": report_id,
                              "reactionmeddrapt": entry.get("reactionmeddrapt"),
                              "reactionoutcome": entry.get("reactionoutcome"), "raw_path": ref})
    return reports, reactions


def pair_reactions():
    """The reaction rows already collected for the pair layer, grouped by pair."""
    path = ROOT / "data/processed/faers_report_reactions.csv"
    grouped = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            grouped.setdefault(row["pair"], []).append(row["reactionmeddrapt"])
    return grouped


def pair_report_counts():
    path = ROOT / "data/processed/faers_reports.csv"
    counts = Counter()
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            counts[row["pair"]] += 1
    return counts


def compare(pair_terms, pair_total, background_terms, background_total):
    """Share of reports mentioning each term, in the pair and in the background."""
    rows = []
    for term, count in Counter(pair_terms).items():
        if count < MIN_TERM_COUNT:
            continue
        back = background_terms.get(term, 0)
        pair_share = count / pair_total if pair_total else 0.0
        back_share = back / background_total if background_total else 0.0
        rows.append({
            "reactionmeddrapt": term,
            "pair_reports_with_term": count, "pair_reports": pair_total,
            "pair_share_percent": round(100 * pair_share, 2),
            "background_reports_with_term": back, "background_reports": background_total,
            "background_share_percent": round(100 * back_share, 2),
            "share_difference_points": round(100 * (pair_share - back_share), 2),
            "share_ratio": round(pair_share / back_share, 2) if back_share else None})
    return sorted(rows, key=lambda r: -r["share_difference_points"])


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
    parser.add_argument("--reports-per-year", type=int, default=250)
    parser.add_argument("--request-budget", type=int, default=900)
    args = parser.parse_args()

    JsonCache.max_requests = args.request_budget
    cache = JsonCache(ROOT, offline=args.offline, log_name="faers_background_requests.jsonl",
                      raw_root="data/raw/faers_background")
    spent = len(cache.history)

    all_reports, all_reactions, cohort_totals, available, spread = [], [], {}, {}, {}
    for drug in COHORTS:
        cohort = f"{drug.lower()} without partner"
        records, total, per_year = collect(cache, drug, args.reports_per_year)
        reports, reactions = flatten(drug, records)
        all_reports.extend(reports)
        all_reactions.extend(reactions)
        cohort_totals[cohort] = len(reports)
        available[cohort] = total or 0
        spread[cohort] = {str(y): n for y, n in per_year.items() if n}
        print(f"  {drug.lower():12s} sampled {len(reports):>6,} of {total or 0:>8,} reported, "
              f"across {len(spread[cohort])} years")

    by_cohort = {}
    for row in all_reactions:
        by_cohort.setdefault(row["cohort"], []).append(row["reactionmeddrapt"])

    pair_terms, pair_counts = pair_reactions(), pair_report_counts()
    comparison = []
    for drug in COHORTS[:3]:
        pair = f"{drug.lower()}+{PARTNER.lower()}"
        cohort = f"{drug.lower()} without partner"
        rows = compare(pair_terms.get(pair, []), pair_counts.get(pair, 0),
                       Counter(by_cohort.get(cohort, [])), cohort_totals.get(cohort, 0))
        for row in rows:
            row["pair"] = pair
        comparison.extend(rows)
        top = rows[:3]
        print(f"\n{pair}: {len(rows)} terms compared")
        for row in top:
            print(f"    {row['reactionmeddrapt'][:38]:40s} "
                  f"pair {row['pair_share_percent']:>5.1f}%  "
                  f"background {row['background_share_percent']:>5.1f}%")

    written = {
        "faers_background_reports.csv": save("data/processed/faers_background_reports.csv",
            all_reports, ["cohort", "safetyreportid", "receivedate", "occurcountry", "serious",
                          "outcomes", "patient_sex", "patient_age_years", "patient_age_band",
                          "reported_drug_count", "reported_reaction_count", "raw_path"]),
        "faers_background_reactions.csv": save("data/processed/faers_background_reactions.csv",
            all_reactions, ["cohort", "safetyreportid", "reactionmeddrapt", "reactionoutcome",
                            "raw_path"]),
        "faers_profile_comparison.csv": save("data/processed/faers_profile_comparison.csv",
            comparison, ["pair", "reactionmeddrapt", "pair_reports_with_term", "pair_reports",
                         "pair_share_percent", "background_reports_with_term",
                         "background_reports", "background_share_percent",
                         "share_difference_points", "share_ratio"]),
    }

    summary = {
        "status": "faers_background_complete",
        "what_this_is": "Reports naming each drug but not the partner, used as the comparison "
            "the pair counts need. A term common to the pair may be just as common for the "
            "benzodiazepine by itself, and only the comparison separates the two.",
        "comparison_basis": "The whole-population count endpoint needs an API key this project "
            "does not use, so the background is a sample. It is drawn year by year rather than "
            "from one end of the service's order, because reporting practice changes over time "
            "and the pair reports span the same period. Background shares are therefore sample "
            "shares and carry sampling error; the pair side is the complete retrieved set.",
        "cohorts_sampled": cohort_totals,
        "cohort_sample_by_year": spread,
        "cohorts_reported_total": available,
        "reaction_rows": len(all_reactions),
        "terms_compared": len(comparison),
        "largest_differences": [
            {k: row[k] for k in ("pair", "reactionmeddrapt", "pair_share_percent",
                                 "background_share_percent", "share_difference_points")}
            for row in sorted(comparison, key=lambda r: -r["share_difference_points"])[:10]],
        "minimum_term_count": MIN_TERM_COUNT,
        "sampling_years": f"{FIRST_YEAR}-{LAST_YEAR}",
        "rows_written": written,
        "total_rows_written": sum(written.values()),
        "requests_used_this_run": len(cache.history) - spent,
        "interpretation_limit": (
            "Both cohorts are spontaneous reports, so neither share is an incidence and the "
            "difference between them is not a risk difference. Reports are submitted for many "
            "reasons, a combination under suspicion is reported differently from a single "
            "drug, and the retrieved cohorts are bounded samples of the reported totals. The "
            "comparison says what is reported differently, not what happens more often. The "
            "background share is a sample estimate, so a small difference is not a finding."),
    }
    out = ROOT / "experiment/results/faers_background.json"
    write_text(out, json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(f"\nwrote {out.relative_to(ROOT)}")
    print(f"rows written: {summary['total_rows_written']:,}")
    print(f"requests used this run: {summary['requests_used_this_run']}")


if __name__ == "__main__":
    try:
        main()
    except RetrievalError as exc:
        raise SystemExit(f"Retrieval failed: {exc}")
