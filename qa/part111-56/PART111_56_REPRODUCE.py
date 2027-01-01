#!/usr/bin/env python3
import argparse, hashlib, json, zipfile, os
import pandas as pd
import numpy as np
ap=argparse.ArgumentParser()
ap.add_argument("--zip",required=True); ap.add_argument("--out",required=True)
a=ap.parse_args(); os.makedirs(a.out,exist_ok=True)
def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()
with zipfile.ZipFile(a.zip) as z:
 u=pd.read_csv(z.open("outputs/backtest/walk_forward_universe_probabilities.csv"),dtype={"CUT_OFF":"string","SYMBOL":"string"})
 p=pd.read_csv(z.open("outputs/backtest/walk_forward_predictions.csv"),dtype={"CUT_OFF":"string","SYMBOL":"string"})
keys=pd.MultiIndex.from_frame(p[["CUT_OFF","SYMBOL"]])
assert not u.duplicated(["CUT_OFF","SYMBOL"]).any()
assert not p.duplicated(["CUT_OFF","SYMBOL"]).any()
assert len(u)==259326 and len(p)==3000 and p.groupby("CUT_OFF").size().eq(30).all()
selected=pd.MultiIndex.from_frame(u[["CUT_OFF","SYMBOL"]]).isin(keys)
details=[]; summary=[]
for target in [2,3,5]:
 for horizon,col in [("H+1","FUT1_HIGH_PCT"),("H+3","FUT3_HIGH_PCT"),("H+5","FUT5_HIGH_PCT")]:
  vals=pd.to_numeric(u[col],errors="coerce"); valid=vals.notna().to_numpy()
  positive=vals.ge(target).fillna(False).to_numpy()
  tp=positive&selected; fp=(~positive)&selected&valid; fn=positive&(~selected)&valid; tn=(~positive)&(~selected)&valid; unknown=~valid
  summary.append({"target_pct":target,"horizon":horizon,"valid_universe_n":int(valid.sum()),"unknown_labels":int(unknown.sum()),
    "TP":int(tp.sum()),"FP":int(fp.sum()),"FN":int(fn.sum()),"TN":int(tn.sum()),
    "precision":float(tp.sum()/(tp.sum()+fp.sum())) if tp.sum()+fp.sum() else 0,
    "recall":float(tp.sum()/(tp.sum()+fn.sum())) if tp.sum()+fn.sum() else 0})
  mask=tp|fp|fn|unknown
  s=u.loc[mask,["CUT_OFF","SYMBOL","RANKING_SCORE","WINNER_PROBABILITY","STATE",col]].copy()
  s["target_pct"]=target; s["horizon"]=horizon
  s["classification"]=np.select([tp[mask],fp[mask],fn[mask],unknown[mask]],["TP","FP","FN","UNKNOWN"],default="TN")
  s.rename(columns={col:"label_value"},inplace=True)
  details.append(s[["target_pct","horizon","CUT_OFF","SYMBOL","classification","label_value","RANKING_SCORE","WINNER_PROBABILITY","STATE"]])
pd.DataFrame(summary).to_csv(os.path.join(a.out,"PART111_56_FULL_UNIVERSE_ERROR_SUMMARY.csv"),index=False,float_format="%.10f")
pd.concat(details,ignore_index=True).to_csv(os.path.join(a.out,"PART111_56_CANDIDATE_ERROR_REGISTER.csv"),index=False,float_format="%.10f")
print(json.dumps({"zip_sha256":sha(a.zip),"universe_rows":len(u),"prediction_rows":len(p),"cutoffs":int(u.CUT_OFF.nunique()),
 "summary_sha256":sha(os.path.join(a.out,"PART111_56_FULL_UNIVERSE_ERROR_SUMMARY.csv")),
 "candidate_register_sha256":sha(os.path.join(a.out,"PART111_56_CANDIDATE_ERROR_REGISTER.csv"))},indent=2))