import pandas as pd, numpy as np, zipfile, hashlib, json, os
from pathlib import Path
Z='/mnt/data/RUN553_PART111_68_RVOL_THRESHOLD_SWEEP.zip'
LABELS='/mnt/data/PART111_66/PART111_66_CORRECTED_FORWARD_LABEL_V2.csv'
OUT=Path('/mnt/data/PART111_68'); OUT.mkdir(exist_ok=True)
with zipfile.ZipFile(Z) as z:
 d=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'),dtype={'SYMBOL':str,'CLOSE_PRICE':str,'HIGH_PRICE':str,'TTL_TRD_QNTY':str})
labels=pd.read_csv(LABELS,dtype={'SYMBOL':str,'CUT_OFF':str})
d['DATE']=pd.to_datetime(d.DATE); d=d.sort_values(['SYMBOL','DATE']).reset_index(drop=True)
for c in ['CLOSE_PRICE','HIGH_PRICE','TTL_TRD_QNTY']: d[c]=pd.to_numeric(d[c],errors='coerce')
g=d.groupby('SYMBOL',sort=False,group_keys=False)
d['VOL_AVG20_PREV']=g.TTL_TRD_QNTY.transform(lambda s:s.shift(1).rolling(20,min_periods=20).mean())
d['RVOL20_PREV']=d.TTL_TRD_QNTY/d.VOL_AVG20_PREV
d['PRIOR_HIGH20']=g.HIGH_PRICE.transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
d['EMA20']=g.CLOSE_PRICE.transform(lambda s:s.ewm(span=20,adjust=False,min_periods=20).mean())
d['EMA50']=g.CLOSE_PRICE.transform(lambda s:s.ewm(span=50,adjust=False,min_periods=50).mean())
d['STRUCTURE_BULL']=(d.CLOSE_PRICE>d.EMA20)&(d.EMA20>d.EMA50)
d['BREAKOUT20']=d.CLOSE_PRICE>d.PRIOR_HIGH20
d['DIST_TO_HIGH_PCT']=(d.PRIOR_HIGH20-d.CLOSE_PRICE)/d.PRIOR_HIGH20*100
d['CUT_OFF']=d.DATE.dt.strftime('%Y-%m-%d')
feat=d[['CUT_OFF','SYMBOL','RVOL20_PREV','PRIOR_HIGH20','EMA20','EMA50','STRUCTURE_BULL','BREAKOUT20','DIST_TO_HIGH_PCT']]
x=labels.merge(feat,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
x['FEATURE_VALID']=x[['RVOL20_PREV','PRIOR_HIGH20','EMA20','EMA50']].notna().all(axis=1)
v=x[x.FEATURE_VALID].copy()
rows=[]
for rvol in [1.0,1.2,1.5,2.0,2.5,3.0]:
 for band in [1.0,3.0,5.0]:
  sig=(v.RVOL20_PREV>=rvol)&v.STRUCTURE_BULL&(v.DIST_TO_HIGH_PCT>=0)&(v.DIST_TO_HIGH_PCT<=band)
  for target,h in [('2PCT',1),('2PCT',3),('2PCT',5),('5PCT',1),('5PCT',3),('5PCT',5),('10PCT',5),('20PCT',5),('50PCT',5)]:
   m=v[f'H{h}_MATURE'].eq(1); s=sig[m]; y=v.loc[m,f'H{h}_{target}'].eq(1)
   tp=int((s&y).sum()); fp=int((s&~y).sum()); fn=int((~s&y).sum()); tn=int((~s&~y).sum())
   rows.append(dict(stage='PREBREAKOUT',rvol_threshold=rvol,near_high_band_pct=band,target=target,horizon=f'H+{h}',n=int(m.sum()),signals=int(s.sum()),TP=tp,FP=fp,FN=fn,TN=tn,precision=tp/(tp+fp) if tp+fp else np.nan,recall=tp/(tp+fn) if tp+fn else np.nan,fp_rate=fp/(tp+fp) if tp+fp else np.nan))
 sig=(v.RVOL20_PREV>=rvol)&v.STRUCTURE_BULL&(~v.BREAKOUT20)
 for target,h in [('2PCT',1),('2PCT',3),('2PCT',5),('5PCT',1),('5PCT',3),('5PCT',5),('10PCT',5),('20PCT',5),('50PCT',5)]:
  m=v[f'H{h}_MATURE'].eq(1); s=sig[m]; y=v.loc[m,f'H{h}_{target}'].eq(1)
  tp=int((s&y).sum()); fp=int((s&~y).sum()); fn=int((~s&y).sum()); tn=int((~s&~y).sum())
  rows.append(dict(stage='EARLY_ACCUMULATION',rvol_threshold=rvol,near_high_band_pct=np.nan,target=target,horizon=f'H+{h}',n=int(m.sum()),signals=int(s.sum()),TP=tp,FP=fp,FN=fn,TN=tn,precision=tp/(tp+fp) if tp+fp else np.nan,recall=tp/(tp+fn) if tp+fn else np.nan,fp_rate=fp/(tp+fp) if tp+fp else np.nan))
pd.DataFrame(rows).to_csv(OUT/'PART111_68_RVOL_THRESHOLD_SWEEP.csv',index=False)
# temporal stability
cuts=sorted(v.CUT_OFF.unique()); split=cuts[69]; temp=[]
for period,sub in [('FIRST_70_CUTOFFS',v[v.CUT_OFF<=split]),('LAST_30_CUTOFFS',v[v.CUT_OFF>split])]:
 for rvol in [1.0,1.2,1.5,2.0]:
  sig=(sub.RVOL20_PREV>=rvol)&sub.STRUCTURE_BULL&(~sub.BREAKOUT20); m=sub.H5_MATURE.eq(1); s=sig[m]; y=sub.loc[m,'H5_5PCT'].eq(1)
  tp=int((s&y).sum()); fp=int((s&~y).sum()); fn=int((~s&y).sum())
  temp.append(dict(period=period,cutoffs=sub.CUT_OFF.nunique(),rvol_threshold=rvol,n=int(m.sum()),signals=int(s.sum()),TP=tp,FP=fp,FN=fn,precision=tp/(tp+fp) if tp+fp else np.nan,recall=tp/(tp+fn) if tp+fn else np.nan))
pd.DataFrame(temp).to_csv(OUT/'PART111_68_TEMPORAL_STABILITY.csv',index=False)
print('completed')

# Latest historical cutoff candidate snapshot (not a live watchlist)
latest=x.CUT_OFF.max()
last=x[(x.CUT_OFF==latest)&x.FEATURE_VALID].copy()
last['EARLY_ACCUM_RVOL10']=(last.RVOL20_PREV>=1.0)&last.STRUCTURE_BULL&(~last.BREAKOUT20)
last['PREBREAKOUT_RVOL10_BAND5']=(last.RVOL20_PREV>=1.0)&last.STRUCTURE_BULL&(last.DIST_TO_HIGH_PCT>=0)&(last.DIST_TO_HIGH_PCT<=5)
last['PREBREAKOUT_RVOL12_BAND3']=(last.RVOL20_PREV>=1.2)&last.STRUCTURE_BULL&(last.DIST_TO_HIGH_PCT>=0)&(last.DIST_TO_HIGH_PCT<=3)
last['TRIPLE_RVOL15']=(last.RVOL20_PREV>=1.5)&last.STRUCTURE_BULL&last.BREAKOUT20
last=last[last[['EARLY_ACCUM_RVOL10','PREBREAKOUT_RVOL10_BAND5','PREBREAKOUT_RVOL12_BAND3','TRIPLE_RVOL15']].any(axis=1)].copy()
last['RADAR_STAGE']=np.select([last.TRIPLE_RVOL15,last.PREBREAKOUT_RVOL12_BAND3,last.PREBREAKOUT_RVOL10_BAND5,last.EARLY_ACCUM_RVOL10],['TRIPLE_CONFIRMATION','PREBREAKOUT_RVOL12_BAND3','PREBREAKOUT_RVOL10_BAND5','EARLY_ACCUMULATION_RVOL10'],default='NONE')
last[['CUT_OFF','SYMBOL','ISIN','ISIN_STATUS','PIT_STATUS','RVOL20_PREV','PRIOR_HIGH20','EMA20','EMA50','DIST_TO_HIGH_PCT','BREAKOUT20','STRUCTURE_BULL','EARLY_ACCUM_RVOL10','PREBREAKOUT_RVOL10_BAND5','PREBREAKOUT_RVOL12_BAND3','TRIPLE_RVOL15','RADAR_STAGE']].to_csv(OUT/'PART111_68_LAST_CUTOFF_CANDIDATES.csv',index=False)
# Baseline comparison sourced from the already accepted PART-111/67 diagnostic metrics
base=pd.read_csv('/mnt/data/PART111_67/PART111_67_VPB_METRICS.csv')
base=base[(base.signal.isin(['ALL_FEATURE_VALID_BASELINE','EARLY_ACCUMULATION_PROXY','PREBREAKOUT','TRIPLE_CONFIRMATION'])) & (base.target.isin(['2PCT','5PCT','10PCT','20PCT','50PCT']))]
base.to_csv(OUT/'PART111_68_BASELINE_COMPARISON.csv',index=False)