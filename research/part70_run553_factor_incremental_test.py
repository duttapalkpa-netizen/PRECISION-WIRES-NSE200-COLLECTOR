#!/usr/bin/env python3
"""Part-70 frozen Run #553 factor-value shadow test; no production changes."""
import argparse, zipfile, hashlib, json
import pandas as pd

def sha(b): return hashlib.sha256(b).hexdigest()
def run(zip_path, out_prefix):
    z=zipfile.ZipFile(zip_path)
    U=pd.read_csv(z.open("outputs/backtest/walk_forward_universe_probabilities.csv"))
    P=pd.read_csv(z.open("outputs/backtest/walk_forward_predictions.csv"))
    D=pd.read_csv(z.open("data/processed/nse_eq_200_sessions.csv"),parse_dates=["DATE"])
    D=D.sort_values(["SYMBOL","DATE"]).copy(); g=D.groupby("SYMBOL",sort=False)
    D["RET5_CALC"]=g["CLOSE_PRICE"].pct_change(5)*100
    D["RET20_CALC"]=g["CLOSE_PRICE"].pct_change(20)*100
    D["VOL20_CALC"]=g["TTL_TRD_QNTY"].transform(lambda x:x.rolling(20,min_periods=5).mean())
    D["RVOL20_CALC"]=D["TTL_TRD_QNTY"]/D["VOL20_CALC"]
    D["DELIV20_CALC"]=g["DELIV_PER"].transform(lambda x:x.rolling(20,min_periods=5).mean())
    D["DELIV_GAP_CALC"]=D["DELIV_PER"]-D["DELIV20_CALC"]
    D["RS5_CALC"]=D["RET5_CALC"]-D.groupby("DATE")["RET5_CALC"].transform("median")
    D["RS20_CALC"]=D["RET20_CALC"]-D.groupby("DATE")["RET20_CALC"].transform("median")
    D["HIGH20_CALC"]=D.groupby("SYMBOL")["HIGH_PRICE"].transform(lambda x:x.rolling(20,min_periods=5).max())
    D["DIST_HIGH20_CALC"]=(D["HIGH20_CALC"]-D["CLOSE_PRICE"])/D["CLOSE_PRICE"]*100
    D["CUT_OFF"]=D["DATE"].dt.strftime("%Y-%m-%d")
    cols=["SYMBOL","CUT_OFF","RVOL20_CALC","DELIV_GAP_CALC","RS5_CALC","RS20_CALC","RET5_CALC","DIST_HIGH20_CALC"]
    M=U.merge(D[cols],on=["SYMBOL","CUT_OFF"],how="left",validate="one_to_one")
    dates=sorted(M.CUT_OFF.unique()); train=set(dates[:70])
    groups={"PRICE":[("RET5_CALC",True),("DIST_HIGH20_CALC",False)],
            "VOLUME":[("RVOL20_CALC",True)],"DELIVERY":[("DELIV_GAP_CALC",True)],
            "RELATIVE_STRENGTH":[("RS5_CALC",True),("RS20_CALC",True)],
            "COMBINED":[("RET5_CALC",True),("DIST_HIGH20_CALC",False),("RVOL20_CALC",True),("DELIV_GAP_CALC",True),("RS5_CALC",True),("RS20_CALC",True)]}
    for grp,items in groups.items():
        ranks=[M.groupby("CUT_OFF")[col].rank(pct=True,ascending=hi) for col,hi in items]
        M[grp+"_SCORE"]=pd.concat(ranks,axis=1).mean(axis=1,skipna=True)
    M["BASELINE_SCORE"]=M["WINNER_PROBABILITY_PCTL"]
    for grp in groups: M["BASE_PLUS_"+grp]=(M.BASELINE_SCORE/100+M[grp+"_SCORE"])/2
    test=M[~M.CUT_OFF.isin(train)].copy()
    strategies=["BASELINE_SCORE","PRICE_SCORE","VOLUME_SCORE","DELIVERY_SCORE","RELATIVE_STRENGTH_SCORE","COMBINED_SCORE",
                "BASE_PLUS_PRICE","BASE_PLUS_VOLUME","BASE_PLUS_DELIVERY","BASE_PLUS_RELATIVE_STRENGTH","BASE_PLUS_COMBINED"]
    rows=[]
    for h in [1,3,5]:
        lab=f"FUT{h}_HIGH_PCT"; valid=test[test[lab].notna()]
        for target in [2,5,10,15,20]:
            positives=int((valid[lab]>=target).sum())
            for score in strategies:
                selected=test.sort_values(["CUT_OFF",score,"SYMBOL"],ascending=[True,False,True]).groupby("CUT_OFF",sort=False).head(30)
                sv=selected[selected[lab].notna()]; tp=int((sv[lab]>=target).sum())
                base=positives/len(valid); precision=tp/len(sv); recall=tp/positives if positives else 0
                rows.append({"horizon":f"H{h}","target":target,"strategy":score,"universe_rows":len(valid),
                    "universe_unknown":len(test)-len(valid),"selected_rows":len(selected),"selected_valid_rows":len(sv),
                    "selected_unknown":len(selected)-len(sv),"tp":tp,"fp":len(sv)-tp,"fn":positives-tp,
                    "precision":precision,"recall":recall,"base_rate":base,"lift":precision/base})
    pd.DataFrame(rows).to_csv(out_prefix+"_metrics.csv",index=False)
    return {"zip_sha256":sha(open(zip_path,"rb").read()),"universe_rows":len(U),"prediction_rows":len(P),
            "cutoffs":len(dates),"train_cutoffs":70,"test_cutoffs":len(dates)-70,
            "test_start":test.CUT_OFF.min(),"test_end":test.CUT_OFF.max(),"metrics_rows":len(rows)}
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("zip"); ap.add_argument("--out-prefix",default="part70")
    a=ap.parse_args(); print(json.dumps(run(a.zip,a.out_prefix),indent=2))
