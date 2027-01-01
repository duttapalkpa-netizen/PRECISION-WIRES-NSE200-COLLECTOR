#!/usr/bin/env python3
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parent
df=pd.read_csv(ROOT/'PART111_51_VOLUME_PRICE_BREAKOUT_METRICS.csv')
assert len(df)==54 and df.groupby(['target_pct','horizon']).size().eq(6).all()
for r in df.itertuples(index=False):
 n,pos=int(r.n),int(r.universe_winners); tp,fp,fn,tn=map(int,(r.TP,r.FP,r.FN,r.TN))
 assert tp+fp+fn+tn==n and tp+fn==pos and fp+tn==n-pos and tp+fp==int(r.feature_positive_rows)
 precision=100*tp/(tp+fp) if tp+fp else 0
 recall=100*tp/pos if pos else 0
 base=100*pos/n if n else 0
 lift=precision/base if base else 0
 assert abs(precision-r.precision_pct)<2e-5 and abs(recall-r.recall_pct)<2e-5 and abs(base-r.base_rate_pct)<2e-5 and abs(lift-r.lift)<2e-5
rows=[]
for (target,horizon),g in df.groupby(['target_pct','horizon'],sort=True):
 for r in g.itertuples(index=False):
  dom=[q.feature_rule for q in g.itertuples(index=False) if q.feature_rule!=r.feature_rule and q.precision_pct>=r.precision_pct and q.recall_pct>=r.recall_pct and (q.precision_pct>r.precision_pct or q.recall_pct>r.recall_pct)]
  rows.append(dict(target_pct=int(target),horizon=horizon,feature_rule=r.feature_rule,precision_pct=r.precision_pct,recall_pct=r.recall_pct,lift=r.lift,TP=int(r.TP),FP=int(r.FP),FN=int(r.FN),TN=int(r.TN),pareto_efficient=not bool(dom),dominated_by=';'.join(dom)))
out=pd.DataFrame(rows)
out.to_csv(ROOT/'PART111_58_PARETO_FRONTIER.csv',index=False,float_format='%.8f')
out[out.pareto_efficient].to_csv(ROOT/'PART111_58_PARETO_EFFICIENT_ONLY.csv',index=False,float_format='%.8f')
print(f"PASS: 54 rows; 54 identities; {int(out.pareto_efficient.sum())} efficient combinations")
