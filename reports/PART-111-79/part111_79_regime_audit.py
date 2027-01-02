import zipfile, pandas as pd, numpy as np, hashlib, json, os, math
from pathlib import Path
ROOT=Path('/mnt/data')
ZIP=ROOT/'run553_retained.zip'
LAB=ROOT/'files/PART111_66_CORRECTED_FORWARD_LABEL_V2.csv'
EXPECTED_ZIP='b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd'
sha=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(ZIP)==EXPECTED_ZIP, 'source ZIP SHA-256 mismatch'
with zipfile.ZipFile(ZIP) as z:
    bad=z.testzip(); assert bad is None, f'ZIP integrity failure: {bad}'
    panel=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'),dtype={'SYMBOL':str,'DATE':str})
    universe=pd.read_csv(z.open('outputs/backtest/walk_forward_universe_probabilities.csv'),dtype={'CUT_OFF':str,'SYMBOL':str})
    pred=pd.read_csv(z.open('outputs/backtest/walk_forward_predictions.csv'),dtype={'CUT_OFF':str,'SYMBOL':str})
lab=pd.read_csv(LAB,dtype={'CUT_OFF':str,'SYMBOL':str})
# Input integrity and unique-key gates
assert len(panel)==510916
assert len(universe)==259326 and len(lab)==259326
assert not universe.duplicated(['CUT_OFF','SYMBOL']).any()
assert not lab.duplicated(['CUT_OFF','SYMBOL']).any()
assert not pred.duplicated(['CUT_OFF','SYMBOL']).any()
assert len(pred)==3000 and pred.groupby('CUT_OFF').size().eq(30).all()
assert set(map(tuple,universe[['CUT_OFF','SYMBOL']].values))==set(map(tuple,lab[['CUT_OFF','SYMBOL']].values))
# Rebuild strictly as-of-cutoff features. All rolling windows exclude current bar.
panel['DATE']=pd.to_datetime(panel['DATE'])
panel=panel.sort_values(['SYMBOL','DATE']).copy()
g=panel.groupby('SYMBOL',sort=False)
panel['VOL20_PRIOR']=g['TTL_TRD_QNTY'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).median())
panel['HIGH20_PRIOR']=g['HIGH_PRICE'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
panel['RET5']=g['CLOSE_PRICE'].pct_change(5)*100
panel['RET20']=g['CLOSE_PRICE'].pct_change(20)*100
panel['RVOL20']=panel['TTL_TRD_QNTY']/panel['VOL20_PRIOR']
panel['BREAKOUT_RATIO']=panel['CLOSE_PRICE']/panel['HIGH20_PRIOR']
panel['EMA20']=g['CLOSE_PRICE'].transform(lambda s:s.ewm(span=20,adjust=False,min_periods=20).mean())
panel['EMA50']=g['CLOSE_PRICE'].transform(lambda s:s.ewm(span=50,adjust=False,min_periods=50).mean())
panel['CUT_OFF']=panel['DATE'].dt.strftime('%Y-%m-%d')
# Cross-sectional daily breadth: cutoff-day advances / declines among available EQ observations.
panel['ADVANCE']=panel['CLOSE_PRICE']>panel['PREV_CLOSE']
panel['DECLINE']=panel['CLOSE_PRICE']<panel['PREV_CLOSE']
breadth=panel.groupby('CUT_OFF',as_index=False).agg(valid_symbols=('SYMBOL','count'),advancers=('ADVANCE','sum'),decliners=('DECLINE','sum'))
breadth['advance_share']=breadth['advancers']/breadth['valid_symbols']
# Restrict the regime census to the 100 walk-forward cutoff dates, not all 200 history dates.
cutoff_dates=set(universe['CUT_OFF'].astype(str).unique())
breadth=breadth[breadth['CUT_OFF'].isin(cutoff_dates)].copy()
assert breadth['CUT_OFF'].nunique()==universe['CUT_OFF'].nunique()==100
# Ex-ante fixed classification using cutoff-day breadth only; no future outcome labels.
def regime(v):
    if v>=0.55: return 'BROAD_RISK_ON'
    if v<=0.45: return 'BROAD_RISK_OFF'
    return 'MIXED_BREADTH'
breadth['REGIME']=breadth['advance_share'].map(regime)
# Attach features and regimes to the exact cutoff-symbol universe.
feat=panel[['CUT_OFF','SYMBOL','RVOL20','RET5','RET20','BREAKOUT_RATIO','CLOSE_PRICE','EMA20','EMA50']]
x=universe.merge(feat,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one').merge(breadth[['CUT_OFF','REGIME','advance_share','valid_symbols']],on='CUT_OFF',how='left',validate='many_to_one')
cutoff_order=sorted(x['CUT_OFF'].unique())
period_map={d:('FIRST70' if i<70 else 'LAST30') for i,d in enumerate(cutoff_order)}
x['PERIOD']=x['CUT_OFF'].map(period_map)
assert x.groupby('PERIOD')['CUT_OFF'].nunique().to_dict()=={'FIRST70':70,'LAST30':30}
# Cross-sectional percentile features at each cutoff. Average the two momentum percentile ranks.
def pct(s): return s.rank(pct=True,method='average')*100
x['VOL_PCTL']=x.groupby('CUT_OFF')['RVOL20'].transform(pct)
x['RET5_PCTL']=x.groupby('CUT_OFF')['RET5'].transform(pct)
x['RET20_PCTL']=x.groupby('CUT_OFF')['RET20'].transform(pct)
x['PRICE_PCTL']=(x['RET5_PCTL']+x['RET20_PCTL'])/2
x['BREAKOUT_PCTL']=x.groupby('CUT_OFF')['BREAKOUT_RATIO'].transform(pct)
x['VPS_SCORE']=0.30*x['VOL_PCTL']+0.35*x['PRICE_PCTL']+0.35*x['BREAKOUT_PCTL']
# Seven previously defined signal families, re-evaluated by the new breadth-regime axis.
x['PRICE_STRUCTURE']=x['CLOSE_PRICE'].gt(x['EMA20'])&x['EMA20'].gt(x['EMA50'])
x['BREAKOUT_20D']=x['BREAKOUT_RATIO'].gt(1.0)
x['RVOL_SIGNAL']=x['RVOL20'].ge(1.5)
x['VOLUME_PLUS_STRUCTURE']=x['RVOL_SIGNAL']&x['PRICE_STRUCTURE']
x['PREBREAKOUT']=x['RVOL20'].ge(1.2)&x['PRICE_STRUCTURE']&x['BREAKOUT_RATIO'].between(0.97,1.0,inclusive='both')
x['TRIPLE_CONFIRMATION']=x['RVOL_SIGNAL']&x['PRICE_STRUCTURE']&x['BREAKOUT_20D']
x['EARLY_ACCUMULATION_PROXY']=x['RVOL_SIGNAL']&x['PRICE_STRUCTURE']&(~x['BREAKOUT_20D'])
FAMILIES=['RVOL_SIGNAL','PRICE_STRUCTURE','BREAKOUT_20D','VOLUME_PLUS_STRUCTURE','PREBREAKOUT','TRIPLE_CONFIRMATION','EARLY_ACCUMULATION_PROXY']
# Exact fixed-30 baseline membership from stored walk-forward predictions.
base=pred[['CUT_OFF','SYMBOL']].drop_duplicates().copy(); base['BASELINE_SELECTED']=1
x=x.merge(base,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
x['BASELINE_SELECTED']=x['BASELINE_SELECTED'].fillna(0).astype(int)
# New VPS Top-30 per cutoff; deterministic tie breaks use existing rank/probability, then symbol.
vps=x.sort_values(['CUT_OFF','VPS_SCORE','RANKING_SCORE','WINNER_PROBABILITY','SYMBOL'],ascending=[True,False,False,False,True],kind='mergesort').groupby('CUT_OFF',sort=False).head(30)[['CUT_OFF','SYMBOL']].copy()
vps['VPS_SELECTED']=1
x=x.merge(vps,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
x['VPS_SELECTED']=x['VPS_SELECTED'].fillna(0).astype(int)
assert x.groupby('CUT_OFF')['BASELINE_SELECTED'].sum().eq(30).all()
assert x.groupby('CUT_OFF')['VPS_SELECTED'].sum().eq(30).all()
# Join corrected forward labels; labels are evaluation-only, never score inputs.
label_cols=['CUT_OFF','SYMBOL']+[f'H{h}_{t}PCT' for h in [1,3,5] for t in [2,5,10,20,50]]+[f'H{h}_MATURE' for h in [1,3,5]]
x=x.merge(lab[label_cols],on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
assert x[[f'H{h}_MATURE' for h in [1,3,5]]].notna().all().all()
# Per regime confusion matrices, recovery and selection overlap.
rows=[]
for reg,grp in x.groupby('REGIME',sort=True):
  for rank_name,selcol in [('BASELINE','BASELINE_SELECTED'),('VPS','VPS_SELECTED')]:
    for h in [1,3,5]:
      mature=grp[f'H{h}_MATURE'].eq(1)
      selected=grp[selcol].eq(1)&mature
      for t in [2,5,10,20,50]:
        y=grp[f'H{h}_{t}PCT'].eq(1)&mature
        tp=int((selected&y).sum()); fp=int((selected&~y&mature).sum()); fn=int((~grp[selcol].eq(1)&y).sum()); tn=int((~grp[selcol].eq(1)&~y&mature).sum())
        n=int(mature.sum()); winners=int(y.sum()); ns=int(selected.sum())
        precision=100*tp/(tp+fp) if tp+fp else np.nan
        recall=100*tp/(tp+fn) if tp+fn else np.nan
        rows.append(dict(regime=reg,ranking=rank_name,target_pct=t,horizon=f'H+{h}',universe_rows=len(grp),mature_rows=n,selected_mature=ns,winners=winners,TP=tp,FP=fp,FN=fn,TN=tn,precision_pct=precision,recall_pct=recall))
metrics=pd.DataFrame(rows)
# Baseline-vs-VPS deltas and recovered missed winners within each regime.
deltas=[]
for reg,grp in x.groupby('REGIME',sort=True):
  for h in [1,3,5]:
    mature=grp[f'H{h}_MATURE'].eq(1)
    for t in [2,5,10,20,50]:
      y=grp[f'H{h}_{t}PCT'].eq(1)&mature
      b=grp['BASELINE_SELECTED'].eq(1); v=grp['VPS_SELECTED'].eq(1)
      btp=int((b&y).sum()); vtp=int((v&y).sum()); bfp=int((b&~y&mature).sum()); vfp=int((v&~y&mature).sum())
      bprec=100*btp/int((b&mature).sum()) if int((b&mature).sum()) else np.nan
      vprec=100*vtp/int((v&mature).sum()) if int((v&mature).sum()) else np.nan
      baseline_misses=int((~b&y).sum()); recovered=int((v&~b&y).sum())
      deltas.append(dict(regime=reg,target_pct=t,horizon=f'H+{h}',baseline_TP=btp,VPS_TP=vtp,delta_TP=vtp-btp,baseline_FP=bfp,VPS_FP=vfp,delta_FP=vfp-bfp,baseline_precision_pct=bprec,VPS_precision_pct=vprec,delta_precision_pp=vprec-bprec,baseline_missed_winners=baseline_misses,recovered_baseline_misses=recovered,recovered_share_pct=100*recovered/baseline_misses if baseline_misses else np.nan,baseline_candidates=int((b&mature).sum()),VPS_candidates=int((v&mature).sum())))
delta=pd.DataFrame(deltas)
# Regime census, temporal coverage and candidate overlap.
reg_census=breadth.groupby('REGIME').agg(cutoffs=('CUT_OFF','nunique'),mean_advance_share=('advance_share','mean'),min_advance_share=('advance_share','min'),max_advance_share=('advance_share','max')).reset_index()
reg_census=reg_census.merge(x.groupby('REGIME').agg(universe_rows=('SYMBOL','size'),baseline_candidates=('BASELINE_SELECTED','sum'),VPS_candidates=('VPS_SELECTED','sum')).reset_index(),on='REGIME')
overlap=[]
for reg,grp in x.groupby('REGIME',sort=True):
  overlap_count=int(((grp.BASELINE_SELECTED==1)&(grp.VPS_SELECTED==1)).sum())
  overlap.append(dict(regime=reg,baseline_candidates=int(grp.BASELINE_SELECTED.sum()),VPS_candidates=int(grp.VPS_SELECTED.sum()),overlap=overlap_count,overlap_pct=100*overlap_count/int(grp.BASELINE_SELECTED.sum()) if grp.BASELINE_SELECTED.sum() else np.nan))
overlap=pd.DataFrame(overlap)
# Fixed-30 family-by-regime selections: family members rank first, then existing rank/probability tie-breaks.
family_rows=[]; family_coverage=[]
for fam in FAMILIES:
    chosen=x.sort_values(['CUT_OFF',fam,'RANKING_SCORE','WINNER_PROBABILITY','SYMBOL'],ascending=[True,False,False,False,True],kind='mergesort').groupby('CUT_OFF',sort=False).head(30)[['CUT_OFF','SYMBOL',fam]].copy()
    assert chosen.groupby('CUT_OFF').size().eq(30).all() and len(chosen)==3000
    chosen['FAMILY_SELECTED']=1
    chosen['FAMILY_MEMBER']=chosen[fam].astype(bool)
    z=x.merge(chosen[['CUT_OFF','SYMBOL','FAMILY_SELECTED','FAMILY_MEMBER']],on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
    z['FAMILY_SELECTED']=z['FAMILY_SELECTED'].fillna(0).astype(int)
    z['FAMILY_MEMBER']=z['FAMILY_MEMBER'].fillna(False).astype(bool)
    for (reg,period),grp in z.groupby(['REGIME','PERIOD'],sort=True):
      sel=grp['FAMILY_SELECTED'].eq(1)
      family_coverage.append(dict(regime=reg,period=period,signal_family=fam,selected_total=int(sel.sum()),selected_family_members=int((sel&grp['FAMILY_MEMBER']).sum()),family_budget_fill_pct=100*(sel&grp['FAMILY_MEMBER']).sum()/sel.sum() if sel.sum() else np.nan))
      base=grp['BASELINE_SELECTED'].eq(1)
      for h in [1,3,5]:
       mature=grp[f'H{h}_MATURE'].eq(1)
       for t in [2,5,10]:
        y=grp[f'H{h}_{t}PCT'].eq(1)&mature
        active=sel&mature
        tp=int((active&y).sum()); fp=int((active&~y&mature).sum()); fn=int((~sel&y).sum())
        btp=int((base&y).sum()); bfp=int((base&~y&mature).sum())
        precision=100*tp/(tp+fp) if tp+fp else np.nan
        bprecision=100*btp/(btp+bfp) if btp+bfp else np.nan
        family_rows.append(dict(regime=reg,period=period,signal_family=fam,target_pct=t,horizon=f'H+{h}',selected_mature=int(active.sum()),selected_family_members=int((active&grp['FAMILY_MEMBER']).sum()),winners=int(y.sum()),TP=tp,FP=fp,FN=fn,precision_pct=precision,recall_pct=100*tp/(tp+fn) if tp+fn else np.nan,baseline_TP=btp,delta_TP=tp-btp,baseline_precision_pct=bprecision,delta_precision_pp=precision-bprecision,recovered_baseline_misses=int((sel&~base&y).sum())))
family_metrics=pd.DataFrame(family_rows); family_cov=pd.DataFrame(family_coverage)
# Period-by-regime VPS comparison and stability check (same fixed-30 budget).
period_rows=[]
for (reg,period),grp in x.groupby(['REGIME','PERIOD'],sort=True):
  for h in [1,3,5]:
   mature=grp[f'H{h}_MATURE'].eq(1)
   for t in [2,5,10]:
    y=grp[f'H{h}_{t}PCT'].eq(1)&mature
    vals={}
    for label,col in [('BASELINE','BASELINE_SELECTED'),('VPS','VPS_SELECTED')]:
     sel=grp[col].eq(1)&mature
     tp=int((sel&y).sum()); fp=int((sel&~y&mature).sum())
     vals[label]=(tp,fp,100*tp/(tp+fp) if tp+fp else np.nan)
    period_rows.append(dict(regime=reg,period=period,target_pct=t,horizon=f'H+{h}',baseline_TP=vals['BASELINE'][0],VPS_TP=vals['VPS'][0],delta_TP=vals['VPS'][0]-vals['BASELINE'][0],baseline_FP=vals['BASELINE'][1],VPS_FP=vals['VPS'][1],delta_FP=vals['VPS'][1]-vals['BASELINE'][1],baseline_precision_pct=vals['BASELINE'][2],VPS_precision_pct=vals['VPS'][2],delta_precision_pp=vals['VPS'][2]-vals['BASELINE'][2]))
period_metrics=pd.DataFrame(period_rows)
stab=period_metrics.pivot(index=['regime','target_pct','horizon'],columns='period',values='delta_precision_pp').reset_index()
stab['positive_both_periods']=stab['FIRST70'].gt(0)&stab['LAST30'].gt(0)
stab['sign_reversal']=np.sign(stab['FIRST70'])!=np.sign(stab['LAST30'])
# Signal-family temporal stability: compare each family against baseline by regime across the two periods.
family_stab=family_metrics.pivot(index=['regime','signal_family','target_pct','horizon'],columns='period',values='delta_precision_pp').reset_index()
family_stab['positive_both_periods']=family_stab['FIRST70'].gt(0)&family_stab['LAST30'].gt(0)
family_stab['sign_reversal']=np.sign(family_stab['FIRST70'])!=np.sign(family_stab['LAST30'])
# Save outputs
out={
 'PART111_79_REGIME_METRICS.csv':metrics,
 'PART111_79_REGIME_RECOVERY_DELTAS.csv':delta,
 'PART111_79_REGIME_CENSUS.csv':reg_census,
 'PART111_79_REGIME_OVERLAP.csv':overlap,
 'PART111_79_SIGNAL_FAMILY_REGIME_METRICS.csv':family_metrics,
 'PART111_79_SIGNAL_FAMILY_COVERAGE.csv':family_cov,
 'PART111_79_PERIOD_REGIME_DELTAS.csv':period_metrics,
 'PART111_79_VPS_TEMPORAL_STABILITY.csv':stab,
 'PART111_79_SIGNAL_FAMILY_TEMPORAL_STABILITY.csv':family_stab,
}
for name,df in out.items(): df.to_csv(ROOT/name,index=False,float_format='%.6f')
# Candidate sample with regime and feature score, no outcomes included.
x[['CUT_OFF','SYMBOL','REGIME','advance_share','RVOL20','RET5','RET20','BREAKOUT_RATIO','VPS_SCORE','BASELINE_SELECTED','VPS_SELECTED']].to_csv(ROOT/'PART111_79_CANDIDATE_MEMBERSHIP.csv',index=False,float_format='%.6f')
qa={
 'part':'PART-111/79','date':'2027-01-02','cost_inr':0,
 'mode':'offline regime-stratified fixed-30 candidate recovery diagnostic; retained Run #553 only',
 'source_zip_bytes':ZIP.stat().st_size,'source_zip_sha256':sha(ZIP),'zip_integrity':'PASS',
 'corrected_label_bytes':LAB.stat().st_size,'corrected_label_sha256':sha(LAB),
 'panel_rows':len(panel),'universe_rows':len(universe),'label_rows':len(lab),'prediction_rows':len(pred),'cutoffs':int(universe.CUT_OFF.nunique()),
 'universe_label_one_to_one':True,'baseline_30_per_cutoff':True,'vps_30_per_cutoff':True,'feature_missing_rows':int(x[['RVOL20','RET5','RET20','BREAKOUT_RATIO']].isna().any(axis=1).sum()),
 'selected_feature_missing_rows':{'baseline':int(((x.BASELINE_SELECTED==1)&x[['RVOL20','RET5','RET20','BREAKOUT_RATIO']].isna().any(axis=1)).sum()),'vps':int(((x.VPS_SELECTED==1)&x[['RVOL20','RET5','RET20','BREAKOUT_RATIO']].isna().any(axis=1)).sum())},
 'regime_definition':'Cutoff-day cross-sectional breadth from retained EQ panel: BROAD_RISK_ON if advancing share >=0.55; BROAD_RISK_OFF if <=0.45; otherwise MIXED_BREADTH. Regime is descriptive, not a formal Nifty index regime.',
 'score_definition':'VPS_SCORE = 0.30*cross-sectional RVOL20 percentile + 0.35*mean(RET5 percentile, RET20 percentile) + 0.35*cross-sectional CLOSE/prior-20-session-HIGH percentile. Rolling reference windows exclude cutoff bar; no future labels in score.',
 'evaluation_targets_pct':[2,5,10,20,50],'horizons':['H+1','H+3','H+5'],'signal_families':FAMILIES,
 'family_budget_fill':family_cov.to_dict('records'),
 'vps_positive_both_periods_cells':int(stab.positive_both_periods.sum()),'vps_period_cells':len(stab),'vps_sign_reversal_cells':int(stab.sign_reversal.sum()),
 'family_positive_both_periods_cells':int(family_stab.positive_both_periods.sum()),'family_period_cells':len(family_stab),'family_sign_reversal_cells':int(family_stab.sign_reversal.sum()),
 'regime_census':reg_census.to_dict('records'),'overlap':overlap.to_dict('records'),
 'artifacts':{name:{'bytes':(ROOT/name).stat().st_size,'sha256':sha(ROOT/name)} for name in list(out)+['PART111_79_CANDIDATE_MEMBERSHIP.csv']}
}
(ROOT/'PART111_79_QA.json').write_text(json.dumps(qa,indent=2))
# Report
report=[]
report += ['# PRECISION-WIRES V11.3 — PART-111/79','Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0','## Objective','Regime-stratified candidate recovery and false-positive / missed-winner audit using retained Run #553 and corrected forward-label-v2. No new NSE retrieval.','', '## Preflight and hard gates', '- Main Continuity Ledger main blob: `92a3862099ed25c23267b5158388dfd802251fec`; latest recorded PART remains 111/64, so PART-111/65–78 are not reconciled into main.', '- G0 `config/permissions/nse_research_permission.json`: `BLOCKED`; blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`; approval provenance `UNVERIFIED`; authorized scopes empty.', '- Run #553 artifact #17138800063 was re-downloaded read-only; no external collection, workflow dispatch, production edit, trade replay or spend.', '- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2 and GCR unchanged.', '', '## Source integrity and joins', f'- Run #553 ZIP: {ZIP.stat().st_size} bytes; SHA-256 `{sha(ZIP)}`; ZIP member test PASS.', f'- Daily panel: {len(panel):,} rows; universe: {len(universe):,} cutoff-symbol rows; corrected labels: {len(lab):,}; cutoffs: {universe.CUT_OFF.nunique()}.', '- Universe/label keys one-to-one; baseline and VPS each select exactly 30 candidates per cutoff (3,000 total).', '- Corrected labels are high-touch historical outcomes, not executable P&L; PIT identity remains NOT PROVEN.', '', '## Regime definition and no-lookahead controls', '- Regime is a descriptive cross-sectional breadth proxy computed from each cutoff-day EQ panel: BROAD_RISK_ON ≥55% advancers; BROAD_RISK_OFF ≤45%; otherwise MIXED_BREADTH.', '- All candidate features use data available through cutoff only. Volume and 20-session-high reference windows are shifted to exclude the cutoff bar; no future label enters VPS score.', '- VPS score retains the Part-78 weights: 30% volume percentile, 35% average of 5/20-session return percentiles, 35% close/prior-20-session-high percentile. Fixed Top-30 per cutoff.', '- The 55%/45% breadth bands are explicit diagnostic conventions, not trained or validated market-state boundaries.', '', '## Regime census', reg_census.to_markdown(index=False), '', '## Fixed-budget candidate overlap', overlap.to_markdown(index=False), '', '## Recovery deltas: +2% and +5%', delta[delta.target_pct.isin([2,5])][['regime','target_pct','horizon','baseline_TP','VPS_TP','delta_TP','baseline_FP','VPS_FP','delta_FP','delta_precision_pp','baseline_missed_winners','recovered_baseline_misses','recovered_share_pct']].to_markdown(index=False), '', '## Signal-family by regime and temporal period fixed-30 results', family_metrics[family_metrics.target_pct.isin([2,5])][['regime','period','signal_family','target_pct','horizon','TP','FP','precision_pct','delta_TP','delta_precision_pp','recovered_baseline_misses']].to_markdown(index=False), '', '## VPS temporal stability by regime', stab.to_markdown(index=False), '', f"- VPS delta precision positive in both first70 and last30: {int(stab.positive_both_periods.sum())}/{len(stab)} regime/target/horizon cells; sign reversals: {int(stab.sign_reversal.sum())}.", f"- Signal-family delta precision positive in both periods: {int(family_stab.positive_both_periods.sum())}/{len(family_stab)} regime/family/target/horizon cells; sign reversals: {int(family_stab.sign_reversal.sum())}.", '', '## Interpretation', '- Results are regime-conditional retrospective diagnostics. Positive aggregate or regime-specific deltas do not establish a stable prospective edge.', '- A regime with small cutoff count or sparse target winners has high uncertainty; do not promote a regime-specific rule from this audit alone.', '- G0 BLOCKED and PIT identity NOT PROVEN prevent prospective production ranking, new collection, or claims of authorized detection capability.', '', '## Acceptance', '- Retained ZIP integrity and exact source joins: PASS_DIAGNOSTIC.', '- Regime classification, seven-family fixed-30 stratification and exact QA invariants: PASS_DIAGNOSTIC.', '- Robust regime-specific improvement and prospective 2–5% detection: NOT ESTABLISHED.', '- G0: BLOCKED; PIT identity: NOT PROVEN; production: UNCHANGED.', '', '## Artifacts']
for name in list(out)+['PART111_79_CANDIDATE_MEMBERSHIP.csv','PART111_79_QA.json']:
    if (ROOT/name).exists(): report.append(f'- `{name}` — {(ROOT/name).stat().st_size} bytes; SHA-256 `{sha(ROOT/name)}`')
(ROOT/'PART111_79_EVIDENCE_REPORT.md').write_text('\n'.join(report)+'\n')
manifest={name:{'bytes':(ROOT/name).stat().st_size,'sha256':sha(ROOT/name)} for name in list(out)+['PART111_79_CANDIDATE_MEMBERSHIP.csv','PART111_79_QA.json','PART111_79_EVIDENCE_REPORT.md','part111_79_regime_audit.py']}
(ROOT/'PART111_79_HASH_MANIFEST.json').write_text(json.dumps({'part':'PART-111/79','source_zip_sha256':sha(ZIP),'corrected_label_sha256':sha(LAB),'outputs':manifest},indent=2))
print('REGIME CENSUS\n',reg_census.to_string(index=False))
print('\nOVERLAP\n',overlap.to_string(index=False))
print('\nDELTA +2/+5\n',delta[delta.target_pct.isin([2,5])][['regime','target_pct','horizon','delta_TP','delta_FP','delta_precision_pp','recovered_baseline_misses','recovered_share_pct']].to_string(index=False))
print('\nQA',json.dumps(qa,indent=2))