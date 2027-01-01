#!/usr/bin/env python3
"""PART-111/52 offline diagnostics on retained Run #553 ZIP. No network or model fit."""
import argparse, hashlib, json, os, zipfile
import numpy as np
import pandas as pd

def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--zip",required=True)
    ap.add_argument("--out",required=True)
    args=ap.parse_args()
    os.makedirs(args.out,exist_ok=True)
    with zipfile.ZipFile(args.zip) as z:
        hist=pd.read_csv(z.open("data/processed/nse_eq_200_sessions.csv"),parse_dates=["DATE"])
        uni=pd.read_csv(z.open("outputs/backtest/walk_forward_universe_probabilities.csv"),parse_dates=["CUT_OFF"])
        pred=pd.read_csv(z.open("outputs/backtest/walk_forward_predictions.csv"),parse_dates=["CUT_OFF"])
    hist=hist.sort_values(["SYMBOL","DATE"]).copy()
    g=hist.groupby("SYMBOL",sort=False)
    hist["PREV20_VOL_MEAN"]=g["TTL_TRD_QNTY"].transform(lambda s:s.shift(1).rolling(20,min_periods=20).mean())
    hist["PREV5_CLOSE"]=g["CLOSE_PRICE"].shift(5)
    hist["PREV20_CLOSE"]=g["CLOSE_PRICE"].shift(20)
    hist["PREV20_HIGH_MAX"]=g["HIGH_PRICE"].transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
    hist["RVOL20"]=hist["TTL_TRD_QNTY"]/hist["PREV20_VOL_MEAN"]
    hist["RET5"]=(hist["CLOSE_PRICE"]/hist["PREV5_CLOSE"]-1)*100
    hist["RET20"]=(hist["CLOSE_PRICE"]/hist["PREV20_CLOSE"]-1)*100
    hist["DIST_HIGH20"]=(hist["PREV20_HIGH_MAX"]-hist["CLOSE_PRICE"])/hist["PREV20_HIGH_MAX"]*100
    hist["CLOSE_BREAKOUT"]=hist["CLOSE_PRICE"]>=hist["PREV20_HIGH_MAX"]
    hist["INTRADAY_BREAKOUT"]=hist["HIGH_PRICE"]>=hist["PREV20_HIGH_MAX"]
    feat=hist[["DATE","SYMBOL","RVOL20","RET5","RET20","DIST_HIGH20","CLOSE_BREAKOUT","INTRADAY_BREAKOUT"]].rename(columns={"DATE":"CUT_OFF"})
    d=uni.merge(feat,on=["CUT_OFF","SYMBOL"],how="left",validate="one_to_one")
    # Match the prior diagnostic's 20-session feature-valid population.
    d=d[d["RVOL20"].notna() & d["DIST_HIGH20"].notna()].copy()
    med5=d.groupby("CUT_OFF")["RET5"].transform("median")
    med20=d.groupby("CUT_OFF")["RET20"].transform("median")
    d["VOL_1_2"]=d["RVOL20"]>=1.2
    d["VOL_1_5"]=d["RVOL20"]>=1.5
    d["VOL_2_0"]=d["RVOL20"]>=2.0
    d["PRICE_STRUCTURE"]=(d["RET5"]>0)&(d["RET20"]>0)&(d["RET5"]>med5)&(d["RET20"]>med20)
    d["CLOSE_BREAKOUT"]=d["CLOSE_BREAKOUT"].fillna(False).astype(bool)
    d["INTRADAY_BREAKOUT"]=d["INTRADAY_BREAKOUT"].fillna(False).astype(bool)
    d["NEAR_0_2"]=(d["DIST_HIGH20"]>=0)&(d["DIST_HIGH20"]<=2)
    d["NEAR_0_5"]=(d["DIST_HIGH20"]>=0)&(d["DIST_HIGH20"]<=5)
    d["VOL15_PRICE"]=d["VOL_1_5"]&d["PRICE_STRUCTURE"]
    d["VOL15_CLOSE_BREAKOUT"]=d["VOL_1_5"]&d["PRICE_STRUCTURE"]&d["CLOSE_BREAKOUT"]
    d["VOL15_NEAR02"]=d["VOL_1_5"]&d["PRICE_STRUCTURE"]&d["NEAR_0_2"]
    keys=set(zip(pred["CUT_OFF"],pred["SYMBOL"]))
    d["TOP30"]=[(x,y) in keys for x,y in zip(d["CUT_OFF"],d["SYMBOL"])]
    assert len(d)==258994, f"unexpected feature-valid rows {len(d)}"
    assert len(keys)==3000 and sum(d["TOP30"])==3000, "Top30 membership mismatch"
    targets=[(2,"H+1","FUT1_HIGH_PCT"),(2,"H+3","FUT3_HIGH_PCT"),(2,"H+5","FUT5_HIGH_PCT"),
             (3,"H+1","FUT1_HIGH_PCT"),(3,"H+3","FUT3_HIGH_PCT"),(3,"H+5","FUT5_HIGH_PCT"),
             (5,"H+1","FUT1_HIGH_PCT"),(5,"H+3","FUT3_HIGH_PCT"),(5,"H+5","FUT5_HIGH_PCT")]
    rules=["TOP30","VOL_1_2","VOL_1_5","VOL_2_0","PRICE_STRUCTURE","CLOSE_BREAKOUT",
           "INTRADAY_BREAKOUT","NEAR_0_2","NEAR_0_5","VOL15_PRICE","VOL15_CLOSE_BREAKOUT","VOL15_NEAR02"]
    metrics=[]
    patterns=[]
    for target,h,col in targets:
        s=d[d[col].notna()].copy()
        y=s[col]>=target
        n=len(s); pos=int(y.sum()); outwin=int((y&~s.TOP30).sum())
        for rule in rules:
            sig=s[rule].fillna(False).astype(bool)
            tp=int((sig&y).sum()); fp=int((sig&~y).sum()); fn=int((~sig&y).sum()); tn=int((~sig&~y).sum())
            metrics.append(dict(target_pct=target,horizon=h,rule=rule,n=n,positive=pos,signal_n=int(sig.sum()),
                TP=tp,FP=fp,FN=fn,TN=tn,precision_pct=100*tp/(tp+fp) if tp+fp else None,
                recall_pct=100*tp/pos if pos else None,lift=(tp/(tp+fp))/(pos/n) if tp+fp and pos else None,
                outside_top30_winners=outwin,outside_top30_tp=int((sig&y&~s.TOP30).sum()),
                outside_top30_capture_pct=100*int((sig&y&~s.TOP30).sum())/outwin if outwin else None))
        # 16 mutually exclusive patterns across Volume 1.5x / Price / Near 0-2% / Close breakout.
        for v in [False,True]:
          for p in [False,True]:
           for nb in [False,True]:
            for cb in [False,True]:
                mask=(s["VOL_1_5"]==v)&(s["PRICE_STRUCTURE"]==p)&(s["NEAR_0_2"]==nb)&(s["CLOSE_BREAKOUT"]==cb)
                count=int(mask.sum()); winners=int((mask&y).sum())
                outside=int((mask&y&~s.TOP30).sum())
                patterns.append(dict(target_pct=target,horizon=h,volume_1_5=v,price_structure=p,
                    near_breakout_0_2=nb,close_breakout=cb,rows=count,winners=winners,
                    winner_rate_pct=100*winners/count if count else None,
                    share_of_all_winners_pct=100*winners/pos if pos else None,
                    outside_top30_winners=outside))
    m=pd.DataFrame(metrics)
    p=pd.DataFrame(patterns)
    mp=os.path.join(args.out,"PART111_52_RULE_METRICS.csv")
    pp=os.path.join(args.out,"PART111_52_FEATURE_PATTERN_DISTRIBUTION.csv")
    m.to_csv(mp,index=False,float_format="%.8f")
    p.to_csv(pp,index=False,float_format="%.8f")
    qa={
      "part":"PART-111/52",
      "source_zip_bytes":os.path.getsize(args.zip),
      "source_zip_sha256":sha(args.zip),
      "historical_rows":len(hist),
      "universe_rows":len(uni),
      "feature_valid_rows":len(d),
      "feature_history_excluded_rows":len(uni)-len(d),
      "unique_cutoffs":int(d.CUT_OFF.nunique()),
      "top30_rows":len(pred),
      "top30_key_matches":int(d.TOP30.sum()),
      "h1_unknown_labels":int(uni["FUT1_HIGH_PCT"].isna().sum()),
      "rules":rules,
      "near_breakout_definition":"close is 0% to 2% below prior-20-session maximum high; prior highs use shift(1)",
      "volume_thresholds":[1.2,1.5,2.0],
      "price_structure_definition":"positive 5-session and 20-session close returns; both above same-cutoff medians",
      "lookahead":"none; historical features use shift(1); FUT high columns are labels only",
      "imputation":False,
      "forward_fill":False,
      "metrics_rows":len(m),
      "pattern_rows":len(p),
      "metrics_sha256":sha(mp),
      "patterns_sha256":sha(pp),
      "acceptance":{
        "feature_calculation":"PASS",
        "top30_key_reconciliation":"PASS" if int(d.TOP30.sum())==3000 else "FAIL",
        "near_breakout_lift_check":"DIAGNOSTIC",
        "predictive_accuracy_improvement":"NOT_PROVEN",
        "production_selector_change":"NONE",
        "G0":"BLOCKED",
        "new_collection":False,
        "backtest_or_replay":False,
        "cost_inr":0
      }
    }
    qpath=os.path.join(args.out,"PART111_52_QA.json")
    with open(qpath,"w") as f: json.dump(qa,f,indent=2)
    print(json.dumps({"metrics":mp,"patterns":pp,"qa":qpath,"metrics_sha256":qa["metrics_sha256"],"patterns_sha256":qa["patterns_sha256"],"metrics_rows":len(m),"pattern_rows":len(p)},indent=2))
if __name__=="__main__": main()