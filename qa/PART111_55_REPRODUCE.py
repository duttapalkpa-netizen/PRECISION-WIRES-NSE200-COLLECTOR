#!/usr/bin/env python3
"""Reproduce PART-111/55 integrity and horizon-label monotonicity diagnostics."""
import argparse, json
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("input_csv")
ap.add_argument("output_csv")
ap.add_argument("qa_json")
args = ap.parse_args()
d = pd.read_csv(args.input_csv)
required = {"target_pct","horizon","cutoff","rule","n","positives","signals","TP","FP","FN","TN"}
missing = sorted(required - set(d.columns))
if missing:
    raise SystemExit(f"missing columns: {missing}")
checks = {
    "positive_identity": d.TP + d.FN == d.positives,
    "negative_identity": d.FP + d.TN == d.n - d.positives,
    "signal_identity": d.TP + d.FP == d.signals,
    "population_identity": d.signals <= d.n,
}
integrity = {k: {"pass": int(v.sum()), "fail": int((~v).sum()), "total": int(len(v))} for k,v in checks.items()}
mono=[]
for t in sorted(d.target_pct.unique()):
    p=d[(d.target_pct==t)&(d.rule=="V12")].pivot(index="cutoff",columns="horizon",values="positives")
    bad=(p["H+1"]>p["H+3"])|(p["H+3"]>p["H+5"])
    mono.append({"target_pct":int(t),"cutoffs_checked":int(len(p)),"nonmonotonic_cutoffs":int(bad.sum()),
                 "H1_positive_total":int(p["H+1"].sum()),"H3_positive_total":int(p["H+3"].sum()),
                 "H5_positive_total":int(p["H+5"].sum())})
rows=[]
for (t,h,r),g in d.groupby(["target_pct","horizon","rule"],sort=True):
    tp,fp,fn,tn=[int(g[c].sum()) for c in ["TP","FP","FN","TN"]]
    pos,n=int(g.positives.sum()),int(g.n.sum())
    pr=tp/(tp+fp) if tp+fp else 0
    re=tp/(tp+fn) if tp+fn else 0
    br=pos/n if n else 0
    rows.append({"target_pct":int(t),"horizon":h,"rule":r,"n_sum":n,"positives":pos,"TP":tp,"FP":fp,"FN":fn,"TN":tn,
                 "precision":pr,"recall":re,"base_rate":br,"lift":pr/br if br else 0,
                 "signals":int(g.signals.sum()),"cutoffs":int(g.cutoff.nunique())})
pd.DataFrame(rows).to_csv(args.output_csv,index=False,float_format="%.10f")
qa={"rows":int(len(d)),"targets":sorted(map(int,d.target_pct.unique())),"horizons":sorted(d.horizon.unique()),
    "rules":sorted(d.rule.unique()),"cutoffs":int(d.cutoff.nunique()),"confusion_integrity":integrity,
    "horizon_label_monotonicity":mono,
    "acceptance":{"reproducible_diagnostic":"PASS","accuracy_improvement":"NOT_PROVEN",
                  "production_acceptance":"NOT_ACCEPTED","G0":"BLOCKED","PIT_ISIN":"NOT_ESTABLISHED"}}
with open(args.qa_json,"w") as f: json.dump(qa,f,indent=2,sort_keys=True)