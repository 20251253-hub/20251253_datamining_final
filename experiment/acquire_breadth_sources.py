"""Collect bioassay, interaction-network and pathway evidence for the screened compounds.

Three sources, each answering something the earlier layers leave open.

PubChem BioAssay holds the screening results themselves rather than ChEMBL's
curated subset, so it says how widely each substance has been tested and with
what outcome. STRING says whether the proteins the class and the partner share
are connected to one another, which is what decides if an overlap is a network
or a list. KEGG gives the drug and pathway entries under a different curation
from Reactome, so a pathway claim does not rest on one resource.

Like the other breadth layers this keeps its own ledger and raw directory and
writes only new tables. The frozen public subset is not touched.

Outputs:
  data/processed/breadth_bioassay_summary.csv
  data/processed/breadth_bioassay_compounds.csv
  data/processed/breadth_string_interactions.csv
  data/processed/breadth_kegg_drugs.csv
  data/processed/breadth_kegg_pathways.csv
  experiment/results/breadth_sources.json

Run:
  python experiment/acquire_breadth_sources.py
  python experiment/acquire_breadth_sources.py --offline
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
PUBCHEM = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid"
STRING = "https://string-db.org/api/json/network"
KEGG = "https://rest.kegg.jp"
HUMAN = 9606
STRING_BATCH = 90
KEEP_ASSAY_COLUMNS = ("AID", "Activity Outcome", "Target GeneID", "Target GI",
                      "Activity Value [uM]", "Activity Name", "Assay Name",
                      "Bioassay Type", "PubMed ID", "RNAi")


def load(relative):
    path = ROOT / relative
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def compounds():
    """The class members that resolved to ChEMBL, plus the partner, keyed by PubChem CID."""
    out = {}
    for row in load("data/processed/benzo_class_molecules.csv"):
        if row.get("cid"):
            out[row["cid"]] = row["incb_name"].lower()
    for row in load("data/processed/public_molecules.csv"):
        cid = row.get("pubchem_cid")
        if cid:
            out.setdefault(cid, (row.get("pref_name") or f"cid {cid}").lower())
    return out


def assay_rows(cache, cid, name):
    """PubChem returns one table of every assay the compound appears in."""
    payload, _, ref = cache.get("pubchem", f"assaysummary-{cid}",
                                f"{PUBCHEM}/{cid}/assaysummary/JSON", empty_on_404=True)
    if payload is None:
        return [], None, 0
    table = (payload or {}).get("Table") or {}
    columns = (table.get("Columns") or {}).get("Column") or []
    index = {column: position for position, column in enumerate(columns)}
    rows = []
    for item in table.get("Row") or []:
        cells = item.get("Cell") or []
        record = {"cid": cid, "compound": name}
        for column in KEEP_ASSAY_COLUMNS:
            position = index.get(column)
            record[column.lower().replace(" ", "_").replace("[", "").replace("]", "")] = (
                cells[position] if position is not None and position < len(cells) else None)
        record["raw_path"] = ref
        rows.append(record)
    return rows, ref, len(rows)


def string_rows(cache, genes):
    """One row per reported interaction between the screened proteins."""
    rows, ordered = [], sorted(genes)
    for start in range(0, len(ordered), STRING_BATCH):
        batch = ordered[start:start + STRING_BATCH]
        payload, _, ref = cache.get("string", f"network-{start}", STRING,
                                    params={"identifiers": "\r".join(batch),
                                            "species": HUMAN, "caller_identity": "incb-course"},
                                    empty_on_404=True)
        for edge in payload or []:
            rows.append({"gene_a": edge.get("preferredName_A"), "gene_b": edge.get("preferredName_B"),
                         "string_id_a": edge.get("stringId_A"), "string_id_b": edge.get("stringId_B"),
                         "combined_score": edge.get("score"),
                         "experimental_score": edge.get("escore"),
                         "database_score": edge.get("dscore"),
                         "textmining_score": edge.get("tscore"),
                         "coexpression_score": edge.get("ascore"), "raw_path": ref})
    unique, seen = [], set()
    for row in rows:
        key = tuple(sorted((row["gene_a"] or "", row["gene_b"] or "")))
        if key in seen:
            continue
        seen.add(key)
        unique.append(row)
    return unique


def kegg_text(cache, label, path):
    payload, _, ref = cache.get("kegg", label, f"{KEGG}/{path}", as_text=True, empty_on_404=True)
    if isinstance(payload, dict) and "text" in payload:
        return payload["text"].splitlines(), ref
    return [], ref


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--request-budget", type=int, default=400)
    args = parser.parse_args()

    JsonCache.max_requests = args.request_budget
    cache = JsonCache(ROOT, offline=args.offline, log_name="breadth_requests.jsonl",
                      raw_root="data/raw/breadth")
    cache.session.headers.update({"Accept": "application/json, text/plain, */*"})
    spent = len(cache.history)

    selected = compounds()
    print(f"compounds to screen: {len(selected)}")

    assays, coverage = [], []
    for cid, name in sorted(selected.items(), key=lambda kv: int(kv[0])):
        rows, _, count = assay_rows(cache, cid, name)
        assays.extend(rows)
        outcomes = Counter(r.get("activity_outcome") for r in rows if r.get("activity_outcome"))
        coverage.append({"cid": cid, "compound": name, "assay_rows": count,
                         "distinct_assays": len({r.get("aid") for r in rows if r.get("aid")}),
                         "active": outcomes.get("Active", 0), "inactive": outcomes.get("Inactive", 0),
                         "inconclusive": outcomes.get("Inconclusive", 0),
                         "unspecified": outcomes.get("Unspecified", 0)})
        print(f"  {name:22s} cid {cid:>9s}  {count:>7,} assay rows")

    genes = {gene for row in load("data/processed/benzo_class_targets.csv")
             for gene in (row.get("gene_symbols") or "").split("|") if gene}
    print(f"\nscreened genes for STRING: {len(genes)}")
    interactions = string_rows(cache, genes)
    print(f"interactions returned: {len(interactions)}")

    drugs, pathways = [], []
    for name in sorted({n for n in selected.values()}):
        lines, ref = kegg_text(cache, f"find-drug-{name}", f"find/drug/{name}")
        for line in lines:
            if "\t" not in line:
                continue
            entry, label = line.split("\t", 1)
            drugs.append({"query_compound": name, "kegg_drug_id": entry.split(":")[-1],
                          "kegg_label": label, "raw_path": ref})
    for gene in sorted(genes):
        if not (gene.startswith("GABR") or gene.startswith("CYP") or gene.startswith("UGT")
                or gene == "SLC6A4"):
            continue
        lines, ref = kegg_text(cache, f"find-genes-{gene}", f"find/genes/{gene}")
        for line in lines[:40]:
            if "\t" not in line or not line.startswith("hsa:"):
                continue
            entry, label = line.split("\t", 1)
            pathways.append({"gene_symbol": gene, "kegg_gene_id": entry,
                             "kegg_label": label.strip(), "raw_path": ref})
    print(f"KEGG drug entries: {len(drugs)}   KEGG human gene entries: {len(pathways)}")

    def save(relative, rows, columns):
        path = ROOT / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
        return len(rows)

    assay_columns = ["cid", "compound"] + [
        c.lower().replace(" ", "_").replace("[", "").replace("]", "") for c in KEEP_ASSAY_COLUMNS
    ] + ["raw_path"]
    written = {
        "breadth_bioassay_summary.csv": save("data/processed/breadth_bioassay_summary.csv",
                                             assays, assay_columns),
        "breadth_bioassay_compounds.csv": save("data/processed/breadth_bioassay_compounds.csv",
            coverage, ["cid", "compound", "assay_rows", "distinct_assays", "active", "inactive",
                       "inconclusive", "unspecified"]),
        "breadth_string_interactions.csv": save("data/processed/breadth_string_interactions.csv",
            interactions, ["gene_a", "gene_b", "string_id_a", "string_id_b", "combined_score",
                           "experimental_score", "database_score", "textmining_score",
                           "coexpression_score", "raw_path"]),
        "breadth_kegg_drugs.csv": save("data/processed/breadth_kegg_drugs.csv", drugs,
            ["query_compound", "kegg_drug_id", "kegg_label", "raw_path"]),
        "breadth_kegg_pathways.csv": save("data/processed/breadth_kegg_pathways.csv", pathways,
            ["gene_symbol", "kegg_gene_id", "kegg_label", "raw_path"]),
    }

    def family(row, key, prefix):
        return (row[key] or "").startswith(prefix)

    gaba = [r for r in interactions if family(r, "gene_a", "GABR") or family(r, "gene_b", "GABR")]
    cross = [r for r in interactions
             if (family(r, "gene_a", "GABR") and family(r, "gene_b", "CYP"))
             or (family(r, "gene_b", "GABR") and family(r, "gene_a", "CYP"))]
    summary = {
        "status": "breadth_sources_complete",
        "sources": {
            "PubChem BioAssay": "Screening results per compound, outcome included.",
            "STRING": "Reported functional associations between the screened human proteins.",
            "KEGG": "Drug and human gene entries under a second curation.",
        },
        "compounds_screened": len(selected),
        "bioassay_rows": len(assays),
        "bioassay_distinct_assays": len({r.get("aid") for r in assays if r.get("aid")}),
        "bioassay_outcomes": dict(Counter(r.get("activity_outcome") for r in assays
                                          if r.get("activity_outcome"))),
        "genes_queried": len(genes),
        "string_interactions": len(interactions),
        "string_interactions_touching_gaba_a": len(gaba),
        "string_interactions_between_gaba_a_and_cyp": len(cross),
        "kegg_drug_entries": len(drugs),
        "kegg_human_gene_entries": len(pathways),
        "rows_written": written,
        "total_rows_written": sum(written.values()),
        "requests_used_this_run": len(cache.history) - spent,
        "interpretation_limit": (
            "Assay rows describe testing coverage and the depositor's recorded outcome, not "
            "potency or safety, and an inactive call belongs to one assay under its own "
            "conditions. STRING scores are evidence of reported association, including "
            "textmining, and are not physical binding or a measured interaction in these "
            "patients. KEGG entries are curation records, not activity in this dataset."),
    }
    out = ROOT / "experiment/results/breadth_sources.json"
    write_text(out, json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(f"\nwrote {out.relative_to(ROOT)}")
    print(f"rows written: {summary['total_rows_written']:,}")
    print(f"requests used this run: {summary['requests_used_this_run']}")


if __name__ == "__main__":
    try:
        main()
    except RetrievalError as exc:
        raise SystemExit(f"Retrieval failed: {exc}")
