# PRECISION-WIRES Research Verification 106 — Part-83
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: Run #553 original JSON recall/base-rate denominator population reconciliation. Read-only source and prior-artifact audit; no production change.

## 1. Mandatory continuity preflight and prior-work reuse
- Re-read the Master Continuity Ledger through Part-82, Part-82 H+5 parser reconciliation, Part-63 Run #553 exact-Decimal sidecar, and the earlier Part-56 exact source/denominator audit and QA.
- Part-56 had already isolated the producer defect and recorded the original Run #553 source identity. Part-63 supersedes the earlier H+5 TP count with exact-Decimal TP=563 and retains the same denominator-population finding. These prior artifacts are reused; no duplicate sidecar, test suite, artifact download, NSE collection, Engine A–E/CORE-672 rerun or 200-session rebuild.
- Part-56 original Run #553 identity: run 50098090645, attempt 1, workflow head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd; artifact 17138800063, ZIP SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd.

## 2. Producer source-level root cause — confirmed
- Exact run-head source is pipeline/walk_forward_backtest.py, blob SHA-1 d085f7a2d35a88b4c4eaba65144a429a06961b09.
- Source exports universe_pred and pred separately (lines 687–689), but the JSON metric loop (lines 697–705) calculates selected hits from pred while calculating universe winners/base_rate from all_by_date = df[DATE in cutoffs].
- all_by_date is the raw date-only cohort; it is not the exported eligible universe. The source therefore mixes two populations in the same recall/base_rate/lift fields.
- This is a producer denominator/population defect, not a float-parser defect. Part-82's parser issue is separately resolved and does not close this defect.

## 3. Integer population conservation
| Population | Rows |
|---|---:|
| Raw date-only all_by_date cohort | 265,522 |
| Exported eligible universe | 259,326 |
| Excluded before eligible export | 6,196 |
| Conservation | 259,326 + 6,196 = 265,522 |

The 6,196-row difference is confirmed in Part-56 QA and arises because the exported eligible universe applies feature-availability and HISTORY_DEPTH_AT_T >= 20 eligibility. This audit does not further subdivide those 6,196 exclusions without a row-level exclusion ledger.

## 4. Target-wise denominator conservation and metric reconciliation
Raw JSON population-positive counts are recovered as exact integer counts from the original JSON base_rate values multiplied by the confirmed 265,522-row raw denominator. The resulting integer counts reproduce the JSON recall/base_rate values. Eligible-universe values use Part-63's exact-Decimal sidecar and preserve H+1 censoring.

| Target | Raw JSON positive denominator | Eligible valid rows | Eligible positives (TP+FN) | Selected TP+FP | TP | FP | FN | Raw-vs-eligible positive delta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 24,428 | 259,174 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 1,121 |
| +10% H+3 | 10,916 | 259,326 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 707 |
| +20% H+5 | 2,227 | 259,326 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 144 |

Integer identities:
- Selected rows: TP + FP = 3,000 for all three targets.
- Eligible positives: TP + FN = 23,307 / 10,209 / 2,083 respectively.
- H+1 valid denominator: 259,326 - 152 censored UNKNOWN = 259,174. The 152 rows remain UNKNOWN, never negatives.
- H+3 and H+5 have zero censored rows in this exported universe.
- Raw JSON recall/base_rate use 24,428 / 10,916 / 2,227 raw-cohort positives; the accepted eligible-universe denominators are 23,307 / 10,209 / 2,083 positives. These are not interchangeable.

## 5. Correct eligible-universe metrics (research-only; not a production score)
| Target | Precision | Eligible recall | Eligible base rate |
|---|---:|---:|---:|
| +5% H+1 | 23.10% | 2.9733556% | 8.9928002% |
| +10% H+3 | 42.1666667% | 12.3910275% | 3.9367437% |
| +20% H+5 | 18.7666667% | 27.0283245% | 0.8032361% |

These reproduce Part-63's exact-Decimal eligible-universe table. They do not validate V11.4 labels, executable returns, costs, full-market recall or prospective 2%–20% movers.

## 6. Part-83 acceptance
- Ledger / Part-56 / Part-63 / Part-82 preflight and prior PASS reuse: PASS.
- Run #553 workflow head and source blob identity: PASS (Part-56 exact-head evidence).
- Raw-to-eligible row conservation: PASS, 265,522 = 259,326 + 6,196.
- Per-target selected and eligible-positive integer identities: PASS.
- Original JSON denominator population mismatch: CONFIRMED / original JSON parity FAIL-OPEN.
- Root cause: JSON producer uses raw date-only all_by_date for winners/base_rate while exporting a filtered eligible universe; source lines 697–705.
- Exact split of the 6,196 excluded rows by individual eligibility reason: NOT ESTABLISHED in this bounded audit.
- H+1 152 missing-next-session rows: UNKNOWN_CENSORED, not negative.
- V11.4 full session-spine/maturity, source vintage, PIT membership and historical ISIN continuity: BLOCKED/UNKNOWN.
- V11.3 G0: NOT AUTHORIZED / NOT RUN. Production release: NOT AUTHORIZED.

## 7. Next bounded high-impact action
Priority 100/100: in a separately authorized research-only validation branch, build one immutable target-metric table from the exported eligible universe and selected rows, then make JSON and CSV serialize that same table; add assertions for valid-label denominators, TP+FP, TP+FN, H+1 censor mask, and exact JSON/CSV parity. Do not alter production pipeline or dispatch workflows. V11.4 Forward-Label V2 implementation still requires explicit user authorization.

Decision: PART83_RUN553_DENOMINATOR_ROOT_CAUSE_CONFIRMED__RAW_DATE_ONLY_265522_VS_ELIGIBLE_259326__6196_EXCLUSIONS__TARGET_INTEGER_CONSERVATION_PASS__ORIGINAL_JSON_RECALL_BASE_RATE_POPULATION_MISMATCH_FAIL_OPEN__NO_PRODUCTION_CHANGE

₹0 spend; free official sources only. No synthetic rows, fabricated timestamps, guessed mappings, forward-fill, proxy substitution, external contact, production changes or workflow dispatch. Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged. UNKNOWN is neither PASS nor FAIL.
