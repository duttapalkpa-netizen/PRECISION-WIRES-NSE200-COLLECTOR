# PRECISION-WIRES V11.3 — Part-63 all-target numeric parser sweep

Date: 21-Dec-2026 (Asia/Kolkata)
Status: PASS — parser impact isolated to T20_H5; T5_H1 and T10_H3 unchanged.

## Scope
Reused immutable Run #553 / artifact #17138800063 and the Part-62 parser methodology. No new workflow, NSE acquisition, dataset rebuild, production edit, Engine A–E/CORE-672 rebuild or spend.

## Full target sweep

| Population | Target | Default parser | Round-trip / exact decimal | Default false positives |
|---|---|---:|---:|---:|
| eligible | T5_H1 | 23,307 | 23,307 | 0 |
| eligible | T10_H3 | 10,209 | 10,209 | 0 |
| eligible | T20_H5 | 2,187 | 2,083 | 104 |
| selected | T5_H1 | 693 | 693 | 0 |
| selected | T10_H3 | 1,265 | 1,265 | 0 |
| selected | T20_H5 | 568 | 563 | 5 |

## Finding
- T5_H1: no default-vs-round-trip or exact-decimal classification changes in either population.
- T10_H3: no default-vs-round-trip or exact-decimal classification changes in either population.
- T20_H5: the previously confirmed 104 eligible-universe and 5 selected rows are the only parser-dependent flips. All are stored as 19.999999999999996 and are below the 20% threshold.
- Therefore Part-58 T5_H1/T10_H3/T20_H5 eligible positive counts 23,307 / 10,209 / 2,083 and selected TP counts 693 / 1,265 / 563 remain the correct exact-decimal counts for this immutable artifact. This does not validate V11.4 or resolve independent PIT/session-spine/permission blockers.

Decision: PART63_ALL_TARGET_PARSER_SWEEP_PASS__T5_H1_AND_T10_H3_UNCHANGED__T20_H5_ONLY_104_AND_5_FLOAT_PARSER_FALSE_POSITIVES__NO_METRIC_PROMOTION.

QA JSON SHA-256: a44cd2894588eabec47a783157229caa13e37980ff07209ec5ba5df67a52858b
