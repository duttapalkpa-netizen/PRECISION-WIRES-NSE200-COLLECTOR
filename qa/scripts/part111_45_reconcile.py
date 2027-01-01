#!/usr/bin/env python3
"""Reproduce PART-111/45 denominator-sensitivity arithmetic from published PART-111/40 and PART-111/44 counts."""
import csv
from io import StringIO

SOURCE = """target,horizon,valid,positives,selected,tp,fp,fn,tn,excluded_positive
2,H+1,259174,104700,3000,1943,1057,102757,153417,144
3,H+1,259174,62153,3000,1491,1509,60662,195512,105
5,H+1,259174,23307,3000,693,2307,22614,233560,48
2,H+3,259326,182902,3000,2935,65,179967,76359,250
3,H+3,259326,129736,3000,2867,133,126869,129457,202
5,H+3,259326,59571,3000,2523,477,57048,199278,114
2,H+5,259326,208439,3000,2974,26,205465,50861,282
3,H+5,259326,166015,3000,2951,49,163064,93262,246
5,H+5,259326,94767,3000,2817,183,91950,164376,167
"""
for r in csv.DictReader(StringIO(SOURCE)):
    ex_pos = int(r["excluded_positive"])
    ex_neg = 332 - ex_pos
    tp, fp = int(r["tp"]), int(r["fp"])
    fn2 = int(r["fn"]) - ex_pos
    tn2 = int(r["tn"]) - ex_neg
    p = tp / (tp + fp)
    r0 = tp / (tp + int(r["fn"]))
    r1 = tp / (tp + fn2)
    assert tp + fp == 3000
    assert fn2 >= 0 and tn2 >= 0
    print(r["target"], r["horizon"], "TP", tp, "FP", fp,
          "FN", fn2, "TN", tn2,
          "precision_pct", round(100*p, 6),
          "recall_before_pct", round(100*r0, 6),
          "recall_sensitivity_pct", round(100*r1, 6),
          "delta_pp", round(100*(r1-r0), 6))