#!/usr/bin/env python3
"""PART-111/73 offline VPB chronological stability diagnostic.

Input: retained Run #553 ZIP (no network or new NSE collection).
Uses cutoff-time-only features and strict next-global-session high-touch labels.
"""
import argparse, zipfile, pandas as pd, numpy as np

def run(zip_path, output_csv):
    z=zipfile.ZipFile(zip_path)
    p=pd.read_csv(z.open("data/processed/nse_eq_200_sessions.csv"),
                  dtype={"SYMBOL":"string","DATE":"string"})
    u=pd.read_csv(z.open("outputs/backtest/walk_forward_universe_probabilities.csv"),
                  dtype={"SYMBOL":"string","CUT_OFF":"string"})
    p["DATE"]=pd.to_datetime(p["DATE"])
    p=p.sort_values(["SYMBOL","DATE"]).reset_index(drop=True)
    for c in ["HIGH_PRICE","CLOSE_PRICE","TTL_TRD_QNTY"]:
        p[c]=pd.to_numeric(p[c],errors="coerce")
    g=p.groupby("SYMBOL",sort=False,group_keys=False)
    p["RVOL20_PREV"]=p["TTL_TRD_QNTY"]/g["TTL_TRD_QNTY"].transform(
        lambda s:s.shift(1).rolling(20,min_periods=20).mean())
    p["EMA20"]=g["CLOSE_PRICE"].transform(
        lambda s:s.ewm(span=20,adjust=False,min_periods=50).mean())
    p["EMA50"]=g["CLOSE_PRICE"].transform(
        lambda s:s.ewm(span=50,adjust=False,min_periods=50).mean())
    p["PRIOR20_HIGH"]=g["HIGH_PRICE"].transform(
        lambda s:s.shift(1).rolling(20,min_periods=20).max())
    p["PRICE_STRUCTURE"]=(p["CLOSE_PRICE"]>p["EMA20"])&(p["EMA20"]>p["EMA50"])
    p["BREAKOUT_20D"]=p["CLOSE_PRICE"]>p["PRIOR20_HIGH"]
    p["VOLUME_EXPANSION_RVOL15"]=p["RVOL20_PREV"]>=1.5
    p["VOLUME_PLUS_STRUCTURE"]=p["VOLUME_EXPANSION_RVOL15"]&p["PRICE_STRUCTURE"]
    dist=(p["PRIOR20_HIGH"]-p["CLOSE_PRICE"])/p["PRIOR20_HIGH"]
    p["PREBREAKOUT"]=(p["RVOL20_PREV"]>=1.2)&p["PRICE_STRUCTURE"]&(dist>=0)&(dist<=.03)
    p["TRIPLE_CONFIRMATION"]=p["VOLUME_EXPANSION_RVOL15"]&p["PRICE_STRUCTURE"]&p["BREAKOUT_20D"]
    p["EARLY_ACCUMULATION_PROXY"]=p["VOLUME_EXPANSION_RVOL15"]&p["PRICE_STRUCTURE"]&(~p["BREAKOUT_20D"])
    p["CLOSE_PAISE"]=(p["CLOSE_PRICE"]*100).round().astype("Int64")
    p["HIGH_PAISE"]=(p["HIGH_PRICE"]*100).round().astype("Int64")
    cal=sorted(p["DATE"].dropna().unique()); syms=sorted(p["SYMBOL"].dropna().unique())
    idx=pd.MultiIndex.from_product([syms,cal],names=["SYMBOL","DATE"])
    grid=p.set_index(["SYMBOL","DATE"])["HIGH_PAISE"].reindex(idx).unstack("DATE")
    lab=[]
    for h in [1,3,5]:
        a=np.stack([grid.shift(-k,axis=1).to_numpy(dtype="float64")
                    for k in range(1,h+1)],axis=2)
        complete=np.isfinite(a).all(axis=2)
        mx=np.max(np.where(np.isfinite(a),a,-np.inf),axis=2); mx[~complete]=np.nan
        lab.append(pd.DataFrame({"SYMBOL":idx.get_level_values("SYMBOL"),
            "DATE":idx.get_level_values("DATE"),f"MAX_HIGH_H{h}_PAISE":mx.reshape(-1),
            f"MATURE_H{h}":complete.reshape(-1)}))
    labels=lab[0]
    for x in lab[1:]: labels=labels.merge(x,on=["SYMBOL","DATE"],validate="one_to_one")
    dates=sorted(pd.to_datetime(u.CUT_OFF.unique()))
    rank={d:i for i,d in enumerate(dates)}
    u=u[["CUT_OFF","SYMBOL"]].copy(); u["DATE"]=pd.to_datetime(u.CUT_OFF)
    cols=["RVOL20_PREV","EMA20","EMA50","PRIOR20_HIGH","CLOSE_PAISE",
          "PRICE_STRUCTURE","BREAKOUT_20D","VOLUME_EXPANSION_RVOL15",
          "VOLUME_PLUS_STRUCTURE","PREBREAKOUT","TRIPLE_CONFIRMATION","EARLY_ACCUMULATION_PROXY"]
    j=u.merge(p[["SYMBOL","DATE"]+cols],on=["SYMBOL","DATE"],validate="one_to_one")
    j=j.merge(labels,on=["SYMBOL","DATE"],validate="one_to_one")
    j["period"]=np.where(j.DATE.map(rank)<70,"FIRST_70_CUTOFFS","LAST_30_CUTOFFS")
    valid=j[["RVOL20_PREV","EMA20","EMA50","PRIOR20_HIGH"]].notna().all(axis=1)
    signals=["VOLUME_EXPANSION_RVOL15","PRICE_STRUCTURE","BREAKOUT_20D",
             "VOLUME_PLUS_STRUCTURE","PREBREAKOUT","TRIPLE_CONFIRMATION","EARLY_ACCUMULATION_PROXY"]
    rows=[]
    for period in ["FIRST_70_CUTOFFS","LAST_30_CUTOFFS"]:
      for target,h in [(2,1),(2,3),(2,5),(5,1),(5,3),(5,5)]:
        d=j[(j.period==period)&valid&j[f"MATURE_H{h}"].fillna(False)].copy()
        hit=d[f"MAX_HIGH_H{h}_PAISE"].astype("int64")*100>=d.CLOSE_PAISE.astype("int64")*(100+target)
        for s in signals:
          sig=d[s].fillna(False).astype(bool); tp=int((sig&hit).sum()); fp=int((sig&~hit).sum())
          fn=int((~sig&hit).sum()); tn=int((~sig&~hit).sum())
          prec=tp/(tp+fp) if tp+fp else None; base=(tp+fn)/len(d)
          rows.append({"period":period,"cutoffs":70 if period=="FIRST_70_CUTOFFS" else 30,"target_pct":target,"horizon":f"H+{h}",
             "signal":s,"n":len(d),"signals":int(sig.sum()),"TP":tp,"FP":fp,"FN":fn,"TN":tn,
             "precision":prec,"recall":tp/(tp+fn) if tp+fn else None,
             "false_discovery_rate":fp/(tp+fp) if tp+fp else None,
             "base_rate":base,"lift":prec/base if prec is not None and base else None})
    pd.DataFrame(rows).to_csv(output_csv,index=False,float_format="%.10f")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--zip",default="Run553_retained.zip")
    ap.add_argument("--output",default="PART111_73_VPB_TEMPORAL_STABILITY.csv")
    a=ap.parse_args(); run(a.zip,a.output)
