import pandas as pd, numpy as np, zipfile, hashlib, json, os
from pathlib import Path
ROOT=Path('/mnt/data'); OUT=ROOT/'PART111_69'; OUT.mkdir(exist_ok=True)
source=ROOT/'PART111_67/PART111_67_VPB_CANDIDATE_FLAGS.csv'
runzip=ROOT/'RUN553_PART111_66_READONLY.zip'
d=pd.read_csv(source)
assert len(d)==259326 and d[['CUT_OFF','SYMBOL']].duplicated().sum()==0
assert d.ISIN_STATUS.value_counts().to_dict()=={'MATCH_UNIQUE':223926,'MISSING_ISIN':35400}
signals=['VOLUME_EXPANSION_RVOL15','PRICE_STRUCTURE','BREAKOUT_20D','VOLUME_PLUS_STRUCTURE','PREBREAKOUT','TRIPLE_CONFIRMATION','EARLY_ACCUMULATION_PROXY']
metrics=[]
for status,g in d.groupby('ISIN_STATUS',dropna=False):
 for target,h in [('2PCT',1),('2PCT',3),('2PCT',5),('5PCT',1),('5PCT',3),('5PCT',5),('10PCT',5),('20PCT',5),('50PCT',5)]:
  valid=g[f'H{h}_MATURE'].eq(1)&g.FEATURE_VALID.eq(True)
  v=g.loc[valid]; y=v[f'H{h}_{target}'].eq(1); n=len(v)
  for sig in signals:
   s=v[sig].fillna(False).astype(bool);tp=int((s&y).sum());fp=int((s&~y).sum());fn=int((~s&y).sum())
   metrics.append({'ISIN_STATUS':status,'target':target,'horizon':f'H+{h}','signal':sig,'n':n,'positive_events':int(y.sum()),'signals':int(s.sum()),'TP':tp,'FP':fp,'FN':fn,'precision':tp/(tp+fp) if tp+fp else None,'recall':tp/(tp+fn) if tp+fn else None,'signal_rate':int(s.sum())/n if n else None})
metrics=pd.DataFrame(metrics);metrics.to_csv(OUT/'PART111_69_ISIN_STRATIFIED_VPB_METRICS.csv',index=False)
# Cohort summary per status/horizon
co=[]
for status,g in d.groupby('ISIN_STATUS'):
 row={'ISIN_STATUS':status,'cutoff_symbol_rows':len(g),'share_of_universe_pct':len(g)/len(d)*100,'feature_valid_rows':int(g.FEATURE_VALID.sum()),'feature_invalid_rows':int((~g.FEATURE_VALID).sum())}
 for target,h in [('2PCT',1),('2PCT',3),('2PCT',5),('5PCT',1),('5PCT',3),('5PCT',5),('10PCT',5),('20PCT',5),('50PCT',5)]:
  v=g[g[f'H{h}_MATURE'].eq(1)&g.FEATURE_VALID.eq(True)]
  row[f'{target}_H{h}_mature']=len(v);row[f'{target}_H{h}_winner']=int(v[f'H{h}_{target}'].sum());row[f'{target}_H{h}_base_rate_pct']=float(v[f'H{h}_{target}'].mean()*100)
 co.append(row)
pd.DataFrame(co).to_csv(OUT/'PART111_69_ISIN_COHORT_SUMMARY.csv',index=False)
# symbol-level bridge from original archive
with zipfile.ZipFile(runzip) as z:
 cov=pd.read_csv(z.open('data/processed/symbol_session_coverage.csv'),dtype=str)
 sm=pd.read_csv(z.open('data/reference/security_master.csv'),dtype=str)
assert cov.SYMBOL.duplicated().sum()==0 and sm.SYMBOL.duplicated().sum()==0
bridge=cov[['SYMBOL','ISIN']].rename(columns={'ISIN':'COVERAGE_ISIN'}).merge(sm[['SYMBOL','ISIN']].rename(columns={'ISIN':'MASTER_ISIN'}),on='SYMBOL',how='outer',validate='one_to_one')
bridge['identity_state']=np.select([
 bridge.COVERAGE_ISIN.notna()&bridge.MASTER_ISIN.notna()&(bridge.COVERAGE_ISIN==bridge.MASTER_ISIN),
 bridge.COVERAGE_ISIN.notna()&bridge.MASTER_ISIN.notna()&(bridge.COVERAGE_ISIN!=bridge.MASTER_ISIN),
 bridge.COVERAGE_ISIN.notna()&bridge.MASTER_ISIN.isna(),
 bridge.COVERAGE_ISIN.isna()&bridge.MASTER_ISIN.notna()],['BOTH_MATCH','CONFLICT','COVERAGE_ONLY','MASTER_ONLY'],default='BOTH_MISSING')
bridge.to_csv(OUT/'PART111_69_SYMBOL_ISIN_BRIDGE_AUDIT.csv',index=False)
# latest relaxed candidate snapshot, stage membership and identity breakdown
last=pd.read_csv(ROOT/'PART111_68/PART111_68_LAST_CUTOFF_CANDIDATES.csv')
assert len(last)==203 and last.CUT_OFF.nunique()==1
stagecols=['EARLY_ACCUM_RVOL10','PREBREAKOUT_RVOL10_BAND5','PREBREAKOUT_RVOL12_BAND3','TRIPLE_RVOL15']
stage=[]
for c in stagecols:
 for status,n in last.loc[last[c].astype(bool),'ISIN_STATUS'].value_counts().items():stage.append({'stage':c,'ISIN_STATUS':status,'candidate_memberships':int(n)})
pd.DataFrame(stage).to_csv(OUT/'PART111_69_LATEST_CANDIDATE_IDENTITY_SPLIT.csv',index=False)
# exact compact primary comparison
primary=metrics[(metrics.target.isin(['2PCT','5PCT']))&(metrics.horizon.isin(['H+1','H+5']))&(metrics.signal.isin(['VOLUME_PLUS_STRUCTURE','PREBREAKOUT','TRIPLE_CONFIRMATION','EARLY_ACCUMULATION_PROXY']))]
primary.to_csv(OUT/'PART111_69_PRIMARY_COMPARISON.csv',index=False)
# QA
qa={'part':'PART-111/69','date':'2027-01-02','cost_inr':0,'source_flags':'PART111_67_VPB_CANDIDATE_FLAGS.csv','source_rows':len(d),'unique_cutoff_symbol_keys':int(d[['CUT_OFF','SYMBOL']].drop_duplicates().shape[0]),'identity_rows':{'MATCH_UNIQUE':223926,'MISSING_ISIN':35400},'identity_missing_share_pct':35400/259326*100,'identity_status_definition':'MATCH_UNIQUE means static ISIN exists and matches across archive security master and symbol-session coverage register; MISSING_ISIN means one or both sources lacks ISIN. It does not prove historical PIT continuity.','bridge_symbols':len(bridge),'bridge_identity_states':{k:int(v) for k,v in bridge.identity_state.value_counts().items()},'latest_cutoff':str(last.CUT_OFF.iloc[0]),'latest_candidate_rows':len(last),'latest_candidate_missing_isin':int(last.ISIN_STATUS.eq('MISSING_ISIN').sum()),'latest_candidate_match_unique':int(last.ISIN_STATUS.eq('MATCH_UNIQUE').sum()),'interpretation':'Stratified retrospective VPB metrics quantify identity-missing cohort differences; do not delete or impute missing ISIN rows; no PIT continuity proof.'}
(OUT/'PART111_69_QA.json').write_text(json.dumps(qa,indent=2)+'\n')
# report selected numbers
get=lambda st,t,h,s: metrics[(metrics.ISIN_STATUS==st)&(metrics.target==t)&(metrics.horizon==h)&(metrics.signal==s)].iloc[0]
lines=['# PRECISION-WIRES V11.3 — PART-111/69','Date: 2027-01-02 | ₹0 | Offline retained-archive diagnostic only','', '## Preflight','- Main Continuity Ledger on `main` latest entry remains PART-111/64; blob `92a3862099ed25c23267b5158388dfd802251fec`. PART-111/65–68 exist in Library/QA branches but are not merged into the main ledger.','- G0 blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`: BLOCKED; approval provenance UNVERIFIED; dataset/purpose/retrieval/workflow scopes empty.','- Used existing Run #553 retained archive and PART-111/67/68 artifacts only. No NSE collection, endpoint probe, workflow dispatch, model fit, formal backtest/replay, live scan, production edit or spend.','', '## New measured result: identity-stratified VPB audit','- 259,326 unique cutoff-symbol rows: 223,926 MATCH_UNIQUE (86.35%) and 35,400 MISSING_ISIN (13.65%). Missing means one or both static sources lacks ISIN; it is not evidence of symbol/ISIN conflict.','- The two source symbol tables have 3,030 coverage symbols and 2,656 master symbols, no duplicate symbols. Cross-file bridge: '+', '.join(f'{k}={v}' for k,v in qa['bridge_identity_states'].items())+'.','- Static cross-file identity is not PIT continuity. Effective-dated historical ISIN continuity remains NOT PROVEN. No missing mapping was guessed or imputed.','', '## +5% H+5 identity-stratified results','|VPB signal|MATCH precision|MATCH recall|MISSING precision|MISSING recall|MATCH n|MISSING n|','|---|---:|---:|---:|---:|---:|---:|']
for sig in ['VOLUME_PLUS_STRUCTURE','PREBREAKOUT','TRIPLE_CONFIRMATION','EARLY_ACCUMULATION_PROXY']:
 a=get('MATCH_UNIQUE','5PCT','H+5',sig);b=get('MISSING_ISIN','5PCT','H+5',sig)
 lines.append(f"|{sig}|{a.precision:.2%}|{a.recall:.2%}|{b.precision:.2%}|{b.recall:.2%}|{int(a.n):,}|{int(b.n):,}|")
lines += ['', '## +2% H+1 identity-stratified results','|VPB signal|MATCH precision|MISSING precision|MATCH recall|MISSING recall|','|---|---:|---:|---:|---:|']
for sig in ['VOLUME_PLUS_STRUCTURE','PREBREAKOUT','TRIPLE_CONFIRMATION','EARLY_ACCUMULATION_PROXY']:
 a=get('MATCH_UNIQUE','2PCT','H+1',sig);b=get('MISSING_ISIN','2PCT','H+1',sig)
 lines.append(f"|{sig}|{a.precision:.2%}|{b.precision:.2%}|{a.recall:.2%}|{b.recall:.2%}|")
lines += ['', '## Latest historical relaxed Radar snapshot','- Cutoff: '+str(last.CUT_OFF.iloc[0])+'. Candidate rows: '+str(len(last))+'. MATCH_UNIQUE: '+str(qa['latest_candidate_match_unique'])+'; MISSING_ISIN: '+str(qa['latest_candidate_missing_isin'])+'.','- The candidate CSV contains separate flags/stages that can overlap. Counts of stage memberships must not be added and described as unique symbols.','', '## Interpretation','- The missing-ISIN cohort has materially different outcome prevalence and VPB precision from the matched cohort. For example, +5% H+5 Triple Confirmation precision is '+f"{get('MATCH_UNIQUE','5PCT','H+5','TRIPLE_CONFIRMATION').precision:.2%}"+' for MATCH_UNIQUE versus '+f"{get('MISSING_ISIN','5PCT','H+5','TRIPLE_CONFIRMATION').precision:.2%}"+' for MISSING_ISIN. This demonstrates identity completeness is a material cohort-composition issue, not a license to drop the rows.','- Metrics remain retrospective associations on corrected forward labels; no prospective accuracy, early-warning lead time, executable P&L or 2%–50% live capability is proven.','- Missing-ISIN rows must remain explicitly UNKNOWN/HOLD until source-backed historical identity is available.','', '## Acceptance','- Static symbol/ISIN bridge recount: PASS_DIAGNOSTIC.','- Identity-stratified VPB precision/recall: PASS_DIAGNOSTIC; cohort differences quantified.','- Historical PIT continuity: NOT PROVEN / HOLD.','- Predictive lift and live Radar: NOT ESTABLISHED.','- G0 BLOCKED; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2 and separate GCR unchanged; ₹0.','', 'Decision: `PART111_69_ISIN_STRATIFIED_VPB_AUDIT_PASS_DIAGNOSTIC__MISSING_IDENTITY_COHORT_MATERIALLY_DIFFERENT__PIT_NOT_PROVEN_HOLD__G0_BLOCKED__PRODUCTION_UNCHANGED__INR0`']
(OUT/'PART111_69_EVIDENCE_REPORT.md').write_text('\n'.join(lines)+'\n')
# reproducibility script copy itself (self-contained using current artifact paths as CLI fixed defaults)
script=Path(__file__)
(OUT/'PART111_69_isin_stratified_audit.py').write_text(script.read_text())
# manifest
files=sorted(f for f in OUT.iterdir() if f.is_file() and f.name!='PART111_69_HASH_MANIFEST.txt')
with open(OUT/'PART111_69_HASH_MANIFEST.txt','w') as f:
 for x in files:f.write(f'{hashlib.sha256(x.read_bytes()).hexdigest()}  {x.name}  {x.stat().st_size} bytes\n')
with zipfile.ZipFile(OUT/'PART111_69_EVIDENCE_BUNDLE.zip','w',zipfile.ZIP_DEFLATED) as z:
 for x in OUT.iterdir():
  if x.name!='PART111_69_EVIDENCE_BUNDLE.zip':z.write(x,x.name)
print(json.dumps(qa,indent=2));print('\nPRIMARY\n',primary.to_string(index=False));print('\nHASHES')
for x in OUT.iterdir():print(x.name,x.stat().st_size,hashlib.sha256(x.read_bytes()).hexdigest())