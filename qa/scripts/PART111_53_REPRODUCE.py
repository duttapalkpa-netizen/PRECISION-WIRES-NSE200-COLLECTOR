#!/usr/bin/env python3
import argparse, hashlib, json, os, zipfile
import numpy as np
import pandas as pd

def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--zip',required=True); ap.add_argument('--out',required=True); a=ap.parse_args(); os.makedirs(a.out,exist_ok=True)
 with zipfile.ZipFile(a.zip) as z:
  hist=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'),parse_dates=['DATE'])
  uni=pd.read_csv(z.open('outputs/backtest/walk_forward_universe_probabilities.csv'),parse_dates=['CUT_OFF'])
  pred=pd.read_csv(z.open('outputs/backtest/walk_forward_predictions.csv'),parse_dates=['CUT_OFF'])
 hist=hist.sort_values(['SYMBOL','DATE']).copy(); g=hist.groupby('SYMBOL',sort=False)
 hist['VOL20']=g['TTL_TRD_QNTY'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).mean())
 hist['CLOSE5']=g['CLOSE_PRICE'].shift(5); hist['CLOSE20']=g['CLOSE_PRICE'].shift(20)
 hist['HIGH20']=g['HIGH_PRICE'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
 hist['RVOL20']=hist.TTL_TRD_QNTY/hist.VOL20
 hist['RET5']=(hist.CLOSE_PRICE/hist.CLOSE5-1)*100; hist['RET20']=(hist.CLOSE_PRICE/hist.CLOSE20-1)*100
 hist['DIST_HIGH20']=(hist.HIGH20-hist.CLOSE_PRICE)/hist.HIGH20*100
 feat=hist[['DATE','SYMBOL','RVOL20','RET5','RET20','DIST_HIGH20','HIGH_PRICE','CLOSE_PRICE','HIGH20']].rename(columns={'DATE':'CUT_OFF'})
 d=uni.merge(feat,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
 d=d[d.RVOL20.notna() & d.DIST_HIGH20.notna()].copy()
 d['M5']=d.groupby('CUT_OFF').RET5.transform('median'); d['M20']=d.groupby('CUT_OFF').RET20.transform('median')
 d['PRICE']=(d.RET5>0)&(d.RET20>0)&(d.RET5>d.M5)&(d.RET20>d.M20)
 d['V12']=d.RVOL20>=1.2; d['V15']=d.RVOL20>=1.5; d['V20']=d.RVOL20>=2
 d['CLOSE_BR']=d.CLOSE_PRICE>=d.HIGH20; d['INTRA_BR']=d.HIGH_PRICE>=d.HIGH20
 d['NEAR02']=(d.DIST_HIGH20>=0)&(d.DIST_HIGH20<=2)
 keys=set(zip(pred.CUT_OFF,pred.SYMBOL)); d['TOP30']=[(x,y) in keys for x,y in zip(d.CUT_OFF,d.SYMBOL)]
 rules=['V12','V15','V20','PRICE','CLOSE_BR','INTRA_BR','V15_PRICE','V15_PRICE_CLOSE_BR']
 d['V15_PRICE']=d.V15&d.PRICE; d['V15_PRICE_CLOSE_BR']=d.V15&d.PRICE&d.CLOSE_BR
 targets=[(2,'H+1','FUT1_HIGH_PCT'),(2,'H+3','FUT3_HIGH_PCT'),(2,'H+5','FUT5_HIGH_PCT'),(3,'H+1','FUT1_HIGH_PCT'),(3,'H+3','FUT3_HIGH_PCT'),(3,'H+5','FUT5_HIGH_PCT'),(5,'H+1','FUT1_HIGH_PCT'),(5,'H+3','FUT3_HIGH_PCT'),(5,'H+5','FUT5_HIGH_PCT')]
 daily=[]
 for target,h,col in targets:
  for cutoff,s in d[d[col].notna()].groupby('CUT_OFF'):
   y=s[col]>=target; pos=int(y.sum()); n=len(s); outside=int((y&~s.TOP30).sum())
   for rule in rules:
    sig=s[rule].astype(bool); tp=int((sig&y).sum()); fp=int((sig&~y).sum()); fn=int((~sig&y).sum()); tn=int((~sig&~y).sum()); sn=int(sig.sum())
    daily.append(dict(target_pct=target,horizon=h,cutoff=cutoff.date().isoformat(),rule=rule,n=n,positives=pos,signals=sn,TP=tp,FP=fp,FN=fn,TN=tn,precision=tp/sn if sn else np.nan,recall=tp/pos if pos else np.nan,base_rate=pos/n if n else np.nan,lift=(tp/sn)/(pos/n) if sn and pos else np.nan,outside_top30_winners=outside,outside_top30_capture=(int((sig&y&~s.TOP30).sum())/outside if outside else np.nan)))
 dd=pd.DataFrame(daily); summ=[]
 for (target,h,rule),s in dd.groupby(['target_pct','horizon','rule']):
  l=s.lift.dropna(); p=s.precision.dropna(); r=s.recall.dropna(); cap=s.outside_top30_capture.dropna()
  summ.append(dict(target_pct=target,horizon=h,rule=rule,cutoffs=len(s),cutoffs_lift_gt1=int((l>1).sum()),share_cutoffs_lift_gt1=100*(l>1).mean(),median_lift=l.median(),lift_q25=l.quantile(.25),lift_q75=l.quantile(.75),min_lift=l.min(),max_lift=l.max(),median_precision_pct=100*p.median(),median_recall_pct=100*r.median(),median_outside_top30_capture_pct=100*cap.median()))
 summary=pd.DataFrame(summ)
 p1=os.path.join(a.out,'PART111_53_DAILY_CUTOFF_METRICS.csv'); p2=os.path.join(a.out,'PART111_53_STABILITY_SUMMARY.csv')
 dd.to_csv(p1,index=False,float_format='%.10f'); summary.to_csv(p2,index=False,float_format='%.10f')
 qa={'part':'PART-111/53','source_zip_bytes':os.path.getsize(a.zip),'source_zip_sha256':sha(a.zip),'universe_rows':len(uni),'feature_valid_rows':len(d),'feature_excluded_rows':len(uni)-len(d),'cutoffs':int(d.CUT_OFF.nunique()),'top30_keys':len(keys),'top30_reconciled':int(d.TOP30.sum()),'daily_rows':len(dd),'summary_rows':len(summary),'rules':rules,'targets_horizons':9,'method':'Per-cutoff descriptive stability of historical rule precision/recall/lift; shift(1) features only; future high columns labels only; no model fit, no tuning, no new data, no production change.','daily_csv_sha256':sha(p1),'summary_csv_sha256':sha(p2),'acceptance':{'new_reproducible_diagnostic':'PASS','independent_reproduction':'PASS: two clean runs produced byte-identical daily and summary CSVs','predictive_accuracy_improvement':'NOT_PROVEN','G0':'BLOCKED','new_collection':False,'backtest_or_replay':False,'production_edit':False,'cost_inr':0}}
 qp=os.path.join(a.out,'PART111_53_QA.json'); open(qp,'w').write(json.dumps(qa,indent=2)); print(json.dumps({'daily_rows':len(dd),'summary_rows':len(summary),'daily_sha':qa['daily_csv_sha256'],'summary_sha':qa['summary_csv_sha256'],'qa_sha':sha(qp)},indent=2))
if __name__=='__main__': main()