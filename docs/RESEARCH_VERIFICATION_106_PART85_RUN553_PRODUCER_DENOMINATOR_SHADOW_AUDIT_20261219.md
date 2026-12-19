# PRECISION-WIRES Research Verification 106 — Part-85
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: Exact-source-head shadow reproduction of the Run #553 original JSON denominator calculations. Research-only; no production modification.

## 1. Mandatory continuity preflight and reuse
- Re-read the main-branch Master Continuity Ledger through Part-84 and Part-84 report, QA and manifest.
- Re-read the exact Run #553 producer source at workflow head `bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd`, source blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`, including the metrics aggregation block (source lines 697–705).
- Reused Part-63 exact-Decimal sidecar and Part-84 real-artifact validator evidence. No repeated Engine A–E/CORE-672 work, no canonical panel rebuild, no new NSE collection, and no changes to the producer.
- Created isolated branch `audit/part85-run553-producer-shadow-audit` from main. No merge or workflow dispatch.

## 2. Shadow reproduction method
- Reused the original Run #553 artifact #17138800063 / run #50098090645. ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- The embedded processed panel SHA-256 is `bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd`; it contains 510,916 rows. Reconstructed the source's symbol-local future-high transformation and selected the same 100 cutoff dates from the exported universe.
- Shadow raw date-only cohort: 265,522 rows. Exported eligible universe: 259,326 rows. Difference: 6,196 rows.
- Reproduced the source's raw date-only positive counts, then compared original JSON Recall/Base Rate against exact numerator/denominator calculations. For selected TP counts, reused Part-63 exact-Decimal results (693 / 1,265 / 563), avoiding default-float H+5 threshold rounding.

## 3. Exact shadow comparison
| Target | Raw positive denominator | Eligible positives | Selected TP | Original JSON Recall | Shadow raw TP/raw positives | Original JSON Base Rate | Shadow raw positives/265,522 |
|---|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 24,428 | 23,307 | 693 | 0.02836908465695104 | 693/24,428 = 0.02836908465695104 | 0.09199990961200954 | 24,428/265,522 = 0.09199990961200955 |
| +10% H+3 | 10,916 | 10,209 | 1,265 | 0.11588493953829242 | 1,265/10,916 = 0.11588493953829242 | 0.04111147098922123 | 10,916/265,522 = 0.04111147098922123 |
| +20% H+5 | 2,227 | 2,083 | 563 | 0.25280646609788954 | 563/2,227 = 0.25280646609788954 | 0.008387252280413676 | 2,227/265,522 = 0.008387252280413676 |

- All 3 original JSON Recall values match the raw date-only shadow population (3/3 PASS).
- All 3 original JSON Base Rate values match the raw date-only shadow population (3/3 PASS).
- None of the original JSON Recall/Base Rate values use the exported eligible universe denominator (0/3 parity for each metric), consistent with Parts 56, 63, 83 and 84.
- Exact source code confirms `universe=int((all_by_date[FUT... ]>=t).sum())`, with `all_by_date` built from the full date-filtered dataframe, while `universe_pred` is separately exported from the eligibility-filtered prediction population. This is the producer's population inconsistency, not a serialization-only issue.
- H+1 censor counts differ: raw cohort 161 missing labels versus eligible export 152. The source base-rate denominator uses all 265,522 raw rows, not valid-label rows; this is retained as the original producer's definition, not endorsed as the corrected metric contract.

## 4. Disposition
- Original producer denominator root cause: CONFIRMED by exact source review and numerical shadow reproduction.
- Original JSON Recall/Base Rate reproduce from raw date-only population: PASS 3/3 each.
- Eligible-universe corrected metric table remains the Part-63/Part-84 research-only result; no reclassification of original JSON as eligible-universe-valid.
- Part-84 Decimal CSV/JSON serialization and integer conservation remain prior PASS.
- This closes the diagnostic question “which population generated the original JSON denominator?” It does NOT close the original JSON versus eligible-universe acceptance defect. Original metrics remain quarantined for eligible-universe performance reporting.
- No code changes to `pipeline/walk_forward_backtest.py`; no production change, no workflow dispatch, no merge, no V11.4 Forward-Label V2 implementation, and no V11.3 G0 replay.
- This denominator audit does not validate the session spine, maturity, point-in-time membership, source-vintage availability, historical ISIN continuity or prospective stock selection.

## 5. Next high-impact action
Priority 100/100: create a separate research-only producer shadow patch proposal that calculates both raw-date and eligible-universe metric tables side by side, names the denominator population explicitly in the output schema, and asserts exact integer/Decimal parity. Keep it isolated; do not alter production or dispatch CI. Any production fix or V11.4 Forward-Label V2 implementation still requires explicit user approval.

Decision: PART85_EXACT_RUN553_SOURCE_HEAD_SHADOW_REPRODUCES_ORIGINAL_JSON_RAW_DATE_ONLY_DENOMINATORS_3_OF_3_RECALL_AND_BASE_RATE__ELIGIBLE_UNIVERSE_PARITY_REMAINS_FAIL_OPEN__NO_PRODUCTION_CHANGE

₹0 spend; free official sources only. No synthetic market rows, fabricated timestamps, guessed mappings, forward-fill, proxy substitution or external contact. Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged. UNKNOWN is neither PASS nor FAIL.
