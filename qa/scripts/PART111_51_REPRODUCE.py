#!/usr/bin/env python3
"""Reproduce PART-111/51 feature-confluence diagnostics from Run #553 ZIP.
No external data, imputation, forward-fill, model fit, or selector changes.
"""
import sys, zipfile, pandas as pd, numpy as np

zip_path = sys.argv[1]
z = zipfile.ZipFile(zip_path)
assert z.testzip() is None
hist = pd.read_csv(z.open("data/processed/nse_eq_200_sessions.csv"))
uni = pd.read_csv(z.open("outputs/backtest/walk_forward_universe_probabilities.csv"))
hist["DATE"] = pd.to_datetime(hist["DATE"])
hist = hist.sort_values(["SYMBOL","DATE"]).copy()
g = hist.groupby("SYMBOL", sort=False)
hist["VOL_AVG20_PREV"] = g["TTL_TRD_QNTY"].transform(lambda s: s.shift(1).rolling(20,min_periods=20).mean())
hist["RVOL20_RECALC"] = hist["TTL_TRD_QNTY"] / hist["VOL_AVG20_PREV"]
hist["RET5_RECALC"] = g["CLOSE_PRICE"].transform(lambda s: (s/s.shift(5)-1)*100)
hist["RET20_RECALC"] = g["CLOSE_PRICE"].transform(lambda s: (s/s.shift(20)-1)*100)
hist["PRIOR_HIGH20"] = g["HIGH_PRICE"].transform(lambda s: s.shift(1).rolling(20,min_periods=20).max())
hist["DIST_HIGH20_RECALC"] = (hist["PRIOR_HIGH20"]/hist["CLOSE_PRICE"]-1)*100
hist["BREAKOUT20"] = hist["CLOSE_PRICE"] >= hist["PRIOR_HIGH20"]
hist["DATE_KEY"] = hist["DATE"].dt.strftime("%Y-%m-%d")
uni["DATE_KEY"] = pd.to_datetime(uni["CUT_OFF"]).dt.strftime("%Y-%m-%d")
j = uni.merge(hist[["SYMBOL","DATE_KEY","RVOL20_RECALC","RET5_RECALC","RET20_RECALC","DIST_HIGH20_RECALC","BREAKOUT20"]],
              on=["SYMBOL","DATE_KEY"],how="left",validate="one_to_one")
j["RS5_RECALC"] = j["RET5_RECALC"] - j.groupby("DATE_KEY")["RET5_RECALC"].transform("median")
j["RS20_RECALC"] = j["RET20_RECALC"] - j.groupby("DATE_KEY")["RET20_RECALC"].transform("median")
j["VOLUME_EXPANSION"] = j["RVOL20_RECALC"] >= 1.5
j["PRICE_STRUCTURE"] = ((j["RET5_RECALC"]>0)&(j["RET20_RECALC"]>0)&(j["RS5_RECALC"]>0)&(j["RS20_RECALC"]>0))
j["BREAKOUT_CONFIRMED"] = j["BREAKOUT20"].fillna(False)
j["NEAR_HIGH20_2PCT"] = j["DIST_HIGH20_RECALC"].between(0,2,inclusive="both")
j["VOLUME_PRICE_STRUCTURE"] = j["VOLUME_EXPANSION"] & j["PRICE_STRUCTURE"]
j["VOLUME_NEAR_BREAKOUT"] = j["VOLUME_EXPANSION"] & j["PRICE_STRUCTURE"] & j["NEAR_HIGH20_2PCT"]
j["VOLUME_CONFIRMED_BREAKOUT"] = j["VOLUME_EXPANSION"] & j["PRICE_STRUCTURE"] & j["BREAKOUT_CONFIRMED"]
pred = pd.read_csv(z.open("outputs/backtest/walk_forward_predictions.csv"))
top30 = set(zip(pred["CUT_OFF"], pred["SYMBOL"]))
j["TOP30"] = list(zip(j["CUT_OFF"], j["SYMBOL"])); j["TOP30"] = j["TOP30"].isin(top30)
targets=[(2,1,"FUT1_HIGH_PCT"),(3,1,"FUT1_HIGH_PCT"),(5,1,"FUT1_HIGH_PCT"),
         (2,3,"FUT3_HIGH_PCT"),(3,3,"FUT3_HIGH_PCT"),(5,3,"FUT3_HIGH_PCT"),
         (2,5,"FUT5_HIGH_PCT"),(3,5,"FUT5_HIGH_PCT"),(5,5,"FUT5_HIGH_PCT")]
features=["VOLUME_EXPANSION","PRICE_STRUCTURE","BREAKOUT_CONFIRMED","VOLUME_PRICE_STRUCTURE","VOLUME_NEAR_BREAKOUT","VOLUME_CONFIRMED_BREAKOUT"]
rows=[]
for target,horizon,label in targets:
    d=j.dropna(subset=[label,"RVOL20_RECALC","RET5_RECALC","RET20_RECALC","DIST_HIGH20_RECALC"])
    y=d[label]>=target
    base=y.mean()
    for feature in features:
        x=d[feature].astype(bool)
        tp=int((x&y).sum()); fp=int((x&~y).sum()); fn=int((~x&y).sum()); tn=int((~x&~y).sum())
        rows.append({"target_pct":target,"horizon":f"H+{horizon}","feature_rule":feature,
          "n":len(d),"universe_winners":int(y.sum()),"feature_positive_rows":int(x.sum()),
          "TP":tp,"FP":fp,"FN":fn,"TN":tn,"precision_pct":100*tp/max(tp+fp,1),
          "recall_pct":100*tp/max(tp+fn,1),"base_rate_pct":100*base,
          "lift":(tp/max(tp+fp,1))/base if base else None,
          "winner_capture_pct":100*tp/max(y.sum(),1),"FN_share_pct":100*fn/max(y.sum(),1),
          "top30_winner_capture_pct":100*int((x&y&d["TOP30"]).sum())/max(y.sum(),1),
          "missed_winner_feature_rate_pct":100*int((x&y&~d["TOP30"]).sum())/max(int((y&~d["TOP30"]).sum()),1)})
out = pd.DataFrame(rows)
for col in out.select_dtypes(include="number").columns:
    out[col] = out[col].round(6)
out.to_csv("PART111_51_VOLUME_PRICE_BREAKOUT_METRICS.csv",index=False)
print("rows",len(rows),"universe",len(j),"feature_missing",int(j["RVOL20_RECALC"].isna().sum()))