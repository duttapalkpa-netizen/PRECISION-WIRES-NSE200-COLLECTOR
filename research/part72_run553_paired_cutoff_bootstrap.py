#!/usr/bin/env python3
"""Part-72 paired cutoff / moving-block bootstrap for immutable Run #553.
Raw CSV strings + Decimal threshold comparison. Shadow analysis only.
"""
import argparse, zipfile, hashlib, json
from decimal import Decimal
from pathlib import Path
import numpy as np
import pandas as pd
SPEC=[('H1',2,'FUT1_HIGH_PCT'),('H1',5,'FUT1_HIGH_PCT'),('H3',10,'FUT3_HIGH_PCT'),('H3',20,'FUT3_HIGH_PCT'),('H5',20,'FUT5_HIGH_PCT')]
def run(zip_path,out_dir,reps=30000):
 out=Path(out_dir); out.mkdir(parents=True,exist_ok=True); z=zipfile.ZipFile(zip_path)
 raw=pd.read_csv(z.open('outputs/backtest/walk_forward_universe_probabilities.csv'),dtype=str,keep_default_na=False)
 pred=pd.read_csv(z.open('outputs/backtest/walk_forward_predictions.csv'),dtype=str,keep_default_na=False)
 assert len(raw)==259326 and len(pred)==3000 and raw.CUT_OFF.nunique()==100
 assert raw[['CUT_OFF','SYMBOL']].duplicated().sum()==0 and pred[['CUT_OFF','SYMBOL']].duplicated().sum()==0
 raw['RANK']=pd.to_numeric(raw.RANKING_SCORE,errors='coerce').groupby(raw.CUT_OFF).rank(method='min',ascending=False).astype('Int64')
 selected=set(zip(pred.CUT_OFF,pred.SYMBOL))
 for n,expected in [(30,3000),(50,5000),(100,10000)]:
  keys=set(zip(raw.loc[raw.RANK<=n,'CUT_OFF'],raw.loc[raw.RANK<=n,'SYMBOL']))
  assert len(keys)==expected
  assert all(v==n for v in raw.loc[raw.RANK<=n].groupby('CUT_OFF').size().values)\n  if n==30: assert keys==selected
 rows=[]
 for hz,t,col in SPEC:
  valid=raw[col].ne(''); win=pd.Series(False,index=raw.index)
  win.loc[valid]=raw.loc[valid,col].map(lambda s:Decimal(s)>=Decimal(t))
  tmp=raw.loc[valid,['CUT_OFF','SYMBOL','RANK']].copy(); tmp['WIN']=win.loc[valid].astype(int).values
  for cutoff,g in tmp.groupby('CUT_OFF',sort=True):
   w=int(g.WIN.sum())
   for band,lo,hi in [('TOP30',0,30),('TOP50',0,50),('TOP100',0,100),('INC31_50',30,50),('INC51_100',50,100)]:
    mask=(g.RANK.notna()&(g.RANK>lo)&(g.RANK<=hi)) if band.startswith('INC') else (g.RANK.notna()&(g.RANK<=hi))
    sel=g.loc[mask]; h=int(sel.WIN.sum()); n=len(sel)
    rows.append({'horizon':hz,'target_pct':t,'cutoff':cutoff,'band':band,'n':n,'hits':h,'winners':w,'precision':h/n if n else None,'recall':h/w if w else None})
 per=pd.DataFrame(rows); assert len(per)==2500 and per.cutoff.nunique()==100
 per.to_csv(out/'part72_per_cutoff.csv',index=False)
 B=int(reps); results=[]; bands=[]
 def ix(block,seed):
  rg=np.random.default_rng(seed); nb=int(np.ceil(100/block)); st=rg.integers(0,100,size=(B,nb))
  return ((st[:,:,None]+np.arange(block)[None,None,:])%100).reshape(B,-1)[:,:100]
 def ci(x): return [float(np.quantile(x,.025)),float(np.quantile(x,.975))]
 for hz,t,col in SPEC:
  d=per[(per.horizon==hz)&(per.target_pct==t)]; p=d.pivot(index='cutoff',columns='band',values=['n','hits','winners']).sort_index()
  n30=p['n']['TOP30'].to_numpy(float); h30=p['hits']['TOP30'].to_numpy(float); w=p['winners']['TOP30'].to_numpy(float)
  for band in ['TOP50','TOP100']:
   nn=p['n'][band].to_numpy(float); hh=p['hits'][band].to_numpy(float); assert np.allclose(w,p['winners'][band].to_numpy(float))
   pn=hh.sum()/nn.sum(); p30=h30.sum()/n30.sum(); rn=hh.sum()/w.sum(); r30=h30.sum()/w.sum(); incn=nn-n30; inch=hh-h30
   def deltas(ind):
    return hh[ind].sum(axis=1)/nn[ind].sum(axis=1)-h30[ind].sum(axis=1)/n30[ind].sum(axis=1), hh[ind].sum(axis=1)/w[ind].sum(axis=1)-h30[ind].sum(axis=1)/w[ind].sum(axis=1)
   d5,r5=deltas(ix(5,7219+t+(1 if hz=='H1' else 2 if hz=='H3' else 3)+(0 if band=='TOP50' else 100)))
   d10,r10=deltas(ix(10,17219+t+(1 if hz=='H1' else 2 if hz=='H3' else 3)+(0 if band=='TOP50' else 100)))
   ib=ix(5,9300+t+(1 if hz=='H1' else 2 if hz=='H3' else 3)+50)
   results.append({'horizon':hz,'target_pct':t,'comparison':band,'top30_precision':p30,'expanded_precision':pn,'delta_precision_pp':(pn-p30)*100,'block5_delta_precision_ci_pp':[v*100 for v in ci(d5)],'block10_delta_precision_ci_pp':[v*100 for v in ci(d10)],'top30_recall':r30,'expanded_recall':rn,'delta_recall_pp':(rn-r30)*100,'block5_delta_recall_ci_pp':[v*100 for v in ci(r5)],'block10_delta_recall_ci_pp':[v*100 for v in ci(r10)],'incremental_rows':int(incn.sum()),'incremental_hits':int(inch.sum()),'incremental_precision':float(inch.sum()/incn.sum()),'cutoffs_with_incremental_hit':int((inch>0).sum()),'cutoffs':100})
  for band in ['INC31_50','INC51_100']:
   g=d[d.band==band]; ns=g.n.to_numpy(float); hs=g.hits.to_numpy(float); bl=5 if band=='INC31_50' else 10
   ind=ix(bl,9300+t+(1 if hz=='H1' else 2 if hz=='H3' else 3)+bl*10); rr=hs[ind].sum(axis=1)/ns[ind].sum(axis=1)
   bands.append({'horizon':hz,'target_pct':t,'rank_band':band,'rows':int(ns.sum()),'hits':int(hs.sum()),'precision':float(hs.sum()/ns.sum()),'precision_block_ci':ci(rr),'cutoffs_with_hit':int((hs>0).sum()),'cutoffs_with_rows':int((ns>0).sum())})
 (out/'part72_paired_bootstrap.json').write_text(json.dumps(results,indent=2)); (out/'part72_rank_band_summary.json').write_text(json.dumps(bands,indent=2))
 pd.DataFrame(results).to_csv(out/'part72_paired_bootstrap_summary.csv',index=False); pd.DataFrame(bands).to_csv(out/'part72_rank_band_summary.csv',index=False)
 return {'source_zip_sha256':hashlib.sha256(Path(zip_path).read_bytes()).hexdigest(),'universe_rows':len(raw),'predictions':len(pred),'cutoffs':100,'bootstrap_reps':B,'paired_comparisons':len(results),'rank_bands':len(bands)}
if __name__=='__main__':
 ap=argparse.ArgumentParser(); ap.add_argument('zip'); ap.add_argument('--out-dir',default='part72-output'); ap.add_argument('--reps',type=int,default=30000); a=ap.parse_args(); print(json.dumps(run(a.zip,a.out_dir,a.reps),indent=2))
