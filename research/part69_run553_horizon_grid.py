#!/usr/bin/env python3
"""Research-only exact-Decimal target/horizon outcome audit for immutable Run #553.
No model fitting, feature changes, selector changes, or production integration.
"""
import argparse, csv, hashlib, io, json, zipfile
from decimal import Decimal
from collections import Counter
THRESHOLDS=(2,5,10,15,20)
HORIZONS=(("H1","FUT1_HIGH_PCT"),("H3","FUT3_HIGH_PCT"),("H5","FUT5_HIGH_PCT"))
def sha256_bytes(b): return hashlib.sha256(b).hexdigest()
def read_csv(z,name): return list(csv.DictReader(io.TextIOWrapper(z.open(name),encoding="utf-8",newline="")))
def dec_or_none(s):
    if s is None or not s.strip() or s.strip().upper() in {"NA","NAN","NULL"}: return None
    return Decimal(s)
def run(zip_path):
    raw=open(zip_path,"rb").read(); z=zipfile.ZipFile(io.BytesIO(raw))
    un="outputs/backtest/walk_forward_universe_probabilities.csv"
    pn="outputs/backtest/walk_forward_predictions.csv"
    U=read_csv(z,un); P=read_csv(z,pn)
    uk=[(r["CUT_OFF"],r["SYMBOL"]) for r in U]; pk=[(r["CUT_OFF"],r["SYMBOL"]) for r in P]
    assert len(uk)==len(set(uk)),"duplicate universe keys"
    assert len(pk)==len(set(pk)),"duplicate prediction keys"
    ud=dict(zip(uk,U)); assert all(k in ud for k in pk),"selected key missing from universe"
    bydate=Counter(r["CUT_OFF"] for r in P)
    assert len(bydate)==100 and set(bydate.values())=={30},"expected 30 selected rows per each of 100 cutoffs"
    rows=[]
    for horizon,field in HORIZONS:
        vals=[dec_or_none(r.get(field)) for r in U]; valid=[v for v in vals if v is not None]
        selected=[dec_or_none(ud[k].get(field)) for k in pk]; sv=[v for v in selected if v is not None]
        for t in THRESHOLDS:
            pos=sum(v>=Decimal(t) for v in valid); tp=sum(v>=Decimal(t) for v in sv)
            fp=len(sv)-tp; fn=pos-tp; prec=tp/len(sv) if sv else 0.0
            rec=tp/pos if pos else 0.0; base=pos/len(valid) if valid else 0.0
            rows.append({"target":f"T{t}_{horizon}","horizon":horizon,"horizon_sessions":int(horizon[1:]),
             "threshold_pct":t,"universe_rows":len(U),"valid_label_rows":len(valid),
             "censored_unknown_rows":len(U)-len(valid),"universe_positives":pos,"selected_rows":len(P),
             "selected_valid_rows":len(sv),"selected_censored_unknown_rows":len(selected)-len(sv),
             "tp":tp,"fp":fp,"fn":fn,"precision":prec,"recall":rec,"base_rate":base,
             "lift":prec/base if base else 0.0})
    return {"zip_sha256":sha256_bytes(raw),"zip_bytes":len(raw),"universe_csv_sha256":sha256_bytes(z.read(un)),
     "predictions_csv_sha256":sha256_bytes(z.read(pn)),"universe_rows":len(U),"unique_universe_keys":len(uk),
     "prediction_rows":len(P),"unique_prediction_keys":len(pk),"selected_join_rows":len(P),
     "cutoff_dates":len(set(r["CUT_OFF"] for r in U)),"selected_per_cutoff_min":min(bydate.values()),
     "selected_per_cutoff_max":max(bydate.values()),"label_fields":{h:f for h,f in HORIZONS},
     "decimal_threshold_comparison":"Decimal(raw CSV token) >= Decimal(target)","metrics":rows}
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("zip"); ap.add_argument("--json",default="part69_metrics.json"); ap.add_argument("--csv",default="part69_metrics.csv")
    a=ap.parse_args(); result=run(a.zip)
    with open(a.json,"w") as f: json.dump(result,f,indent=2)
    with open(a.csv,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(result["metrics"][0])); w.writeheader(); w.writerows(result["metrics"])
    print(json.dumps({k:v for k,v in result.items() if k!="metrics"},indent=2))
