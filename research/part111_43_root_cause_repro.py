#!/usr/bin/env python3
"""Reproduce PART-111/43 feature-window mismatch from retained Run #553 ZIP.
Uses only Python standard library; no score imputation or production imports.
"""
import csv, zipfile, sys
from collections import defaultdict, Counter
z=zipfile.ZipFile(sys.argv[1])
by_symbol=defaultdict(list)
with z.open('data/processed/nse_eq_200_sessions.csv') as f:
    for r in csv.DictReader((x.decode('utf-8') for x in f)):
        by_symbol[r['SYMBOL']].append(r['DATE'])
# Independently derive each symbol's within-series observation depth after date sort.
depth_by_key={}
for symbol, dates in by_symbol.items():
    for depth, date in enumerate(sorted(dates), start=1):
        depth_by_key[(date, symbol)] = depth
with z.open('outputs/backtest/walk_forward_universe_probabilities.csv') as f:
    universe=list(csv.DictReader((x.decode('utf-8') for x in f)))
score_null=[r for r in universe if not r['RANKING_SCORE'].strip()]
depths=Counter(); cutoffs=set(); unmatched=0
for r in score_null:
    d=depth_by_key.get((r['CUT_OFF'],r['SYMBOL']))
    if d is None:
        unmatched += 1
        continue
    depths[d] += 1
    cutoffs.add(r['CUT_OFF'])
# pct_change(20) compares current close to close 20 observations earlier: 21 rows required.
assert len(score_null)==332 and unmatched==0
assert depths==Counter({20:332}) and len(cutoffs)==82
print({'score_null_rows':len(score_null),'exact_key_matches':len(score_null)-unmatched,
       'history_depth_distribution':dict(depths),'affected_cutoffs':len(cutoffs),
       'pct_change_20_required_observations':21,
       'feature_implication':'RET20 unavailable at depth 20; RS20 and ACCEL inherit missingness'})
