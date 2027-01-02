# PRECISION-WIRES V11.3 — PART-111/66
Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0
Priority: corrected forward outcome-label-v2 construction, maturity and symbol/ISIN identity audit.

## 1. Preflight and authorization boundary
- Main Continuity Ledger freshly fetched from GitHub `main`; blob SHA-1 `92a3862099ed25c23267b5158388dfd802251fec`. Its latest entry is PART-111/64. PART-111/65 exists in QA branch `qa/part111-65-decimal-maturity-20270102` and Library but is not yet present in the main ledger; no claim that it is merged.
- G0 `config/permissions/nse_research_permission.json` freshly fetched; blob SHA-1 `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`; approval provenance `UNVERIFIED`; issuer, authorized entity, datasets, purposes, retrieval modes and workflow scopes empty.
- Only retained Run #553 artifact #17138800063 was used, read-only. No new NSE collection, endpoint probe, workflow dispatch, model fit, backtest/replay, live scan, production edit or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

## 2. Source and reproducibility controls
- Run #553 ZIP: 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Source daily panel: 510,916 rows; universe: 259,326 cutoff-symbol rows; global calendar: 200 dates, 2026-03-13 through 2026-12-17.
- Raw `(SYMBOL, global_session_index)` keys unique; universe `(CUT_OFF,SYMBOL)` keys unique. Output has 259,326 rows and 51 columns.
- All source CLOSE_PRICE and HIGH_PRICE values were parsed from original CSV text as Python Decimal. For each cutoff, the future window is exactly the next h global session dates (T+1 through T+h). A horizon is mature only when the cutoff close and every next-session symbol high exist. No partial windows, forward-fill, guessed symbol mapping or imputation.
- Target hit rule: `max(HIGH_PRICE[T+1 ... T+h]) >= CLOSE_PRICE[T] × (100+target)/100`, for targets +2%, +3%, +5%, +10%, +20%, +50% and h=1,3,5. First-touch session is separately recorded for each target.

## 3. Corrected maturity populations
| Horizon | Mature rows | Immature rows |
|---|---:|---:|
| H+1 | 258,728 | 598 |
| H+3 | 257,657 | 1,669 |
| H+5 | 256,731 | 2,595 |

Each horizon has its own denominator. These counts exactly match the independent PART-111/65 maturity audit.

## 4. Stored-label versus exact forward-label reconciliation
- The new direct forward-label-v2 comparison was independently cross-checked against all 18 cells of the separate PART-111/65 Decimal reconciliation implementation: 18/18 counts match exactly.
- H+1 disagreements: +2% 2; +3% 0; +5% 30; +10% 28; +20% 103; +50% 0. The +20% cases are the previously isolated floating-point boundary cases, not genuine sub-20% misses.
- H+3 disagreements: +2% 71,429 (27.72%); +3% 74,869 (29.06%); +5% 54,715 (21.24%); +10% 17,130 (6.65%); +20% 2,851 (1.11%); +50% 132 (0.05%).
- H+5 disagreements: +2% 73,664 (28.69%); +3% 89,810 (34.98%); +5% 83,258 (32.43%); +10% 35,465 (13.81%); +20% 6,923 (2.70%); +50% 437 (0.17%).
- Both stored-only and exact-only disagreements are material for H+3/H+5, confirming that stored labels are not safe as outcome ground truth. The exact labels are a corrected derived dataset, not evidence that the original trained model or stored ranking is repaired.

## 5. Symbol / ISIN identity and PIT audit
- Across 259,326 cutoff-symbol rows, 223,926 have a unique exact ISIN match between the archive security master and symbol-session coverage register; 35,400 rows have no ISIN in one or both sources. No ambiguous or conflicting ISIN match was observed among the tested rows.
- This is a static cross-file identity match only. The archive has no effective-dated historical security-master bridge sufficient to prove point-in-time ISIN continuity at every cutoff. Therefore PIT identity remains NOT PROVEN; the 35,400 missing-ISIN rows remain unresolved, not PASS.
- No guessed mappings were filled.

## 6. Volume–Price–Breakout and model-performance boundary
- Corrected labels now provide a clean outcome substrate for a subsequent Volume Expansion + Price Structure + Breakout re-attribution.
- This PART did not re-run feature-stage winner capture, precision/recall, false-positive reduction, fixed-budget ranking, model evaluation or executable replay because G0 is BLOCKED and backtest/replay is not authorized. Those metrics remain NOT ACCEPTED / HOLD rather than being inferred from this label build.
- No prospective early-warning lead time or 2%–50% live detection capability is claimed.

## 7. Acceptance
- Corrected forward label-v2 dataset construction: PASS_DIAGNOSTIC.
- H+1/H+3/H+5 maturity: PASS_DIAGNOSTIC; exact counts independently match PART-111/65.
- 18/18 label-reconciliation summary cells independently match PART-111/65: PASS.
- Static ISIN identity match: PARTIAL; 223,926 matched and 35,400 missing.
- Historical PIT ISIN continuity: NOT PROVEN.
- Stored H+3/H+5 labels as trusted ground truth: REJECTED / HOLD.
- Predictive precision, recall, missed-winner reduction, false-positive reduction and live Radar: NOT ACCEPTED / NOT AUTHORIZED.
- G0 BLOCKED; no collection, dispatch, backtest/replay, production edit or spend.

## 8. Artifacts
- `PART111_66_CORRECTED_FORWARD_LABEL_V2.csv` — 259,326 cutoff-symbol rows, 51 columns.
- `PART111_66_LABEL_RECONCILIATION.csv`
- `PART111_66_MATURITY_AUDIT.csv`
- `PART111_66_ISIN_IDENTITY_AUDIT.csv`
- `PART111_66_QA.json`
- `PART111_66_HASH_MANIFEST.txt`
- `part111_66_forward_label_v2.py`

Decision: `PART111_66_CORRECTED_FORWARD_LABEL_V2_PASS_DIAGNOSTIC__H3_H5_STORED_LABELS_REJECTED__18_OF_18_RECONCILIATION_MATCH__ISIN_PARTIAL_PIT_NOT_PROVEN__G0_BLOCKED__PRODUCTION_UNCHANGED__INR0`.