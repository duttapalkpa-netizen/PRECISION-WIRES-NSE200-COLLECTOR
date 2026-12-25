#!/usr/bin/env python3
"""Exact-decimal missed-winner and Top-N capacity audit for immutable Run #553."""
import argparse,csv,decimal,hashlib,zipfile
import pandas as pd
D=decimal.Decimal
def run(zip_path,out_dir="."):
 z=zipfile.ZipFile(zip_path)
 raw=list(csv.DictReader((b.decode("utf-8") for b in z.open("outputs/backtest/walk_forward_universe_probabilities.csv"))))
 pred=list(csv.DictReader((b.decode("utf-8") for b in z.open("outputs/backtest/walk_forward_predictions.csv"))))
 miss=list(csv.DictReader((b.decode("utf-8") for b in z.open("outputs/backtest/missed_winner_lab.csv"))))
 U=pd.read_csv(z.open("outputs/backtest/walk_forward_universe_probabilities.csv"))
 assert len(raw)==259326 and len(pred)==3000 and len(miss)==9676
 assert len({(r["CUT_OFF"],r["SYMBOL"]) for r in raw})==len(raw)
 assert len({(r["CUT_OFF"],r["SYMBOL"]) for r in pred})==len(pred)
 assert len({(r["CUT_OFF"],r["SYMBOL"]) for r in miss})==len(miss)
 selected={(r["CUT_OFF"],r["SYMBOL"]) for r in pred}
 U["RANK"]=U.groupby("CUT_OFF").RANKING_SCORE.rank(method="min",ascending=False)
 rank={(r.CUT_OFF,r.SYMBOL):(int(r.RANK) if pd.notna(r.RANK) else None) for r in U[["CUT_OFF","SYMBOL","RANK"]].itertuples(index=False)}
 ranked_top30={(k[0],k[1]) for k,v in rank.items() if v is not None and v<=30}
 assert ranked_top30==selected, "recorded Top-30 does not equal full-universe RANKING_SCORE top-30"
 from collections import Counter
 assert set(Counter(r["CUT_OFF"] for r in pred).values())=={30}, "not exactly 30 selected rows per cutoff"
 metrics=[];capacity=[]
 for h in [1,3,5]:
  col=f"FUT{h}_HIGH_PCT"; valid=[r for r in raw if r[col].strip()]
  for t in [2,5,10,15,20]:
   winners=[r for r in valid if D(r[col])>=D(t)]
   hits=[r for r in winners if (r["CUT_OFF"],r["SYMBOL"]) in selected]
   missed=[r for r in winners if (r["CUT_OFF"],r["SYMBOL"]) not in selected]
   rv=[rank[(r["CUT_OFF"],r["SYMBOL"])] for r in missed]
   row={"horizon":f"H{h}","target_pct":t,"valid_universe_rows":len(valid),"winner_rows":len(winners),
        "selected_top30_rows":len(hits),"missed_winner_rows":len(missed),"precision":len(hits)/3000,
        "recall":len(hits)/len(winners),"base_rate":len(winners)/len(valid),
        "lift":(len(hits)/3000)/(len(winners)/len(valid))}
   for lo,hi,name in [(0,30,"rank_1_30"),(30,50,"rank_31_50"),(50,100,"rank_51_100"),
                      (100,300,"rank_101_300"),(300,1000,"rank_301_1000"),(1000,10**9,"rank_over_1000")]:
    row[name]=sum(x is not None and lo<x<=hi for x in rv)
   row["rank_unknown"]=sum(x is None for x in rv);metrics.append(row)
   for n in [30,50,100,200]:
    chosen=[r for r in raw if rank[(r["CUT_OFF"],r["SYMBOL"])] is not None and rank[(r["CUT_OFF"],r["SYMBOL"])]<=n]
    keys={(r["CUT_OFF"],r["SYMBOL"]) for r in chosen}
    tp=sum((r["CUT_OFF"],r["SYMBOL"]) in keys and D(r[col])>=D(t) for r in valid)
    capacity.append({"horizon":f"H{h}","target_pct":t,"top_n_per_cutoff":n,"selected_rows":len(chosen),
      "valid_label_rows":len(valid),"winner_rows":len(winners),"tp":tp,"fp":len(chosen)-tp,"fn":len(winners)-tp,
      "precision":tp/len(chosen),"recall":tp/len(winners),"base_rate":len(winners)/len(valid),
      "lift":(tp/len(chosen))/(len(winners)/len(valid))})
 def write(name,rows):
  with open(f"{out_dir}/{name}","w",newline="") as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 write("part71_metrics.csv",metrics);write("part71_capacity_curve.csv",capacity)
 return {"zip_sha256":hashlib.sha256(open(zip_path,"rb").read()).hexdigest(),
  "universe_rows":len(raw),"prediction_rows":len(pred),"missed_lab_rows":len(miss),
  "unique_cutoffs":len({r["CUT_OFF"] for r in raw}),"metrics_cells":len(metrics),"capacity_cells":len(capacity),
  "miss_reason_counts":{k:sum(r["MISS_REASON"]==k for r in miss) for k in ["RANKED_OUT","LOW_WINNER_PROBABILITY","CONTAMINATED"]}}
if __name__=="__main__":
 ap=argparse.ArgumentParser();ap.add_argument("zip");ap.add_argument("--out-dir",default=".");a=ap.parse_args()
 import json;print(json.dumps(run(a.zip,a.out_dir),indent=2))
