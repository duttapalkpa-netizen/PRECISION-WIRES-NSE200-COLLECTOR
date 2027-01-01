#!/usr/bin/env python3
"""Independent standard-library audit of retained Run #553 outputs.
No network, data collection, model fitting, or production imports.
"""
import csv, hashlib, json, os
from decimal import Decimal, InvalidOperation
from collections import Counter, defaultdict
BASE = os.environ.get("PW_RUN553_DIR", "/mnt/data/part111_40_run553")
UNIVERSE = os.path.join(BASE, "walk_forward_universe_probabilities.csv")
SELECTED = os.path.join(BASE, "walk_forward_predictions.csv")
PRIOR_METRICS = os.path.join(BASE, "PART111_40_FULL_UNIVERSE_2_3_5_METRICS.csv")

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()
def dec(value):
    if value is None or value == "": return None
    try: return Decimal(value)
    except InvalidOperation as exc: raise AssertionError(f"invalid decimal {value!r}") from exc
def read(path):
    with open(path,newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); return reader.fieldnames,list(reader)

uh,U=read(UNIVERSE); sh,S=read(SELECTED)
_, prior=read(PRIOR_METRICS)
key=lambda r:(r["CUT_OFF"],r["SYMBOL"])
ui={}
for r in U:
    k=key(r); assert k not in ui, f"duplicate universe key {k}"; ui[k]=r
si={}
for r in S:
    k=key(r); assert k not in si, f"duplicate selected key {k}"; si[k]=r
assert set(si)<=set(ui)
cutoffs=defaultdict(list)
for r in U: cutoffs[r["CUT_OFF"]].append(r)
selected_by_cutoff=defaultdict(set)
for r in S: selected_by_cutoff[r["CUT_OFF"]].add(r["SYMBOL"])
assert len(cutoffs)==100 and len(S)==3000
assert all(len(selected_by_cutoff[c])==30 for c in cutoffs)
# Check each selected row carries exactly the same stored outcome text as universe.
label_fields=["FUT1_HIGH_PCT","FUT3_HIGH_PCT","FUT5_HIGH_PCT"]
label_mismatches=[]
for k,r in si.items():
    for f in label_fields:
        if r[f] != ui[k][f]: label_mismatches.append((k,f,r[f],ui[k][f]))
assert not label_mismatches
# Independent confusion matrices using exact decimal text.
metrics=[]
for horizon,field in [(1,"FUT1_HIGH_PCT"),(3,"FUT3_HIGH_PCT"),(5,"FUT5_HIGH_PCT")]:
    values={k:dec(r[field]) for k,r in ui.items()}
    valid={k:v for k,v in values.items() if v is not None}
    for target in (Decimal("2"),Decimal("3"),Decimal("5")):
        positives={k for k,v in valid.items() if v>=target}
        tp=sum(1 for k in si if values[k] is not None and values[k]>=target)
        fp=len(si)-tp; fn=len(positives)-tp
        tn=len(valid)-len(positives)-fp
        assert tp+fp==len(si) and tp+fn==len(positives)
        assert tn+fp==len(valid)-len(positives)
        metrics.append({"target_pct":int(target),"horizon":f"H+{horizon}","universe_rows":len(U),"valid_labels":len(valid),"censored":len(U)-len(valid),"universe_positives":len(positives),"selected_rows":len(si),"TP":tp,"FP":fp,"FN_missed_winners":fn,"TN":tn,"precision_pct":round(tp/len(si)*100,6),"recall_pct":round(tp/len(positives)*100,6),"base_rate_pct":round(len(positives)/len(valid)*100,6)})
# Match prior PART-111/40 CSV integer counts exactly.
assert len(prior)==len(metrics)
for a,b in zip(metrics,prior):
    for f in ["target_pct","horizon","universe_rows","valid_labels","censored","universe_positives","selected_rows","TP","FP","FN_missed_winners","TN"]:
        assert str(a[f])==str(b[f]), (f,a[f],b[f])
# Exact Decimal vs binary float row-level classification, all nine target/horizon pairs.
parser_audit=[]
for horizon,field in [(1,"FUT1_HIGH_PCT"),(3,"FUT3_HIGH_PCT"),(5,"FUT5_HIGH_PCT")]:
    vals=[dec(r[field]) for r in U]
    for target in (Decimal("2"),Decimal("3"),Decimal("5")):
        mismatches=0; near=0
        for v in vals:
            if v is None: continue
            f=float(v)
            if abs(v-target)<Decimal("1e-12"): near+=1
            if (v>=target)!=(f>=float(target)): mismatches+=1
        parser_audit.append({"target_pct":int(target),"horizon":f"H+{horizon}","near_threshold_rows_abs_delta_lt_1e_12":near,"exact_decimal_vs_float_row_mismatches":mismatches})
        assert mismatches==0
# Quantify score-null cluster and its matured winner contribution.
score_null=[r for r in U if not r["RANKING_SCORE"]]
score_null_fields=["RECOVERY_SCORE","SEPARATION_SCORE","RARE20_SPECIALIST_SCORE","LATENT_WINNER_EVIDENCE"]
score_null_field_counts={f:sum(1 for r in score_null if not r[f]) for f in score_null_fields}
score_null_outcomes=[]
for horizon,field in [(1,"FUT1_HIGH_PCT"),(3,"FUT3_HIGH_PCT"),(5,"FUT5_HIGH_PCT")]:
    for target in (Decimal("2"),Decimal("3"),Decimal("5")):
        n=sum(1 for r in score_null if r[field] and dec(r[field])>=target)
        total_fn=next(x["FN_missed_winners"] for x in metrics if x["horizon"]==f"H+{horizon}" and x["target_pct"]==int(target))
        score_null_outcomes.append({"target_pct":int(target),"horizon":f"H+{horizon}","missing_score_rows":len(score_null),"matured_positive_rows_with_missing_score":n,"share_of_all_FN_pct":round(n/total_fn*100,6)})
# Verify selected set is exactly top 30 by RANKING_SCORE per cutoff (score desc, SYMBOL asc tie-break).
ranking=[]
for cutoff,rows in cutoffs.items():
    ordered=sorted(rows,key=lambda r:(dec(r["RANKING_SCORE"]) is None, -(dec(r["RANKING_SCORE"]) or Decimal("0")), r["SYMBOL"]))
    expected={r["SYMBOL"] for r in ordered[:30]}
    actual=selected_by_cutoff[cutoff]
    ranking.append({"cutoff":cutoff,"expected_top30":len(expected),"selected_rows":len(actual),"membership_matches":len(expected&actual)})
assert all(r["membership_matches"]==30 for r in ranking)
result={"part":"PART-111/41","date":"2027-01-01 Asia/Kolkata","method":"independent Python standard-library CSV + Decimal implementation; no production imports; no network","universe_rows":len(U),"selected_rows":len(S),"cutoffs":len(cutoffs),"cutoff_min":min(cutoffs),"cutoff_max":max(cutoffs),"duplicate_universe_keys":0,"duplicate_selected_keys":0,"selected_outside_universe":0,"selected_outcome_text_mismatches":0,"per_cutoff_selected_rows":{"30":100},"top30_by_RANKING_SCORE_membership_match_rows":sum(x["membership_matches"] for x in ranking),"top30_membership_total":3000,"ranking_score_top30_match_pct":100.0,"universe_missing_ranking_score_rows":sum(1 for r in U if not r["RANKING_SCORE"]),"selected_missing_ranking_score_rows":sum(1 for r in S if not r["RANKING_SCORE"]),"score_null_cluster_companion_field_missing_counts":score_null_field_counts,"score_null_cluster_matured_winners":score_null_outcomes,"metrics":metrics,"parser_boundary_audit":parser_audit,"prior_part40_integer_metrics_match":True,"limitations":["Retained V11.4 walk-forward diagnostic, not V11.3 Production Selector","underlying 200-label / 188-unique-session / 12 holiday-duplicate panel defect remains","PIT membership and per-session ISIN continuity remain unaccepted","G0 remains BLOCKED; no new collection or backtest"],"source_sha256":{os.path.basename(p):sha256(p) for p in [UNIVERSE,SELECTED,PRIOR_METRICS]}}
out=os.path.join(os.path.dirname(__file__),"PART111_41_INDEPENDENT_AUDIT_QA.json")
with open(out,"w",encoding="utf-8") as f: json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
print("QA_BYTES",os.path.getsize(out),"QA_SHA256",sha256(out))