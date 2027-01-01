#!/usr/bin/env python3
import argparse, hashlib
import pandas as pd
p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--out',required=True); a=p.parse_args()
d=pd.read_csv(a.input,parse_dates=['cutoff'])
base=d[d.rule=='V15'][['target_pct','horizon','cutoff','positives','n']].copy(); base['base_rate']=base.positives/base.n
rows=[]
for (t,h),b in base.groupby(['target_pct','horizon']):
 b=b.sort_values('base_rate').copy(); b['regime']=pd.qcut(b.base_rate,4,labels=['LOW','MID_LOW','MID_HIGH','HIGH'],duplicates='drop')
 for reg,dates in b.groupby('regime',observed=True):
  ds=set(dates.cutoff)
  for rule in sorted(d.rule.unique()):
   s=d[(d.target_pct==t)&(d.horizon==h)&(d.rule==rule)&d.cutoff.isin(ds)]
   TP,FP,FN,TN=[int(s[c].sum()) for c in ['TP','FP','FN','TN']]
   precision=TP/(TP+FP) if TP+FP else 0; recall=TP/(TP+FN) if TP+FN else 0
   total=TP+FP+FN+TN; basep=(TP+FN)/total if total else 0
   rows.append(dict(target_pct=t,horizon=h,base_rate_regime=reg,cutoffs=len(s),rule=rule,TP=TP,FP=FP,FN=FN,TN=TN,precision_pct=precision*100,recall_pct=recall*100,lift=precision/basep if basep else 0))
out=pd.DataFrame(rows).sort_values(['target_pct','horizon','base_rate_regime','rule'])
out.to_csv(a.out,index=False,float_format='%.8f')
print({'rows':len(out),'sha256':hashlib.sha256(open(a.out,'rb').read()).hexdigest()})