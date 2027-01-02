import zipfile, pandas as pd, numpy as np, hashlib, json
P='/mnt/data/RUN553_READONLY.zip'; z=zipfile.ZipFile(P)
panel=pd.read_csv(z.open('data/processed/nse_eq_200_sessions.csv'),parse_dates=['DATE'])
u=pd.read_csv(z.open('outputs/backtest/walk_forward_universe_probabilities.csv'),parse_dates=['CUT_OFF'],dtype={'SYMBOL':str})
panel=panel.sort_values(['SYMBOL','DATE']).copy(); g=panel.groupby('SYMBOL',sort=False)
for h in [1,3,5]:
 fut=g['HIGH_PRICE'].transform(lambda s:s.shift(-1).rolling(h,min_periods=1).max())
 panel[f'SRC_FUT{h}']=(fut/panel['CLOSE_PRICE']-1)*100
src=panel[['DATE','SYMBOL','CLOSE_PRICE','SRC_FUT1','SRC_FUT3','SRC_FUT5']].rename(columns={'DATE':'CUT_OFF','CLOSE_PRICE':'BASE_CLOSE'})
d=u.merge(src,on=['CUT_OFF','SYMBOL'],how='left',validate='one_to_one')
# Global calendar future highs, vectorized pivot lookup
wide=panel.pivot(index='DATE',columns='SYMBOL',values='HIGH_PRICE').sort_index()
dates=wide.index.to_numpy(); datepos={pd.Timestamp(v):i for i,v in enumerate(dates)}
for h in [1,3,5]:
 vals=np.full(len(d),np.nan); mature=np.zeros(len(d),dtype=bool)
 for dt,idxs in d.groupby('CUT_OFF',sort=False).groups.items():
  ix=datepos.get(pd.Timestamp(dt))
  if ix is None or ix+h>=len(dates): continue
  syms=d.loc[idxs,'SYMBOL'].to_numpy(); future=wide.iloc[ix+1:ix+h+1].reindex(columns=syms)
  arr=future.to_numpy(dtype=float); ok=np.isfinite(arr).all(axis=0)
  base=d.loc[idxs,'BASE_CLOSE'].to_numpy(dtype=float)
  vals[np.asarray(list(idxs))[ok]]=(np.max(arr[:,ok],axis=0)/base[ok]-1)*100
  mature[np.asarray(list(idxs))[ok]]=True
 d[f'CORR_FUT{h}']=vals;d[f'MATURE{h}']=mature
res=[]
for h in [1,3,5]:
 s=d[f'FUT{h}_HIGH_PCT']; c=d[f'CORR_FUT{h}']; valid=s.notna()&c.notna()
 for t in [2,3,5,10,20,50]:
  a=s[valid]>=t;b=c[valid]>=t
  res.append({'horizon':f'H+{h}','target_pct':t,'matched_n':int(valid.sum()),'stored_hits':int(a.sum()),'corrected_hits':int(b.sum()),'disagreements':int((a!=b).sum()),'stored_only':int((a&~b).sum()),'corrected_only':int((~a&b).sum()),'exact_value_equal_n':int(np.isclose(s[valid],c[valid],rtol=0,atol=1e-10).sum())})
out=pd.DataFrame(res);out.to_csv('/mnt/data/PART111_64_LABEL_RECONCILIATION.csv',index=False)
qa={'part':'PART-111/64','source_zip_sha256':hashlib.sha256(open(P,'rb').read()).hexdigest(),'source_rows':len(panel),'universe_rows':len(u),'global_sessions':len(dates),'duplicate_panel_symbol_date':int(panel.duplicated(['SYMBOL','DATE']).sum()),'duplicate_universe_cutoff_symbol':int(u.duplicated(['CUT_OFF','SYMBOL']).sum()),'method':'Reproduced pipeline future_outcomes: group by SYMBOL; shift(-1).rolling(h,min_periods=1).max(). Compared with next h global archive calendar sessions T+1..T+h; every symbol-session row required, no imputation.','results':res,'interpretation':'source formula is trailing rolling on shifted series; not forward T+1..T+h. Global-calendar corrected outcomes omit incomplete horizons. No model retraining or production edits.'}
open('/mnt/data/PART111_64_QA.json','w').write(json.dumps(qa,indent=2)+'\n')
print(out.to_string(index=False));print('panel dup',qa['duplicate_panel_symbol_date'],'universe dup',qa['duplicate_universe_cutoff_symbol'],'global dates',len(dates))