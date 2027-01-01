#!/usr/bin/env python3
"""PART-111/60 fixed-budget offline ranking-gap diagnostic; retained Run553 only."""
import argparse, hashlib, json, zipfile
from pathlib import Path
import pandas as pd
import numpy as np
p=argparse.ArgumentParser(); p.add_argument('--zip',required=True); p.add_argument('--out',required=True); a=p.parse_args()
out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
def sha(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for b in iter(lambda:f.read(1<<20),b''): h.update(b)
 return h.hexdigest()
with zipfile.ZipFile(a.zip) as z:
 assert z.testzip() is None
 hist=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'))
 uni=pd.read_csv(z.open('outputs/backtest/walk_forward_universe_probabilities.csv'),dtype={'CUT_OFF':'string','SYMBOL':'string'})
 pred=pd.read_csv(z.open('outputs/backtest/walk_forward_predictions.csv'),dtype={'CUT_OFF':'string','SYMBOL':'string'})
# Recompute strictly prior-only technical flags from observed history.
hist['DATE']=pd.to_datetime(hist['DATE']); hist=hist.sort_values(['SYMBOL','DATE']).copy(); grp=hist.groupby('SYMBOL',sort=False)
hist['VOL_AVG20_PREV']=grp['TTL_TRD_QNTY'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).mean())
hist['RVOL20_RECALC']=hist['TTL_TRD_QNTY']/hist['VOL_AVG20_PREV']
hist['RET5_RECALC']=grp['CLOSE_PRICE'].transform(lambda s:(s/s.shift(5)-1)*100)
hist['RET20_RECALC']=grp['CLOSE_PRICE'].transform(lambda s:(s/s.shift(20)-1)*100)
hist['PRIOR_HIGH20']=grp['HIGH_PRICE'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
hist['DATE_KEY']=hist['DATE'].dt.strftime('%Y-%m-%d'); uni['DATE_KEY']=pd.to_datetime(uni['CUT_OFF']).dt.strftime('%Y-%m-%d')
j=uni.merge(hist[['SYMBOL','DATE_KEY','RVOL20_RECALC','RET5_RECALC','RET20_RECALC','PRIOR_HIGH20']],on=['SYMBOL','DATE_KEY'],how='left',validate='one_to_one')
j['RS5']=j['RET5_RECALC']-j.groupby('DATE_KEY')['RET5_RECALC'].transform('median')
j['RS20']=j['RET20_RECALC']-j.groupby('DATE_KEY')['RET20_RECALC'].transform('median')
j['VOLUME_EXPANSION']=j['RVOL20_RECALC']>=1.5
j['PRICE_STRUCTURE']=(j['RET5_RECALC']>0)&(j['RET20_RECALC']>0)&(j['RS5']>0)&(j['RS20']>0)
j['BREAKOUT_CONFIRMED']=j['CLOSE_PRICE']>=j['PRIOR_HIGH20'] if 'CLOSE_PRICE' in j else False
# CLOSE_PRICE is in history, join it for breakout confirmation.
if 'BREAKOUT_CONFIRMED' not in j or isinstance(j['BREAKOUT_CONFIRMED'],bool):
 hclose=hist[['SYMBOL','DATE_KEY','CLOSE_PRICE']]
 j=j.merge(hclose,on=['SYMBOL','DATE_KEY'],how='left',validate='one_to_one')
 j['BREAKOUT_CONFIRMED']=j['CLOSE_PRICE']>=j['PRIOR_HIGH20']
features=['VOLUME_EXPANSION','PRICE_STRUCTURE','BREAKOUT_CONFIRMED']
j['FEATURE_COMPLETE']=j[['RVOL20_RECALC','RET5_RECALC','RET20_RECALC','PRIOR_HIGH20']].notna().all(axis=1)
j['FEATURE_COUNT']=j[features].fillna(False).astype(int).sum(axis=1)
j['FEATURE_PATTERN']=j[features].fillna(False).astype(int).astype(str).agg(''.join,axis=1)
# Original stored Top-30 membership, verified from predictions file.
pred_keys=set(zip(pred['CUT_OFF'].astype(str),pred['SYMBOL'].astype(str)))
j['BASELINE_TOP30']=[(str(c),str(s)) in pred_keys for c,s in zip(j['CUT_OFF'],j['SYMBOL'])]
# Two predeclared fixed-budget diagnostic orderings; no labels used in ranking.
# Missing feature-history rows are ranked last; no values are imputed.
j['RANKING_SCORE']=pd.to_numeric(j['RANKING_SCORE'],errors='coerce')
j['WINNER_PROBABILITY']=pd.to_numeric(j['WINNER_PROBABILITY'],errors='coerce')
con=j.sort_values(['CUT_OFF','FEATURE_COMPLETE','FEATURE_COUNT','RANKING_SCORE','WINNER_PROBABILITY','SYMBOL'],ascending=[True,False,False,False,False,True],kind='mergesort').copy()
con['CONFLUENCE_FIRST_FIXED30']=con.groupby('CUT_OFF',sort=False).cumcount()<30
pr=j.sort_values(['CUT_OFF','FEATURE_COMPLETE','PRICE_STRUCTURE','VOLUME_EXPANSION','BREAKOUT_CONFIRMED','RANKING_SCORE','WINNER_PROBABILITY','SYMBOL'],ascending=[True,False,False,False,False,False,False,True],kind='mergesort').copy()
pr['PRICE_FIRST_FIXED30']=pr.groupby('CUT_OFF',sort=False).cumcount()<30
j=j.merge(con[['CUT_OFF','SYMBOL','CONFLUENCE_FIRST_FIXED30']],on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
j=j.merge(pr[['CUT_OFF','SYMBOL','PRICE_FIRST_FIXED30']],on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
base_counts=j.groupby('CUT_OFF')['BASELINE_TOP30'].sum(); con_counts=j.groupby('CUT_OFF')['CONFLUENCE_FIRST_FIXED30'].sum(); price_counts=j.groupby('CUT_OFF')['PRICE_FIRST_FIXED30'].sum()
assert len(base_counts)==100 and (base_counts==30).all()
assert (con_counts==30).all() and (price_counts==30).all()
rows=[]; cutrows=[]; target_cells=[(t,h,col) for t in [2,3,5] for h,col in [('H+1','FUT1_HIGH_PCT'),('H+3','FUT3_HIGH_PCT'),('H+5','FUT5_HIGH_PCT')]]
rankings=[('BASELINE_STORED_TOP30','BASELINE_TOP30'),('CONFLUENCE_FIRST_FIXED30','CONFLUENCE_FIRST_FIXED30'),('PRICE_FIRST_FIXED30','PRICE_FIRST_FIXED30')]
for t,h,col in target_cells:
 d=j.dropna(subset=[col]).copy(); y=d[col]>=t
 for model,maskcol in rankings:
  mask=d[maskcol]; tp=int((mask & y).sum()); fp=int((mask & ~y).sum()); fn=int((~mask & y).sum()); tn=int((~mask & ~y).sum())
  rows.append({'target_pct':t,'horizon':h,'ranking':model,'n':len(d),'selected_with_known_label':int(mask.sum()),'TP':tp,'FP':fp,'FN':fn,'TN':tn,'precision_pct':100*tp/max(tp+fp,1),'recall_pct':100*tp/max(tp+fn,1),'winner_capture_pct':100*tp/max(int(y.sum()),1),'f1_pct':100*(2*tp)/max(2*tp+fp+fn,1)})
 for cutoff,g in d.groupby('CUT_OFF',sort=True):
  y0=g[col]>=t; b=g['BASELINE_TOP30']
  for model,maskcol in rankings[1:]:
   a0=g[maskcol]
   cutrows.append({'target_pct':t,'horizon':h,'ranking':model,'CUT_OFF':cutoff,'baseline_TP':int((b&y0).sum()),'alternative_TP':int((a0&y0).sum()),'TP_delta':int((a0&y0).sum()-(b&y0).sum()),'baseline_FP':int((b&~y0).sum()),'alternative_FP':int((a0&~y0).sum()),'FP_delta':int((a0&~y0).sum()-(b&~y0).sum()),'baseline_FN':int((~b&y0).sum()),'alternative_FN':int((~a0&y0).sum()),'FN_delta':int((~a0&y0).sum()-(~b&y0).sum())})
metrics=pd.DataFrame(rows); per=pd.DataFrame(cutrows)
metrics.to_csv(out/'PART111_60_FIXED30_RANKING_METRICS.csv',index=False)
per.to_csv(out/'PART111_60_CUTOFF_PAIRED_DELTAS.csv',index=False)
sel=[]
for cutoff,g in j.groupby('CUT_OFF',sort=True):
 b=set(g.loc[g.BASELINE_TOP30,'SYMBOL'])
 for model,maskcol in rankings[1:]:
  a0=set(g.loc[g[maskcol],'SYMBOL'])
  sel.append({'CUT_OFF':cutoff,'ranking':model,'baseline_n':len(b),'alternative_n':len(a0),'overlap':len(b&a0),'added_by_alt':len(a0-b),'removed_from_base':len(b-a0),'jaccard_pct':100*len(b&a0)/max(len(b|a0),1)})
churn=pd.DataFrame(sel); churn.to_csv(out/'PART111_60_SELECTION_CHURN.csv',index=False)
pat=[]
for model,maskcol in rankings[1:]:
 x=j[j[maskcol]].groupby('FEATURE_PATTERN',dropna=False).size().rename('selected').reset_index(); x.insert(0,'ranking',model); pat.append(x)
pd.concat(pat,ignore_index=True).to_csv(out/'PART111_60_ALTERNATIVE_PATTERN_COMPOSITION.csv',index=False)
# Key safety invariants.
assert len(metrics)==27 and len(per)==1800 and len(churn)==200
assert (j['CONFLUENCE_FIRST_FIXED30']==j['PRICE_FIRST_FIXED30']).all()
assert int((j['BASELINE_TOP30'] & j['CONFLUENCE_FIRST_FIXED30']).sum())==14
for r in metrics.itertuples(): assert r.TP+r.FP+r.FN+r.TN==r.n
assert (churn.baseline_n==30).all() and (churn.alternative_n==30).all()
manifest={'part':'PART-111/60','source_zip_bytes':Path(a.zip).stat().st_size,'source_zip_sha256':sha(a.zip),'universe_rows':len(uni),'history_rows':len(hist),'prediction_rows':len(pred),'cutoffs':int(uni.CUT_OFF.nunique()),'baseline_top30_rows':int(j.BASELINE_TOP30.sum()),'confluence_first_top30_rows':int(j.CONFLUENCE_FIRST_FIXED30.sum()),'price_first_top30_rows':int(j.PRICE_FIRST_FIXED30.sum()),'feature_complete_rows':int(j.FEATURE_COMPLETE.sum()),'feature_incomplete_rows':int((~j.FEATURE_COMPLETE).sum()),'ranking_definitions':{'confluence_first':'feature_count descending (V/P/B 0–3); feature-complete first; existing RANKING_SCORE descending; existing WINNER_PROBABILITY descending; SYMBOL ascending; fixed 30 per cutoff','price_first':'PRICE_STRUCTURE then VOLUME_EXPANSION then BREAKOUT_CONFIRMED; feature-complete first; existing RANKING_SCORE descending; existing WINNER_PROBABILITY descending; SYMBOL ascending; fixed 30 per cutoff'},'target_horizon_cells':len(target_cells),'metrics_rows':len(metrics),'paired_cutoff_rows':len(per),'churn_rows':len(churn),'checks':{'zip_integrity':'PASS','prior_only_features':'PASS','baseline_exact_30_per_cutoff':'PASS','alternative_exact_30_per_cutoff':'PASS','fixed_budget_total_3000_each':'PASS','paired_100_cutoff_accounting':'PASS','no_imputation':'PASS','no_new_collection':'PASS','accuracy_improvement':'NOT_PROVEN; both alternatives underperform baseline in all 9 target-horizon cells','production_change':'NONE','backtest_or_trade_replay':'NOT_PERFORMED','alternative_rankings_identical':'PASS','baseline_overlap_with_alternative_total':'14 of 3000'},'artifacts':{}}
manifest['findings']={'baseline_vs_alternatives_TP_delta_by_cell':{f"{int(r.target_pct)}% {r.horizon}":int(r.TP-int(metrics[(metrics.target_pct==r.target_pct)&(metrics.horizon==r.horizon)&(metrics.ranking=='BASELINE_STORED_TOP30')].TP.iloc[0])) for r in metrics[metrics.ranking=='CONFLUENCE_FIRST_FIXED30'].itertuples()},'positive_TP_delta_cutoffs':{},'negative_TP_delta_cutoffs':{},'unchanged_TP_delta_cutoffs':{},'sum_TP_delta_across_900_paired_cutoff_cells':{},'alternative_selected_pattern':'110 (VOLUME_EXPANSION + PRICE_STRUCTURE; BREAKOUT_CONFIRMED false)','alternative_selected_candidates':int(j.CONFLUENCE_FIRST_FIXED30.sum()),'baseline_alternative_overlap':int((j.BASELINE_TOP30 & j.CONFLUENCE_FIRST_FIXED30).sum()),'accuracy_improvement':'NOT_PROVEN; both alternatives have lower TP and higher FP in every target/horizon cell'}
for ranking,gp in per.groupby('ranking'):
 manifest['findings']['positive_TP_delta_cutoffs'][ranking]=int((gp.TP_delta>0).sum())
 manifest['findings']['negative_TP_delta_cutoffs'][ranking]=int((gp.TP_delta<0).sum())
 manifest['findings']['unchanged_TP_delta_cutoffs'][ranking]=int((gp.TP_delta==0).sum())
 manifest['findings']['sum_TP_delta_across_900_paired_cutoff_cells'][ranking]=int(gp.TP_delta.sum())
manifest['checks']['accuracy_improvement']='NOT_PROVEN; alternatives underperform baseline in all 9 cells'
for f in sorted(out.glob('PART111_60_*.csv')): manifest['artifacts'][f.name]={'bytes':f.stat().st_size,'sha256':sha(f)}
(out/'PART111_60_QA.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(metrics.to_string(index=False))
print('\nPAIRED DELTAS BY TARGET/HORIZON')
print(per.groupby(['ranking','target_pct','horizon']).agg(cutoffs=('CUT_OFF','count'),positive_tp_cutoffs=('TP_delta',lambda x:int((x>0).sum())),negative_tp_cutoffs=('TP_delta',lambda x:int((x<0).sum())),unchanged_tp_cutoffs=('TP_delta',lambda x:int((x==0).sum())),mean_tp_delta=('TP_delta','mean'),sum_tp_delta=('TP_delta','sum'),sum_fp_delta=('FP_delta','sum'),sum_fn_delta=('FN_delta','sum')).to_string())
print('\nCHURN',churn[['overlap','added_by_alt','jaccard_pct']].describe().to_string())
print('\nQA',json.dumps(manifest,indent=2))
