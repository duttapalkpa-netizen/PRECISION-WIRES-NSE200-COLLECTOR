#!/usr/bin/env python3
"""Single-session, audit-only full-universe decision extractor.

Consumes caller-supplied frozen inputs only. It performs no network access,
security-master acquisition, ranking, selector invocation, or outcome join.
"""
from __future__ import annotations
import argparse, csv, hashlib, json
from datetime import datetime, timezone
from pathlib import Path

OPS = {"gt", "gte", "lt", "lte", "eq", "ne", "in"}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def utc(value):
    if not isinstance(value, str) or not value.strip(): return None
    try: d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError: return None
    if d.tzinfo is None or d.utcoffset() != timezone.utc.utcoffset(d): return None
    return d

def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_csv(path, data, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader(); w.writerows(data)

def compare(value, op, threshold):
    if op == "in": return value in threshold
    if op in {"eq", "ne"}:
        return (value == str(threshold)) if op == "eq" else (value != str(threshold))
    x, y = float(value), float(threshold)
    return {"gt": x > y, "gte": x >= y, "lt": x < y, "lte": x <= y}[op]

def extract(universe_path, universe_manifest_path, features_path, features_manifest_path, filter_config_path, outdir):
    up, ump, fp, fmp, cp = map(Path, [universe_path, universe_manifest_path, features_path, features_manifest_path, filter_config_path])
    um, fm, cfg = json.loads(ump.read_text()), json.loads(fmp.read_text()), json.loads(cp.read_text())
    cutoff, asof = str(um.get("cutoff_session", "")), utc(um.get("decision_asof_utc"))
    if not cutoff or not asof: raise ValueError("universe manifest requires cutoff_session and explicit UTC decision_asof_utc")
    if fm.get("cutoff_session") != cutoff: raise ValueError("feature/universe cutoff mismatch")
    if not utc(fm.get("source_timestamp_utc")) or not utc(um.get("source_timestamp_utc")):
        raise ValueError("both source manifests require explicit UTC source_timestamp_utc")
    uh, fh = sha256(up), sha256(fp)
    if um.get("source_sha256") != uh or fm.get("source_sha256") != fh:
        raise ValueError("input SHA-256 does not match its manifest")
    if utc(um["source_timestamp_utc"]) > asof or utc(fm["source_timestamp_utc"]) > asof:
        raise ValueError("look-ahead source timestamp after decision cutoff")
    universe, feature_rows = rows(up), rows(fp)
    symbols = [str(r.get("SYMBOL", "")).strip().upper() for r in universe]
    if not symbols or any(not s for s in symbols): raise ValueError("universe has blank/empty symbols")
    if len(symbols) != len(set(symbols)): raise ValueError("duplicate universe symbols")
    fmap = {}
    for r in feature_rows:
        s = str(r.get("SYMBOL", "")).strip().upper()
        if not s or s in fmap: raise ValueError("blank or duplicate feature symbol")
        fmap[s] = r
    filters = cfg.get("required_filters")
    if not isinstance(filters, list) or not filters: raise ValueError("filter config requires non-empty required_filters")
    ids = [str(x.get("filter_id", "")).strip() for x in filters]
    if any(not x for x in ids) or len(ids) != len(set(ids)): raise ValueError("blank/duplicate filter_id")
    code_sha, config_sha = sha256(Path(__file__)), sha256(cp)
    decisions, evidence = [], []
    for u in universe:
        s, fr, isin = str(u["SYMBOL"]).strip().upper(), fmap.get(str(u["SYMBOL"]).strip().upper()), str(u.get("ISIN", "")).strip()
        # These three states require independently completed upstream source QA; file hashing alone is not authenticity.
        identity = "PASS" if isin and um.get("identity_validation_status") == "PASS" else "UNKNOWN"
        provenance = "PASS" if fr is not None and fm.get("provenance_validation_status") == "PASS" else "UNKNOWN"
        universe_status = "PASS" if um.get("universe_validation_status") == "PASS" else "UNKNOWN"
        gate_states = []
        for spec in filters:
            fid, col, op, threshold = str(spec["filter_id"]), str(spec.get("column", "")), str(spec.get("operator", "")), spec.get("threshold")
            status, observed = "UNKNOWN", ""
            reason = "MISSING_FEATURE_ROW" if fr is None else "MISSING_OR_INVALID_FEATURE"
            if fr is not None and col in fr and str(fr.get(col, "")).strip() and op in OPS and threshold is not None:
                observed = str(fr[col])
                try:
                    passed = compare(observed, op, threshold)
                    status, reason = ("PASS", "THRESHOLD_MET") if passed else ("FAIL", "THRESHOLD_NOT_MET")
                except (ValueError, TypeError):
                    status, reason = "UNKNOWN", "NON_NUMERIC_OR_INVALID_VALUE"
            gate_states.append(status)
            evidence.append({"cutoff_session": cutoff, "symbol": s, "filter_id": fid, "filter_status": status,
                "observed_value": observed, "threshold": threshold, "operator": op, "reason_code": reason,
                "evidence_source_id": str(fm.get("source_id", "")) if status == "PASS" else "",
                "source_timestamp_utc": fm.get("source_timestamp_utc", ""), "source_vintage": fm.get("source_vintage", "UNKNOWN"),
                "source_sha256": fh if status == "PASS" else ""})
        eligibility = "FAIL" if "FAIL" in gate_states else ("UNKNOWN" if "UNKNOWN" in gate_states or identity != "PASS" or provenance != "PASS" or universe_status != "PASS" else "PASS")
        selection = "BLOCKED_UNKNOWN" if eligibility == "UNKNOWN" else "NOT_SELECTED"
        reason = "HARD_GATE_FAIL" if eligibility == "FAIL" else ("REQUIRED_EVIDENCE_UNKNOWN" if eligibility == "UNKNOWN" else "AUDIT_EXTRACTOR_DOES_NOT_RANK")
        decisions.append({"cutoff_session": cutoff, "symbol": s, "isin": isin, "security_master_snapshot_sha256": uh,
            "raw_dataset_sha256": fh, "source_manifest_sha256": str(fm.get("manifest_sha256", "UNKNOWN")),
            "source_vintage": fm.get("source_vintage", "UNKNOWN"), "decision_asof_utc": asof.isoformat().replace("+00:00", "Z"),
            "feature_max_source_timestamp_utc": fm.get("source_timestamp_utc", "UNKNOWN"), "code_sha": code_sha, "config_sha": config_sha,
            "selector_id": "AUDIT_ONLY_NO_SELECTOR", "selector_version": "1", "identity_status": identity,
            "data_provenance_status": provenance, "universe_status": universe_status, "eligibility_status": eligibility,
            "eligibility_reason_code": reason, "selection_status": selection, "rank": "", "score": "", "selection_reason_code": reason})
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "point_in_time_decisions.csv", decisions, list(decisions[0]))
    write_csv(out / "point_in_time_filter_evidence.csv", evidence, list(evidence[0]))
    expected, observed = set(symbols), {r["symbol"] for r in decisions}
    manifest = {"scope": "SINGLE_SESSION_AUDIT_ONLY", "cutoff_session": cutoff, "decision_asof_utc": asof.isoformat().replace("+00:00", "Z"),
        "universe_rows": len(universe), "unique_universe_symbols": len(expected), "decision_rows": len(decisions),
        "filter_evidence_rows": len(evidence), "required_filter_count": len(filters), "universe_coverage_count": len(expected & observed),
        "universe_missing_decision_rows": sorted(expected - observed), "unexpected_decision_rows": sorted(observed - expected),
        "universe_sha256": uh, "features_sha256": fh, "filter_config_sha256": config_sha, "code_sha256": code_sha,
        "status": "PASS" if expected == observed and len(decisions) == len(expected) and len(evidence) == len(expected) * len(filters) else "FAIL",
        "ranking_performed": False, "outcome_join_performed": False, "production_eligible": False}
    (out / "point_in_time_run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("universe", "universe-manifest", "features", "features-manifest", "filter-config", "outdir"):
        p.add_argument("--" + arg, required=True)
    a = p.parse_args()
    result = extract(a.universe, a.universe_manifest, a.features, a.features_manifest, a.filter_config, a.outdir)
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS": raise SystemExit(2)

if __name__ == "__main__": main()
