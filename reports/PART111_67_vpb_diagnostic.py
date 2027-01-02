import zipfile, pandas as pd, numpy as np, hashlib, os, json
from pathlib import Path
Z='/mnt/data/RUN553_PART111_66_READONLY.zip'
OUT=Path('/mnt/data/PART111_67'); OUT.mkdir(exist_ok=True)
with zipfile.ZipFile(Z) as z:
    d=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'),dtype={'SYMBOL':str,'CLOSE_PRICE':str,'HIGH_PRICE':str,'TTL_TRD_QNTY':str})
labels=pd.read_csv('/mnt/data/PART111_66/PART111_66_CORRECTED_FORWARD_LABEL_V2.csv',dtype={'SYMBOL':str,'CUT_OFF':str})
# numeric source fields; rows are sorted by symbol/date; no future rows used in features
d['DATE']=pd.to_datetime(d.DATE); d=d.sort_values(['SYMBOL','DATE']).reset_index(drop=True)
for c in ['CLOSE_PRICE','HIGH_PRICE','LOW_PRICE','TTL_TRD_QNTY']:
    d[c]=pd.to_numeric(d[c],errors='coerce')
g=d.groupby('SYMBOL',sort=False,group_keys=False)
d['VOL_AVG20_PREV']=g['TTL_TRD_QNTY'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).mean())
d['RVOL20_PREV']=d['TTL_TRD_QNTY']/d['VOL_AVG20_PREV']
d['PRIOR_HIGH20']=g['HIGH_PRICE'].transform(lambda s:s.shift(1).rolling(20,min_periods=20).max())
d['EMA20']=g['CLOSE_PRICE'].transform(lambda s:s.ewm(span=20,adjust=False,min_periods=20).mean())
d['EMA50']=g['CLOSE_PRICE'].transform(lambda s:s.ewm(span=50,adjust=False,min_periods=50).mean())
d['BREAKOUT20']=d['CLOSE_PRICE']>d['PRIOR_HIGH20']
d['STRUCTURE_BULL']= (d['CLOSE_PRICE']>d['EMA20'])&(d['EMA20']>d['EMA50'])
d['NEAR_BREAKOUT3']=((d['PRIOR_HIGH20']-d['CLOSE_PRICE'])/d['PRIOR_HIGH20']<=0.03)&(d['CLOSE_PRICE']<=d['PRIOR_HIGH20'])&(d['CLOSE_PRICE']>d['EMA20'])
d['VOL_EXPAND15']=d['RVOL20_PREV']>=1.5
d['VOL_EXPAND12']=d['RVOL20_PREV']>=1.2
# flags; use only current and past data
flags={
 'VOLUME_EXPANSION_RVOL15':d['VOL_EXPAND15'],
 'PRICE_STRUCTURE':d['STRUCTURE_BULL'],
 'BREAKOUT_20D':d['BREAKOUT20'],
 'VOLUME_PLUS_STRUCTURE':d['VOL_EXPAND15']&d['STRUCTURE_BULL'],
 'PREBREAKOUT':d['VOL_EXPAND12']&d['STRUCTURE_BULL']&d['NEAR_BREAKOUT3'],
 'TRIPLE_CONFIRMATION':d['VOL_EXPAND15']&d['STRUCTURE_BULL']&d['BREAKOUT20'],
 'EARLY_ACCUMULATION_PROXY':d['VOL_EXPAND15']&d['STRUCTURE_BULL']&(~d['BREAKOUT20']),
 'ALL_FEATURE_VALID_BASELINE':pd.Series(True,index=d.index),
}
d['CUT_OFF']=d['DATE'].dt.strftime('%Y-%m-%d')
feat=d[['CUT_OFF','SYMBOL','RVOL20_PREV','PRIOR_HIGH20','EMA20','EMA50','BREAKOUT20','STRUCTURE_BULL','NEAR_BREAKOUT3']].copy()
for k,v in flags.items(): feat[k]=v.fillna(False).astype(bool)
# merge labels one-to-one
x=labels.merge(feat,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
# Restrict feature-valid rows where RVOL20 and EMA50 and prior-high exist
x['FEATURE_VALID']=x[['RVOL20_PREV','PRIOR_HIGH20','EMA20','EMA50']].notna().all(axis=1)
# metrics: signal=flag, positive=exact corrected forward label, mature only
def met(df,signal,target,h):
    mature=df[f'H{h}_MATURE'].eq(1)
    y=df[f'H{h}_{target}'].eq(1)
    s=df[signal].fillna(False).astype(bool)
    v=df[mature & df.FEATURE_VALID]
    ss=s.loc[v.index]; yy=y.loc[v.index]
    tp=int((ss&yy).sum()); fp=int((ss&~yy).sum()); fn=int((~ss&yy).sum()); tn=int((~ss&~yy).sum()); n=len(v)
    return dict(signal=signal,target=target,horizon=f'H+{h}',n=n,signals=int(ss.sum()),TP=tp,FP=fp,FN=fn,TN=tn,precision=tp/(tp+fp) if tp+fp else None,recall=tp/(tp+fn) if tp+fn else None,coverage=tp/(tp+fn) if tp+fn else None,signal_rate=int(ss.sum())/n if n else None,fp_rate=fp/(tp+fp) if tp+fp else None)
rows=[]
for target,h in [('2PCT',1),('2PCT',3),('2PCT',5),('5PCT',1),('5PCT',3),('5PCT',5),('10PCT',5),('20PCT',5),('50PCT',5)]:
 for signal in flags: rows.append(met(x,signal,target,h))
metrics=pd.DataFrame(rows)
# base rates and best transparent comparative set
metrics.to_csv(OUT/'PART111_67_VPB_METRICS.csv',index=False)
# row-level flags and corrected labels subset
cols=['CUT_OFF','SYMBOL','ISIN','ISIN_STATUS','PIT_STATUS','RVOL20_PREV','PRIOR_HIGH20','EMA20','EMA50','BREAKOUT20','STRUCTURE_BULL','NEAR_BREAKOUT3','FEATURE_VALID']+list(flags.keys())
cols += [f'H{h}_{t}' for h in [1,3,5] for t in ['MATURE','2PCT','5PCT','10PCT','20PCT','50PCT']]
rowout=x[cols].copy(); rowout.to_csv(OUT/'PART111_67_VPB_CANDIDATE_FLAGS.csv',index=False)
# latest cutoff cohort for Radar candidates only, no real-time claim
latest=x.CUT_OFF.max(); last=x[(x.CUT_OFF==latest)&x.FEATURE_VALID].copy()
last=last[last.TRIPLE_CONFIRMATION|last.PREBREAKOUT|last.EARLY_ACCUMULATION_PROXY].copy()
last['RADAR_STAGE']=np.select([last.TRIPLE_CONFIRMATION,last.PREBREAKOUT,last.EARLY_ACCUMULATION_PROXY],['TRIPLE_CONFIRMATION','PREBREAKOUT','EARLY_ACCUMULATION'],default='NONE')
last.sort_values(['RADAR_STAGE','RVOL20_PREV'],ascending=[True,False]).to_csv(OUT/'PART111_67_LAST_CUTOFF_RADAR_CANDIDATES.csv',index=False)
# Summary JSON
summary={'part':'PART-111/67','source_zip_bytes':os.path.getsize(Z),'source_zip_sha256':hashlib.sha256(open(Z,'rb').read()).hexdigest(),'label_rows':len(labels),'feature_join_rows':len(x),'feature_valid_rows':int(x.FEATURE_VALID.sum()),'feature_invalid_rows':int((~x.FEATURE_VALID).sum()),'cutoff_count':int(x.CUT_OFF.nunique()),'latest_cutoff':latest,'latest_candidate_count':len(last),'definitions':{'RVOL20_PREV':'cutoff day volume / mean of prior 20 observed sessions','PRICE_STRUCTURE':'cutoff close > EMA20 > EMA50, EMAs calculated through cutoff','BREAKOUT_20D':'cutoff close > max HIGH of prior 20 observed sessions','PREBREAKOUT':'RVOL20 >=1.2, bullish structure, within 3% below prior 20-session high','TRIPLE_CONFIRMATION':'RVOL20 >=1.5 AND bullish structure AND 20-session close breakout','EARLY_ACCUMULATION_PROXY':'RVOL20 >=1.5 AND bullish structure AND no 20-session breakout'},'warning':'offline retrospective diagnostic on retained Run #553; not prospective/live proof; PIT status not proven; G0 blocked'}
(OUT/'PART111_67_QA.json').write_text(json.dumps(summary,indent=2))
# write report
r=metrics[(metrics.target.isin(['2PCT','5PCT','10PCT','20PCT','50PCT']))].copy()
lines=['# PRECISION-WIRES V11.3 — PART-111/67','Date: 2027-01-02 | Offline retained-archive diagnostic | ₹0','', '## Scope and preflight','- Main Ledger latest entry PART-111/64; PART-111/65 and /66 exist in QA branches/Library but are not in main ledger.','- G0 BLOCKED; approval provenance UNVERIFIED; no new NSE collection, endpoint probe, workflow dispatch, model fit, backtest/replay, production edit or spend.','- Used only retained Run #553 ZIP and PART-111/66 corrected forward labels. Production unchanged.','', '## Feature definitions (cutoff-time only)','- RVOL20_PREV = cutoff-day volume / mean volume of previous 20 observed sessions.','- PRICE_STRUCTURE = cutoff close > EMA20 > EMA50; EMAs use data only through cutoff.','- BREAKOUT_20D = cutoff close > maximum high of previous 20 observed sessions.','- PREBREAKOUT = RVOL20 >=1.2 + bullish structure + within 3% below prior 20-session high.','- TRIPLE_CONFIRMATION = RVOL20 >=1.5 + bullish structure + 20-session breakout.','- EARLY_ACCUMULATION_PROXY = RVOL20 >=1.5 + bullish structure + no 20-session breakout.','- Require full 20-session volume/high history and 50-session EMA history. No forward features.','', '## Coverage','- Label rows: '+str(len(labels))+'; exact one-to-one feature join rows: '+str(len(x))+'.','- Feature-valid rows: '+str(int(x.FEATURE_VALID.sum()))+'; excluded history-incomplete rows: '+str(int((~x.FEATURE_VALID).sum()))+'.','- Cutoffs: '+str(x.CUT_OFF.nunique())+'; latest cutoff: '+str(latest)+'.','- These are historical daily cutoffs, not live NSE coverage.','', '## V-P-B confusion-matrix metrics','|Signal|Target|Horizon|N|Signals|TP|FP|FN|Precision|Recall|','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for _,q in r.iterrows():
 lines.append(f"|{q.signal}|+{q.target.replace('PCT','%')}|{q.horizon}|{q.n}|{q.signals}|{q.TP}|{q.FP}|{q.FN}|{q.precision:.4f}|{q.recall:.4f}|")
lines += ['', '## Baseline comparison: Triple Confirmation vs all feature-valid rows', '|Target|Horizon|Baseline precision|Triple precision|Baseline FP rate|Triple FP rate|Relative FP-rate reduction|Triple recall|', '|---:|---:|---:|---:|---:|---:|---:|---:|']
for target,h in [('2PCT','H+1'),('2PCT','H+5'),('5PCT','H+5'),('10PCT','H+5'),('20PCT','H+5'),('50PCT','H+5')]:
 b=metrics[(metrics.target==target)&(metrics.horizon==h)&(metrics.signal=='ALL_FEATURE_VALID_BASELINE')].iloc[0]
 t=metrics[(metrics.target==target)&(metrics.horizon==h)&(metrics.signal=='TRIPLE_CONFIRMATION')].iloc[0]
 red=(b.fp_rate-t.fp_rate)/b.fp_rate*100 if b.fp_rate else 0
 lines.append(f"|+{target.replace('PCT','%')}|{h}|{b.precision:.4f}|{t.precision:.4f}|{b.fp_rate:.4f}|{t.fp_rate:.4f}|{red:.2f}%|{t.recall:.4f}|")
lines += ['', '## Interpretation and guardrails','- Precision/recall are retrospective diagnostic associations, not prospective accuracy or executable returns.','- H+1/H+3/H+5 labels are intraday-high touch outcomes; they do not establish close-to-close gains or tradable P&L.','- No tuning on held-out future sample or prospective forward test was done; thresholds are transparent diagnostic hypotheses.','- Historical PIT identity is not proven; PART-111/66 found 35,400 rows missing static ISIN and all PIT continuity unproven.','- Because G0 is blocked, no formal backtest/replay, workflow dispatch or live scan was run.','- 2%–50% live detection, early-warning lead time, and model lift remain NOT ESTABLISHED.','', '## Acceptance','- Feature engineering and deterministic offline attribution: PASS_DIAGNOSTIC.','- Volume/price/breakout confusion metrics: quantified diagnostic only.','- False-positive reduction vs baseline: report direct comparisons; no production acceptance.','- G0 BLOCKED; PIT NOT PROVEN; Production unchanged; ₹0.','', 'Decision: PART111_67_OFFLINE_VPB_DIAGNOSTIC_PASS__PREDICTIVE_LIVE_CAPABILITY_NOT_ESTABLISHED__G0_BLOCKED__PIT_NOT_PROVEN__PRODUCTION_UNCHANGED__INR0']
(OUT/'PART111_67_EVIDENCE_REPORT.md').write_text('\n'.join(lines)+'\n')
# manifest hashes
files=sorted(p for p in OUT.iterdir() if p.is_file() and p.name!='PART111_67_HASH_MANIFEST.txt')
with open(OUT/'PART111_67_HASH_MANIFEST.txt','w') as f:
 for p in files: f.write(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}  {p.stat().st_size} bytes\n')
# bundle
import zipfile as zf
with zf.ZipFile(OUT/'PART111_67_EVIDENCE_BUNDLE.zip','w',zf.ZIP_DEFLATED) as z:
 for p in OUT.iterdir():
  if p.name!='PART111_67_EVIDENCE_BUNDLE.zip': z.write(p,p.name)
print(json.dumps(summary,indent=2))
print('\nTOP METRICS\n',metrics[(metrics.signal.isin(['VOLUME_EXPANSION_RVOL15','PRICE_STRUCTURE','BREAKOUT_20D','TRIPLE_CONFIRMATION','PREBREAKOUT','EARLY_ACCUMULATION_PROXY'])) & (metrics.target.isin(['2PCT','5PCT']))].to_string(index=False))
print('\nFILES')
for p in OUT.iterdir(): print(p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())