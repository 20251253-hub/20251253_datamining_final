"""Screen the INCB benzodiazepine class against human targets in ChEMBL.

The paired analysis in `analyze.py` stays scoped to diazepam, lorazepam and
fluvoxamine, because those three are the compounds with aligned human
pharmacokinetic evidence. This script adds the breadth layer around them: it
takes every benzodiazepine-class entry on the INCB Green and Yellow Lists,
resolves it to ChEMBL, and records how much human-target activity data each one
has. That is what the selection funnel in the report is counted from, and it is
also how the shared-target claim is tested across the class rather than on one
pair.

This layer keeps its own request ledger and raw directory. The twelve frozen
`public_*.csv` tables, their raw responses under `data/raw/public/` and
`data/provenance/public_requests.jsonl` are the verified subset that
`verify_raw_normalization.py` replays, and nothing here is allowed to enter it.

Outputs (new files only; nothing the verified pipeline already produces is
touched):
  data/processed/benzo_class_molecules.csv
  data/processed/benzo_class_activities.csv
  data/processed/benzo_class_targets.csv
  data/raw/benzo_class/**
  data/provenance/benzo_class_requests.jsonl
  experiment/results/benzodiazepine_class_screen.json

Run:
  python experiment/screen_benzodiazepine_class.py
  python experiment/screen_benzodiazepine_class.py --offline   # cached only
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from http_cache import JsonCache, RetrievalError, write_text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CHEMBL = "https://www.ebi.ac.uk/chembl/api/data"

# Benzodiazepines and the two Z-drugs that share the GABA-A benzodiazepine site.
# Matched on the INCB name so the class is derived from the list, not hand-picked.
CLASS_PATTERN = re.compile(r"(azepam|azolam|azepate|zolpidem|zopiclone)\b", re.I)
PARTNER = {"CHEMBL814": "fluvoxamine"}
PAGE = 1000
FIELDS = ("activity_id molecule_chembl_id parent_molecule_chembl_id target_chembl_id "
          "target_organism target_pref_name assay_chembl_id assay_type document_chembl_id "
          "standard_type standard_relation standard_value standard_units pchembl_value "
          "data_validity_comment potential_duplicate activity_comment")


def read_incb():
    path = ROOT / "data/processed/incb_records.csv"
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def class_entries(rows):
    """One entry per distinct INCB substance whose name marks it as class member."""
    out = {}
    for row in rows:
        name = (row.get("source_name") or "").strip()
        chemical = (row.get("source_chemical_name") or "").strip()
        if not (CLASS_PATTERN.search(name) or CLASS_PATTERN.search(chemical)):
            continue
        key = row.get("cid") or name.upper()
        if key in out:
            continue
        out[key] = {"incb_name": name, "incb_ids_code": row.get("incb_ids_code", ""),
                    "incb_schedule": row.get("incb_schedule", ""), "cid": row.get("cid", ""),
                    "source_pdf_page": row.get("source_pdf_page", "")}
    return out


def resolve(cache, names):
    """Map INCB names to ChEMBL molecules in as few requests as the budget allows."""
    found, pending = {}, sorted({n.upper() for n in names})
    for start in range(0, len(pending), 40):
        batch = pending[start:start + 40]
        payload, _, ref = cache.get("chembl", f"benzo-molecule-{start}", f"{CHEMBL}/molecule",
                                    params={"pref_name__in": ",".join(batch), "limit": 100,
                                            "format": "json",
                                            "only": "molecule_chembl_id,pref_name,max_phase,"
                                                    "molecule_type,first_approval"})
        for mol in payload.get("molecules", []):
            found[(mol.get("pref_name") or "").upper()] = {
                "molecule_chembl_id": mol["molecule_chembl_id"],
                "chembl_pref_name": mol.get("pref_name"),
                "max_phase": mol.get("max_phase"), "molecule_type": mol.get("molecule_type"),
                "first_approval": mol.get("first_approval"), "raw_path": ref}
    return found


def activities(cache, chembl_ids):
    """Every human-target activity row for the resolved class members."""
    rows, offset, expected = [], 0, None
    ids = ",".join(sorted(chembl_ids))
    while True:
        payload, _, ref = cache.get("chembl", f"benzo-activity-{offset}", f"{CHEMBL}/activity",
                                    params={"parent_molecule_chembl_id__in": ids,
                                            "target_organism": "Homo sapiens", "limit": PAGE,
                                            "offset": offset, "format": "json", "only": FIELDS})
        meta = payload.get("page_meta", {})
        expected = meta.get("total_count") if expected is None else expected
        page = payload.get("activities", [])
        for row in page:
            rows.append({**{k: row.get(k) for k in FIELDS.split()}, "raw_path": ref})
        offset += PAGE
        if not page or offset >= (expected or 0):
            break
    return rows, expected


def target_components(cache, target_ids):
    """Gene symbols for the screened targets, so the class can be grouped by target family."""
    out, ids = {}, sorted(target_ids)
    for start in range(0, len(ids), 150):
        batch = ids[start:start + 150]
        payload, _, ref = cache.get("chembl", f"benzo-target-{start}", f"{CHEMBL}/target",
                                    params={"target_chembl_id__in": ",".join(batch),
                                            "limit": len(batch), "format": "json",
                                            "only": "target_chembl_id,pref_name,target_type,"
                                                    "organism,target_components"})
        for target in payload.get("targets", []):
            genes, accs = [], []
            for comp in target.get("target_components", []) or []:
                if comp.get("accession"):
                    accs.append(comp["accession"])
                for syn in comp.get("target_component_synonyms", []) or []:
                    if syn.get("syn_type") == "GENE_SYMBOL" and syn.get("component_synonym"):
                        genes.append(syn["component_synonym"])
            out[target["target_chembl_id"]] = {
                "target_chembl_id": target["target_chembl_id"],
                "pref_name": target.get("pref_name"), "target_type": target.get("target_type"),
                "organism": target.get("organism"), "gene_symbols": "|".join(sorted(set(genes))),
                "accessions": "|".join(sorted(set(accs))), "raw_path": ref}
    return out


def gene_family(gene):
    """Group a gene symbol into the families the combination question turns on."""
    if gene.startswith("GABR"):
        return "GABA-A receptor subunit"
    if gene.startswith("CYP"):
        return "cytochrome P450"
    if gene.startswith("HTR") or gene == "SLC6A4":
        return "serotonin receptor or transporter"
    if gene.startswith("UGT"):
        return "UDP-glucuronosyltransferase"
    return None


def families_of(target_ids, targets):
    counts = Counter()
    for target_id in target_ids:
        for gene in (targets.get(target_id, {}).get("gene_symbols") or "").split("|"):
            family = gene_family(gene) if gene else None
            if family:
                counts[family] += 1
    return dict(counts)


def overlap_analysis(per_drug_targets, targets, partner_id):
    """Does the class share the partner's targets, or only its metabolising enzymes?

    The paired analysis cannot answer this: with three compounds, an overlap can
    come from one screening panel. Across the class the question separates, and
    the answer decides whether a combination risk is receptor-level or metabolic.
    """
    class_targets = {k: v for k, v in per_drug_targets.items() if k != partner_id}
    union = set().union(*class_targets.values()) if class_targets else set()
    partner = per_drug_targets.get(partner_id, set())
    shared = union & partner
    gaba = {t for t in union
            if any(g.startswith("GABR")
                   for g in (targets.get(t, {}).get("gene_symbols") or "").split("|") if g)}
    with_gaba = sum(1 for v in class_targets.values() if v & gaba)
    both = union | partner
    return {
        "class_members_compared": len(class_targets),
        "class_target_union": len(union),
        "partner_targets": len(partner),
        "shared_targets": len(shared),
        "jaccard": round(len(shared) / len(both), 3) if both else None,
        "class_only_families": families_of(union - partner, targets),
        "shared_families": families_of(shared, targets),
        "partner_only_families": families_of(partner - union, targets),
        "gaba_a_targets_in_class": len(gaba),
        "gaba_a_targets_shared_with_partner": len(gaba & partner),
        "class_members_with_gaba_a_target": with_gaba,
        "reading": (
            "Shared targets are counted from retrieved ChEMBL coverage. A shared target means "
            "both were measured against it, not that they bind it comparably. A target family "
            "absent from the partner's retrieved set is not evidence that the partner lacks "
            "that activity."),
    }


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
    parser.add_argument("--offline", action="store_true",
                        help="Use only cached responses; fail if any are missing.")
    parser.add_argument("--request-budget", type=int, default=None,
                        help="Raise the shared request budget for this wider screen.")
    args = parser.parse_args()

    if args.request_budget:
        JsonCache.max_requests = args.request_budget
    cache = JsonCache(ROOT, offline=args.offline,
                      log_name="benzo_class_requests.jsonl", raw_root="data/raw/benzo_class")
    spent_before = len(cache.history)

    entries = class_entries(read_incb())
    print(f"INCB class entries: {len(entries)}")

    resolved = resolve(cache, [e["incb_name"] for e in entries.values()])
    molecules, unresolved = [], []
    for entry in entries.values():
        hit = resolved.get(entry["incb_name"].upper())
        if hit:
            molecules.append({**entry, **hit})
        else:
            unresolved.append(entry["incb_name"])
    print(f"resolved to ChEMBL: {len(molecules)}   unresolved: {len(unresolved)} {unresolved}")

    screened = {m["molecule_chembl_id"] for m in molecules} | set(PARTNER)
    acts, expected = activities(cache, screened)
    print(f"human-target activity rows: {len(acts)} (ChEMBL reported {expected})")

    targets = target_components(cache, {a["target_chembl_id"] for a in acts if a["target_chembl_id"]})
    print(f"distinct targets: {len(targets)}")

    per_drug = defaultdict(lambda: {"records": 0, "targets": set(), "documents": set()})
    for row in acts:
        key = row.get("parent_molecule_chembl_id") or row.get("molecule_chembl_id")
        per_drug[key]["records"] += 1
        per_drug[key]["targets"].add(row.get("target_chembl_id"))
        per_drug[key]["documents"].add(row.get("document_chembl_id"))

    names = {m["molecule_chembl_id"]: m["incb_name"] for m in molecules} | PARTNER
    coverage = []
    for chembl_id, stat in sorted(per_drug.items(), key=lambda kv: -kv[1]["records"]):
        coverage.append({"molecule_chembl_id": chembl_id,
                         "name": names.get(chembl_id, chembl_id),
                         "activity_records": stat["records"],
                         "distinct_targets": len(stat["targets"]),
                         "distinct_documents": len(stat["documents"])})
    with_data = [c for c in coverage if c["molecule_chembl_id"] not in PARTNER]
    none_data = [m["incb_name"] for m in molecules if m["molecule_chembl_id"] not in per_drug]

    save_csv("data/processed/benzo_class_molecules.csv", molecules,
             ["incb_name", "incb_ids_code", "incb_schedule", "cid", "source_pdf_page",
              "molecule_chembl_id", "chembl_pref_name", "molecule_type", "max_phase",
              "first_approval", "raw_path"])
    save_csv("data/processed/benzo_class_activities.csv", acts,
             list(FIELDS.split()) + ["raw_path"])
    save_csv("data/processed/benzo_class_targets.csv", list(targets.values()),
             ["target_chembl_id", "pref_name", "target_type", "organism", "gene_symbols",
              "accessions", "raw_path"])

    families = families_of(targets, targets)
    overlap = overlap_analysis({k: v["targets"] for k, v in per_drug.items()},
                               targets, next(iter(PARTNER)))

    summary = {
        "status": "class_screen_complete",
        "scope": "INCB Green and Yellow List benzodiazepine-class substances, human targets only",
        "incb_class_entries": len(entries),
        "resolved_to_chembl": len(molecules),
        "unresolved_names": unresolved,
        "screened_molecules_including_partner": len(screened),
        "activity_records": len(acts),
        "chembl_reported_total": expected,
        "distinct_targets": len(targets),
        "distinct_documents": len({a["document_chembl_id"] for a in acts if a["document_chembl_id"]}),
        "class_members_with_activity_data": len(with_data),
        "class_members_without_activity_data": none_data,
        "target_family_counts": families,
        "class_versus_partner": overlap,
        "per_molecule_coverage": coverage,
        "requests_used_this_run": len(cache.history) - spent_before,
        "limits": {"page_size": PAGE, "request_budget": JsonCache.max_requests},
        "interpretation_limit": (
            "Record and target counts describe retrieved ChEMBL coverage for each substance. "
            "They are not potency, selectivity or toxicity measures, and a substance with no "
            "retrieved record is not thereby inactive."),
    }
    out = ROOT / "experiment/results/benzodiazepine_class_screen.json"
    write_text(out, json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(f"\nwrote {out.relative_to(ROOT)}")
    print(f"requests used this run: {summary['requests_used_this_run']}")
    print(f"class members with data: {len(with_data)} / {len(molecules)}")
    print(f"target families: {families}")
    print(f"shared with {next(iter(PARTNER.values()))}: {overlap['shared_targets']} targets; "
          f"GABA-A shared {overlap['gaba_a_targets_shared_with_partner']} "
          f"of {overlap['gaba_a_targets_in_class']}")


if __name__ == "__main__":
    try:
        main()
    except RetrievalError as exc:
        raise SystemExit(f"Retrieval failed: {exc}")
