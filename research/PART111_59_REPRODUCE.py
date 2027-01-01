#!/usr/bin/env python3
"""PART-111/59: candidate-level Volume/Price/Breakout pattern attribution.
Uses only retained Run #553 ZIP. No network, imputation, forward-fill, refit,
backtest, production edit, or new data collection.
"""
import argparse, hashlib, json, zipfile
from pathlib import Path
import pandas as pd
import numpy as np

ap=argparse.ArgumentParser(); ap.add_argument('--zip',required=True); ap.add_argument('--out',required=True); ap.add_argument('--reference-metrics',required=True); a=ap.parse_args()
out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
with zipfile.ZipFile(a.zip) as z:
 assert z.testzip() is None
 hist=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'))
 uni=pd.read_csv(z.open('outputs/backtest/walk_forward_universe_probabilities.csv'),dtype={'CUT_OFF':'string','SYMBOL':'string'})
 pred=pd.read_csv(z.open('outputs/backtest/walk_forward_predictions.csv'),dtype={'CUT_OFF':'string','SYMBOL':'string'})
hist['DATE']=pd.to_datetime(hist['DATE']); hist=hist.sort_values(['SYMBOL','DATE']).copy(); g=hist.groupby('SYMBOL',sort=False)
hist['VOL_AVG20_PREV']=g['TTL_TRD_QNTY'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).mean())
hist['RVOL20_RECALC']=hist['TTL_TRD_QNTY']/hist['VOL_AVG20_PREV']
hist['RET5_RECALC']=g['CLOSE_PRICE'].transform(lambda s:(s/s.shift(5)-1)*100)
hist['RET20_RECALC']=g['CLOSE_PRICE'].transform(lambda s:(s/s.shift(20)-1)*100)
hist['PRIOR_HIGH20']=g['HIGH_PRICE'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
hist['DIST_HIGH20_RECALC']=(hist['PRIOR_HIGH20']/hist['CLOSE_PRICE']-1)*100
hist['BREAKOUT20']=hist['CLOSE_PRICE']>=hist['PRIOR_HIGH20']
hist['DATE_KEY']=hist['DATE'].dt.strftime('%Y-%m-%d'); uni['DATE_KEY']=pd.to_datetime(uni['CUT_OFF']).dt.strftime('%Y-%m-%d')
j=uni.merge(hist[['SYMBOL','DATE_KEY','RVOL20_RECALC','RET5_RECALC','RET20_RECALC','DIST_HIGH20_RECALC','BREAKOUT20']],on=['SYMBOL','DATE_KEY'],how='left',validate='one_to_one')
j['RS5_RECALC']=j['RET5_RECALC']-j.groupby('DATE_KEY')['RET5_RECALC'].transform('median')
j['RS20_RECALC']=j['RET20_RECALC']-j.groupby('DATE_KEY')['RET20_RECALC'].transform('median')
j['VOLUME_EXPANSION']=j['RVOL20_RECALC']>=1.5
j['PRICE_STRUCTURE']=(j['RET5_RECALC']>0)&(j['RET20_RECALC']>0)&(j['RS5_RECALC']>0)&(j['RS20_RECALC']>0)
j['BREAKOUT_CONFIRMED']=j['BREAKOUT20'].fillna(False)
keys=set(zip(pred['CUT_OFF'],pred['SYMBOL'])); j['TOP30']=[(x,y) in keys for x,y in zip(j['CUT_OFF'],j['SYMBOL'])]
features=['VOLUME_EXPANSION','PRICE_STRUCTURE','BREAKOUT_CONFIRMED']
j['FEATURE_PATTERN']=j[features].astype(int).astype(str).agg(''.join,axis=1)
j['FEATURE_PATTERN']=j['FEATURE_PATTERN'].map({'000':'NONE','100':'VOLUME_ONLY','010':'PRICE_ONLY','001':'BREAKOUT_ONLY','110':'VOLUME_PRICE','101':'VOLUME_BREAKOUT','011':'PRICE_BREAKOUT','111':'TRIPLE_CONFLUENCE'})
rows=[]; overview=[]; individual=[]
for target,horizon,label in [(t,h,c) for t in [2,3,5] for h,c in [('H+1','FUT1_HIGH_PCT'),('H+3','FUT3_HIGH_PCT'),('H+5','FUT5_HIGH_PCT')]]:
 d=j.dropna(subset=[label,'RVOL20_RECALC','RET5_RECALC','RET20_RECALC','DIST_HIGH20_RECALC']).copy()
 y=d[label]>=target; sel=d['TOP30'].to_numpy(); valid=y.notna().to_numpy()
 cls=np.where(sel & y,'TP',np.where(sel & ~y,'FP',np.where(~sel & y,'FN','TN')))
 d['CLASS']=cls
 for pattern,gp in d.groupby('FEATURE_PATTERN',sort=False):
  counts=gp['CLASS'].value_counts()
  rows.append({'target_pct':target,'horizon':horizon,'feature_pattern':pattern,'rows':len(gp),'TP':int(counts.get('TP',0)),'FP':int(counts.get('FP',0)),'FN':int(counts.get('FN',0)),'TN':int(counts.get('TN',0)),'selected_top30':int(gp['TOP30'].sum()),'winners':int((gp[label]>=target).sum())})
 total_fn=int((~sel & y).sum()); total_fp=int((sel & ~y).sum()); total_tp=int((sel & y).sum()); total_w=int(y.sum())
 for f in features:
  flag=d[f].astype(bool); individual.append({'target_pct':target,'horizon':horizon,'feature':f,'FN_with_feature':int((~sel & y & flag).sum()),'FN_without_feature':int((~sel & y & ~flag).sum()),'FN_feature_coverage_pct':100*float((~sel & y & flag).sum())/max(total_fn,1),'FP_with_feature':int((sel & ~y & flag).sum()),'FP_without_feature':int((sel & ~y & ~flag).sum()),'FP_feature_rate_pct':100*float((sel & ~y & flag).sum())/max(total_fp,1)})
 overview.append({'target_pct':target,'horizon':horizon,'n':len(d),'TP':total_tp,'FP':total_fp,'FN':total_fn,'TN':int((~sel & ~y).sum()),'universe_winners':total_w,'unknown_labels_excluded':int(uni[label].isna().sum()),'FN_triple_confluence':int((~sel & y & d['FEATURE_PATTERN'].eq('TRIPLE_CONFLUENCE')).sum()),'FN_any_of_three':int((~sel & y & (d[features].any(axis=1))).sum()),'FN_none_of_three':int((~sel & y & (~d[features].any(axis=1))).sum()),'FP_triple_confluence':int((sel & ~y & d['FEATURE_PATTERN'].eq('TRIPLE_CONFLUENCE')).sum())})
# stable ordering of pattern rows
order=['NONE','VOLUME_ONLY','PRICE_ONLY','BREAKOUT_ONLY','VOLUME_PRICE','VOLUME_BREAKOUT','PRICE_BREAKOUT','TRIPLE_CONFLUENCE']
pat=pd.DataFrame(rows); pat['__o']=pat.feature_pattern.map({v:i for i,v in enumerate(order)}); pat=pat.sort_values(['target_pct','horizon','__o']).drop(columns='__o')
pat.to_csv(out/'PART111_59_FEATURE_PATTERN_BY_ERROR_CLASS.csv',index=False)
pd.DataFrame(overview).to_csv(out/'PART111_59_MISSED_WINNER_COVERAGE.csv',index=False)
pd.DataFrame(individual).to_csv(out/'PART111_59_INDIVIDUAL_FEATURE_ATTRIBUTION.csv',index=False)
# invariant checks and independent reconciliation to PART-111/51 feature metrics
for r in overview:
 assert r['TP']+r['FP']+r['FN']+r['TN']==r['n']
for (t,h),gp in pat.groupby(['target_pct','horizon']):
 assert gp[['TP','FP','FN','TN']].sum().sum()==int(gp['rows'].sum())
ref=pd.read_csv(a.reference_metrics)
pattern_sets={'VOLUME_EXPANSION':['VOLUME_ONLY','VOLUME_PRICE','VOLUME_BREAKOUT','TRIPLE_CONFLUENCE'],
 'PRICE_STRUCTURE':['PRICE_ONLY','VOLUME_PRICE','PRICE_BREAKOUT','TRIPLE_CONFLUENCE'],
 'BREAKOUT_CONFIRMED':['BREAKOUT_ONLY','VOLUME_BREAKOUT','PRICE_BREAKOUT','TRIPLE_CONFLUENCE'],
 'VOLUME_PRICE_STRUCTURE':['VOLUME_PRICE','TRIPLE_CONFLUENCE'],
 'VOLUME_CONFIRMED_BREAKOUT':['TRIPLE_CONFLUENCE']}
reconciled=0
for r in ref.itertuples():
 if r.feature_rule=='VOLUME_NEAR_BREAKOUT': continue
 cell=pat[(pat.target_pct==r.target_pct)&(pat.horizon==r.horizon)]
 f=cell[cell.feature_pattern.isin(pattern_sets[r.feature_rule])]
 tp=int(f.winners.sum()); fp=int(f.rows.sum()-f.winners.sum()); totalw=int(cell.winners.sum()); totaln=int(cell.rows.sum())
 actual={'TP':tp,'FP':fp,'FN':totalw-tp,'TN':totaln-totalw-fp}
 for metric,value in actual.items(): assert value==int(getattr(r,metric)),(r.target_pct,r.horizon,r.feature_rule,metric,value,getattr(r,metric))
 reconciled+=1
assert reconciled==45 and len(overview)==9 and len(pat)==72 and len(individual)==27
manifest={'part':'PART-111/59','source_zip_bytes':Path(a.zip).stat().st_size,'source_zip_sha256':sha(a.zip),'universe_rows':len(uni),'historical_rows':len(hist),'prediction_rows':len(pred),'cutoffs':int(uni.CUT_OFF.nunique()),'feature_patterns':8,'target_horizon_cells':9,'pattern_rows':len(pat),'individual_feature_rows':len(individual),'overview_rows':len(overview),'checks':{'zip_integrity':'PASS','historical_features_use_prior_20_sessions':'PASS','confusion_matrix_reconciliation':'PASS','pattern_rows_9x8':'PASS','PART111_51_independent_feature_metric_reconciliation':'PASS 45/45 (near-breakout excluded; separate near-high condition)','no_new_collection':'PASS','accuracy_improvement':'NOT_PROVEN'},'artifacts':{}}
for name in ['PART111_59_FEATURE_PATTERN_BY_ERROR_CLASS.csv','PART111_59_MISSED_WINNER_COVERAGE.csv','PART111_59_INDIVIDUAL_FEATURE_ATTRIBUTION.csv']:
 manifest['artifacts'][name]={'bytes':(out/name).stat().st_size,'sha256':sha(out/name)}
(out/'PART111_59_QA.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest,indent=2))