#!/usr/bin/env python3
"""Part-73 audit of only the genuinely new matured cutoff in Run #614.
No engine is rebuilt. Uses immutable Run #553 and Run #614 ZIP artifacts.
"""
import argparse,hashlib,json,zipfile
from decimal import Decimal
from pathlib import Path
import pandas as pd
OLD="b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd"
NEW="c8e632e4c816b9d48696cf8300d0341942e93c94749be8b3be61013a8a287722"
TARGETS=[("H1",2,"FUT1_HIGH_PCT"),("H1",5,"FUT1_HIGH_PCT"),("H3",10,"FUT3_HIGH_PCT"),("H3",20,"FUT3_HIGH_PCT"),("H5",20,"FUT5_HIGH_PCT")]
def sha(b): return hashlib.sha256(b).hexdigest()
def read(z,n): return pd.read_csv(z.open(n),dtype=str,keep_default_na=False)
def run(old_path,new_path,out_path):
 out=Path(out_path);out.mkdir(parents=True,exist_ok=True)
 ob,nb=Path(old_path).read_bytes(),Path(new_path).read_bytes()
 assert sha(ob)==OLD and sha(nb)==NEW
 oz,nz=zipfile.ZipFile(old_path),zipfile.ZipFile(new_path)
 old=read(oz,"outputs/backtest/walk_forward_universe_probabilities.csv")
 new=read(nz,"outputs/backtest/walk_forward_universe_probabilities.csv")
 oc,nc=set(old.CUT_OFF.unique()),set(new.CUT_OFF.unique())
 novel=sorted(nc-oc);assert len(oc)==100 and len(nc)==100 and len(oc&nc)==99 and novel==["2026-12-11"]
 cut=novel[0];u=new[new.CUT_OFF==cut].copy()
 u["SCORE_NUM"]=pd.to_numeric(u.RANKING_SCORE,errors="coerce")
 u["RANK"]=u.SCORE_NUM.rank(method="min",ascending=False)
 assert len(u)==2757 and u.SYMBOL.nunique()==2757
 pred=read(nz,"outputs/backtest/walk_forward_predictions.csv");pred=pred[pred.CUT_OFF==cut]
 selected=set(zip(pred.CUT_OFF,pred.SYMBOL));top30=set(zip(u.loc[u.RANK<=30,"CUT_OFF"],u.loc[u.RANK<=30,"SYMBOL"]))
 assert len(pred)==30 and selected==top30
 panel=read(nz,"data/processed/nse_eq_200_sessions.csv");panel=panel[panel.DATE==cut]
 pmap={r["SYMBOL"]:r for r in panel.to_dict("records")}
 metrics=[]
 for hz,t,col in TARGETS:
  v=u[u[col].str.strip().ne("")].copy();v["WIN"]=v[col].map(lambda x:int(Decimal(x)>=Decimal(t)));w=int(v.WIN.sum())
  for band,lo,hi in [("TOP30",1,30),("RANK31_50",31,50),("RANK51_100",51,100)]:
   c=v[v.RANK.between(lo,hi)];h=c[c.WIN==1]
   metrics.append({"cutoff":cut,"horizon":hz,"target_pct":t,"band":band,"valid_rows":len(c),"winner_rows":len(h),
    "precision_pct":100*len(h)/len(c) if len(c) else None,"full_universe_winners":w,
    "full_universe_recall_pct":100*len(h)/w if w else None,"hit_symbols":";".join(h.SYMBOL.tolist())})
 shadow=[]
 for r in u[u.RANK.between(31,50)].sort_values("RANK").to_dict("records"):
  q=pmap.get(r["SYMBOL"],{})
  shadow.append({"cutoff":cut,"rank":int(r["RANK"]),"symbol":r["SYMBOL"],"ranking_score":r["RANKING_SCORE"],
   "state":r["STATE"],"transition_signature":r["TRANSITION_SIGNATURE"],"h1_high_pct":r["FUT1_HIGH_PCT"],
   "h3_high_pct":r["FUT3_HIGH_PCT"],"h5_high_pct":r["FUT5_HIGH_PCT"],"close_on_cutoff":q.get("CLOSE_PRICE",""),
   "turnover_lacs_on_cutoff":q.get("TURNOVER_LACS",""),"traded_qty_on_cutoff":q.get("TTL_TRD_QNTY",""),
   "delivery_pct_on_cutoff":q.get("DELIV_PER",""),"history_depth":q.get("HISTORY_DEPTH","")})
 pd.DataFrame(metrics).to_csv(out/"part73_new_cutoff_rank_band_metrics.csv",index=False)
 pd.DataFrame(shadow).to_csv(out/"part73_rank31_50_shadow_symbols.csv",index=False)
 turns=sorted(Decimal(x["turnover_lacs_on_cutoff"]) for x in shadow if x["turnover_lacs_on_cutoff"].strip())
 qa={"status":"PASS_SINGLE_NEW_CUTOFF_ONLY__NOT_INDEPENDENT_VALIDATION","old_run_sha256":sha(ob),"new_run_sha256":sha(nb),
  "old_cutoffs":len(oc),"new_cutoffs":len(nc),"overlap_cutoffs":len(oc&nc),"new_cutoffs_only":novel,
  "cutoff_rows":len(u),"unique_symbols":int(u.SYMBOL.nunique()),"missing_score_rows":int(u.RANK.isna().sum()),
  "recorded_top30_rows":len(pred),"top30_rank_parity":selected==top30,"rank31_50_rows":int(u.RANK.between(31,50).sum()),
  "rank51_100_rows":int(u.RANK.between(51,100).sum()),"exact_decimal":True,"metrics_cells":len(metrics),
  "shadow_rows":len(shadow),"turnover_min_lacs":str(min(turns)),"turnover_median_lacs":str((turns[9]+turns[10])/Decimal(2)),
  "turnover_max_lacs":str(max(turns)),"sector_available":False,"confidence_intervals":False,
  "production_change":False,"engine_rebuild_by_audit":False}
 (out/"part73_single_cutoff_qa.json").write_text(json.dumps(qa,indent=2));return qa
if __name__=="__main__":
 ap=argparse.ArgumentParser();ap.add_argument("old_zip");ap.add_argument("new_zip");ap.add_argument("--out",default="part73-output")
 a=ap.parse_args();print(json.dumps(run(a.old_zip,a.new_zip,a.out),indent=2))
