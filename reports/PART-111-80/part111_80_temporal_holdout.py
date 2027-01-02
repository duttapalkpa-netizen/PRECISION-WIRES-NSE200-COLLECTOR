import zipfile, hashlib, json
from pathlib import Path
import pandas as pd, numpy as np
ROOT=Path('/mnt/data'); ZIP=ROOT/'run553_retained.zip'; LAB=ROOT/'files/PART111_66_CORRECTED_FORWARD_LABEL_V2.csv'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(ZIP)=='b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd'
with zipfile.ZipFile(ZIP) as z:
 assert z.testzip() is None
 panel=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'),dtype={'SYMBOL':str,'DATE':str})
 universe=pd.read_csv(z.open('outputs/backtest/walk_forward_universe_probabilities.csv'),dtype={'CUT_OFF':str,'SYMBOL':str})
 pred=pd.read_csv(z.open('outputs/backtest/walk_forward_predictions.csv'),dtype={'CUT_OFF':str,'SYMBOL':str})
lab=pd.read_csv(LAB,dtype={'CUT_OFF':str,'SYMBOL':str})
assert len(panel)==510916 and len(universe)==259326 and len(lab)==259326 and len(pred)==3000
assert not universe.duplicated(['CUT_OFF','SYMBOL']).any() and not lab.duplicated(['CUT_OFF','SYMBOL']).any()
assert set(map(tuple,universe[['CUT_OFF','SYMBOL']].values))==set(map(tuple,lab[['CUT_OFF','SYMBOL']].values))
panel['DATE']=pd.to_datetime(panel.DATE); panel=panel.sort_values(['SYMBOL','DATE']).copy(); g=panel.groupby('SYMBOL',sort=False)
panel['VOL20_PRIOR']=g.TTL_TRD_QNTY.transform(lambda s:s.shift(1).rolling(20,min_periods=20).median())
panel['HIGH20_PRIOR']=g.HIGH_PRICE.transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
panel['RET5']=g.CLOSE_PRICE.pct_change(5)*100; panel['RET20']=g.CLOSE_PRICE.pct_change(20)*100
panel['RVOL20']=panel.TTL_TRD_QNTY/panel.VOL20_PRIOR; panel['BREAKOUT_RATIO']=panel.CLOSE_PRICE/panel.HIGH20_PRIOR
panel['EMA20']=g.CLOSE_PRICE.transform(lambda s:s.ewm(span=20,adjust=False,min_periods=20).mean())
panel['EMA50']=g.CLOSE_PRICE.transform(lambda s:s.ewm(span=50,adjust=False,min_periods=50).mean())
panel['CUT_OFF']=panel.DATE.dt.strftime('%Y-%m-%d'); panel['ADVANCE']=panel.CLOSE_PRICE>panel.PREV_CLOSE
breadth=panel.groupby('CUT_OFF',as_index=False).agg(valid=('SYMBOL','count'),adv=('ADVANCE','sum')); breadth['advance_share']=breadth.adv/breadth.valid
breadth=breadth[breadth.CUT_OFF.isin(set(universe.CUT_OFF))].copy()
breadth['REGIME']=np.select([breadth.advance_share.ge(.55),breadth.advance_share.le(.45)],['BROAD_RISK_ON','BROAD_RISK_OFF'],'MIXED_BREADTH')
feat=panel[['CUT_OFF','SYMBOL','RVOL20','RET5','RET20','BREAKOUT_RATIO','CLOSE_PRICE','EMA20','EMA50']]
x=universe.merge(feat,on=['CUT_OFF','SYMBOL'],validate='one_to_one').merge(breadth[['CUT_OFF','REGIME']],on='CUT_OFF',validate='many_to_one')
dates=sorted(x.CUT_OFF.unique()); assert len(dates)==100
period={d:('TRAIN_FIRST70' if i<70 else 'HOLDOUT_LAST30') for i,d in enumerate(dates)}; x['PERIOD']=x.CUT_OFF.map(period)
# Baseline is the stored Run #553 fixed Top-30 membership.
base=pred[['CUT_OFF','SYMBOL']].drop_duplicates().assign(BASE=1); x=x.merge(base,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one'); x.BASE=x.BASE.fillna(0).astype(int)
# Explicit as-of-cutoff feature families; no future labels in selection.
x['PRICE_STRUCTURE']=x.CLOSE_PRICE.gt(x.EMA20)&x.EMA20.gt(x.EMA50)
x['BREAKOUT_20D']=x.BREAKOUT_RATIO.gt(1.0); x['RVOL_SIGNAL']=x.RVOL20.ge(1.5)
x['VOLUME_PLUS_STRUCTURE']=x.RVOL_SIGNAL&x.PRICE_STRUCTURE
x['PREBREAKOUT']=x.RVOL20.ge(1.2)&x.PRICE_STRUCTURE&x.BREAKOUT_RATIO.between(.97,1.0,inclusive='both')
x['TRIPLE_CONFIRMATION']=x.RVOL_SIGNAL&x.PRICE_STRUCTURE&x.BREAKOUT_20D
x['EARLY_ACCUMULATION_PROXY']=x.RVOL_SIGNAL&x.PRICE_STRUCTURE&(~x.BREAKOUT_20D)
families=['RVOL_SIGNAL','PRICE_STRUCTURE','BREAKOUT_20D','VOLUME_PLUS_STRUCTURE','PREBREAKOUT','TRIPLE_CONFIRMATION','EARLY_ACCUMULATION_PROXY']
# Fixed-30 selections for each family; precompute membership flags once to avoid repeated large joins.
for fam in families:
 q=x.sort_values(['CUT_OFF',fam,'RANKING_SCORE','WINNER_PROBABILITY','SYMBOL'],ascending=[True,False,False,False,True],kind='mergesort').groupby('CUT_OFF',sort=False).head(30)[['CUT_OFF','SYMBOL']].copy()
 q[f'{fam}_SELECTED']=1
 x=x.merge(q,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
 x[f'{fam}_SELECTED']=x[f'{fam}_SELECTED'].fillna(0).astype('int8')
 assert x.groupby('CUT_OFF')[f'{fam}_SELECTED'].sum().eq(30).all()
# labels evaluation only
cols=['CUT_OFF','SYMBOL']+[f'H{h}_{t}PCT' for h in [1,3,5] for t in [2,5,10,20,50]]+[f'H{h}_MATURE' for h in [1,3,5]]
x=x.merge(lab[cols],on=['CUT_OFF','SYMBOL'],validate='one_to_one')
# Build train performance; choose one family per regime,target,horizon on first 70 only.
train=[]; test=[]
for reg in sorted(x.REGIME.unique()):
 for t in [2,5,10,20,50]:
  for h in [1,3,5]:
   c=f'H{h}_{t}PCT'; m=f'H{h}_MATURE'
   tr=x[(x.REGIME==reg)&(x.PERIOD=='TRAIN_FIRST70')]; te=x[(x.REGIME==reg)&(x.PERIOD=='HOLDOUT_LAST30')]
   def calc(df,mask):
    mature=df[m].eq(1); sel=mask.astype(bool)&mature; y=df[c].eq(1)&mature
    tp=int((sel&y).sum()); fp=int((sel&~y).sum()); fn=int((~sel&y).sum()); n=int(sel.sum())
    return {'selected_mature':n,'TP':tp,'FP':fp,'FN':fn,'precision_pct':100*tp/n if n else np.nan,'recall_pct':100*tp/(tp+fn) if tp+fn else np.nan}
   btr=calc(tr,tr.BASE.eq(1)); bte=calc(te,te.BASE.eq(1))
   candidates=[]
   for fam in families:
    met=calc(tr,tr[f'{fam}_SELECTED'].eq(1))
    candidates.append((fam,met))
   # Choose using training precision; tie-break by TP, then fewer FP, then deterministic family name.
   candidates.sort(key=lambda z:(-(z[1]['precision_pct'] if pd.notna(z[1]['precision_pct']) else -1),-z[1]['TP'],z[1]['FP'],z[0]))
   chosen,trainmet=candidates[0]
   hold_sel=te[f'{chosen}_SELECTED'].eq(1)
   holdmet=calc(te,hold_sel)
   test.append(dict(regime=reg,target_pct=t,horizon=f'H+{h}',selected_family=chosen,train_precision_pct=trainmet['precision_pct'],train_TP=trainmet['TP'],train_FP=trainmet['FP'],baseline_train_precision_pct=btr['precision_pct'],holdout_precision_pct=holdmet['precision_pct'],holdout_TP=holdmet['TP'],holdout_FP=holdmet['FP'],holdout_recall_pct=holdmet['recall_pct'],baseline_holdout_precision_pct=bte['precision_pct'],baseline_holdout_TP=bte['TP'],baseline_holdout_FP=bte['FP'],baseline_holdout_recall_pct=bte['recall_pct'],delta_precision_pp=holdmet['precision_pct']-bte['precision_pct'],delta_TP=holdmet['TP']-bte['TP'],delta_FP=holdmet['FP']-bte['FP'],recovered_baseline_misses=int((hold_sel&~te.BASE.eq(1)&te[c].eq(1)&te[m].eq(1)).sum()),baseline_missed_winners=int((~te.BASE.eq(1)&te[c].eq(1)&te[m].eq(1)).sum())))
   train.append(dict(regime=reg,target_pct=t,horizon=f'H+{h}',selected_family=chosen,train_precision_pct=trainmet['precision_pct'],train_TP=trainmet['TP'],train_FP=trainmet['FP'],baseline_train_precision_pct=btr['precision_pct'],train_delta_precision_pp=trainmet['precision_pct']-btr['precision_pct']))
train=pd.DataFrame(train); test=pd.DataFrame(test)
# One-family-per-regime robustness check: choose family on first70 using mean precision across +2/+5 at H+1/H+3/H+5, then test all targets/horizons on last30.
robust_train=[]; robust_test=[]
for reg in sorted(x.REGIME.unique()):
 tr=x[(x.REGIME==reg)&(x.PERIOD=='TRAIN_FIRST70')]; te=x[(x.REGIME==reg)&(x.PERIOD=='HOLDOUT_LAST30')]
 family_scores=[]
 for fam in families:
  deltas=[]; precs=[]
  for t0 in [2,5]:
   for h0 in [1,3,5]:
    c0=f'H{h0}_{t0}PCT'; m0=f'H{h0}_MATURE'
    def pcalc(df,mask):
     mature=df[m0].eq(1); sel=mask&mature; y=df[c0].eq(1)&mature
     n=int(sel.sum()); tp=int((sel&y).sum()); return (100*tp/n if n else np.nan)
    fam_p=pcalc(tr,tr[f'{fam}_SELECTED'].eq(1)); base_p=pcalc(tr,tr.BASE.eq(1))
    precs.append(fam_p); deltas.append(fam_p-base_p if pd.notna(fam_p) and pd.notna(base_p) else np.nan)
  family_scores.append((fam,float(np.nanmean(deltas)),float(np.nanmean(precs))))
 family_scores.sort(key=lambda z:(-z[1],-z[2],z[0])); chosen,mean_delta,mean_precision=family_scores[0]
 robust_train.append(dict(regime=reg,selected_family=chosen,train_mean_delta_precision_pp=mean_delta,train_mean_precision_pct=mean_precision))
 for t0 in [2,5,10,20,50]:
  for h0 in [1,3,5]:
   c0=f'H{h0}_{t0}PCT'; m0=f'H{h0}_MATURE'
   def metrics0(df,mask):
    mature=df[m0].eq(1); sel=mask&mature; y=df[c0].eq(1)&mature
    tp=int((sel&y).sum()); fp=int((sel&~y).sum()); fn=int((~sel&y).sum()); n=tp+fp
    return tp,fp,fn,(100*tp/n if n else np.nan), (100*tp/(tp+fn) if tp+fn else np.nan)
   at=metrics0(te,te[f'{chosen}_SELECTED'].eq(1)); bt=metrics0(te,te.BASE.eq(1))
   recovered=int((te[f'{chosen}_SELECTED'].eq(1)&~te.BASE.eq(1)&te[c0].eq(1)&te[m0].eq(1)).sum())
   missed=int((~te.BASE.eq(1)&te[c0].eq(1)&te[m0].eq(1)).sum())
   robust_test.append(dict(regime=reg,selected_family=chosen,target_pct=t0,horizon=f'H+{h0}',adaptive_TP=at[0],adaptive_FP=at[1],adaptive_precision_pct=at[3],adaptive_recall_pct=at[4],baseline_TP=bt[0],baseline_FP=bt[1],baseline_precision_pct=bt[3],baseline_recall_pct=bt[4],delta_precision_pp=at[3]-bt[3] if pd.notna(at[3]) and pd.notna(bt[3]) else np.nan,delta_TP=at[0]-bt[0],delta_FP=at[1]-bt[1],recovered_baseline_misses=recovered,baseline_missed_winners=missed))
robust_train=pd.DataFrame(robust_train); robust_test=pd.DataFrame(robust_test)
robust_agg=[]
for t0 in [2,5,10,20,50]:
 for h0 in [1,3,5]:
  q=robust_test[(robust_test.target_pct==t0)&(robust_test.horizon==f'H+{h0}')]
  atp=int(q.adaptive_TP.sum()); afp=int(q.adaptive_FP.sum()); btp=int(q.baseline_TP.sum()); bfp=int(q.baseline_FP.sum())
  ap=100*atp/(atp+afp) if atp+afp else np.nan; bp=100*btp/(btp+bfp) if btp+bfp else np.nan
  robust_agg.append(dict(target_pct=t0,horizon=f'H+{h0}',adaptive_TP=atp,adaptive_FP=afp,adaptive_precision_pct=ap,baseline_TP=btp,baseline_FP=bfp,baseline_precision_pct=bp,delta_precision_pp=ap-bp if pd.notna(ap) and pd.notna(bp) else np.nan,delta_TP=atp-btp,delta_FP=afp-bfp,recovered_baseline_misses=int(q.recovered_baseline_misses.sum()),baseline_missed_winners=int(q.baseline_missed_winners.sum())))
robust_agg=pd.DataFrame(robust_agg)
robust_train.to_csv(ROOT/'PART111_80_ROBUST_TRAIN_FAMILY_BY_REGIME.csv',index=False,float_format='%.6f')
robust_test.to_csv(ROOT/'PART111_80_ROBUST_HOLDOUT_REGIME_METRICS.csv',index=False,float_format='%.6f')
robust_agg.to_csv(ROOT/'PART111_80_ROBUST_HOLDOUT_AGGREGATE.csv',index=False,float_format='%.6f')
# Global holdout aggregate across regimes, weighted by selected matured candidates.
agg=[]
for t in [2,5,10,20,50]:
 for h in [1,3,5]:
  rows=test[(test.target_pct==t)&(test.horizon==f'H+{h}')]
  tp=int(rows.holdout_TP.sum()); fp=int(rows.holdout_FP.sum()); btp=int(rows.baseline_holdout_TP.sum()); bfp=int(rows.baseline_holdout_FP.sum())
  ap=100*tp/(tp+fp) if tp+fp else np.nan; bp=100*btp/(btp+bfp) if btp+bfp else np.nan
  agg.append(dict(target_pct=t,horizon=f'H+{h}',adaptive_TP=tp,adaptive_FP=fp,adaptive_precision_pct=ap,baseline_TP=btp,baseline_FP=bfp,baseline_precision_pct=bp,delta_precision_pp=ap-bp if pd.notna(ap) and pd.notna(bp) else np.nan,delta_TP=tp-btp,delta_FP=fp-bfp,recovered_baseline_misses=int(rows.recovered_baseline_misses.sum()),baseline_missed_winners=int(rows.baseline_missed_winners.sum())))
agg=pd.DataFrame(agg)
train.to_csv(ROOT/'PART111_80_TRAIN_FAMILY_SELECTION.csv',index=False,float_format='%.6f')
test.to_csv(ROOT/'PART111_80_HOLDOUT_REGIME_METRICS.csv',index=False,float_format='%.6f')
agg.to_csv(ROOT/'PART111_80_HOLDOUT_AGGREGATE.csv',index=False,float_format='%.6f')
# Candidate family selection ledger is small and contains no stock recommendations; preserve regime-specific rule choices.
qa={'part':'PART-111/80','date':'2027-01-02','cost_inr':0,'source':'retained Run #553 and corrected forward-label-v2 only','source_zip_bytes':ZIP.stat().st_size,'source_zip_sha256':sha(ZIP),'source_zip_integrity':'PASS','corrected_label_bytes':LAB.stat().st_size,'corrected_label_sha256':sha(LAB),'panel_rows':len(panel),'universe_rows':len(universe),'cutoffs':100,'train_cutoffs':70,'holdout_cutoffs':30,'candidate_budget_per_cutoff':30,'family_count':len(families),'training_selection':'Within each breadth regime and target/horizon, select family with highest first70 precision; ties by TP descending, FP ascending, family name. No holdout labels used for selection.','features_asof_cutoff_only':True,'future_labels_used_only_for_evaluation':True,'families':families,'holdout_aggregate':agg.to_dict('records'),'holdout_regime_rows':test.to_dict('records'),'robust_one_family_per_regime':{'train_selection':robust_train.to_dict('records'),'holdout_aggregate':robust_agg.to_dict('records')},'acceptance':'DIAGNOSTIC_ONLY; no prospective or production authorization'}
(ROOT/'PART111_80_QA.json').write_text(json.dumps(qa,indent=2))
print('TRAIN SELECTED FAMILIES\n',train.to_string(index=False))
print('\nHOLDOUT REGIME RESULTS\n',test.to_string(index=False))
print('\nHOLDOUT AGGREGATE\n',agg.to_string(index=False))
