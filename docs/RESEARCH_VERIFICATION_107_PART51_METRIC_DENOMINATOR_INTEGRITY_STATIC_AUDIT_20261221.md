# PRECISION-WIRES V11.3 — Research Verification 107, Part-51
**Date:** 21-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100  
**Scope:** Read-only static audit of precision, recall, base-rate, lift and calibration denominators. No code/test edits, test execution, workflow dispatch, backtest, NSE access or production integration.

## Decision
`PART51_METRIC_DENOMINATORS_MIX_TOP30_ELIGIBLE_AND_RAW_DATE_POPULATIONS__IMMATURE_LABELS_CAN_COUNT_AS_NONWINNERS__METRICS_NOT_ACCEPTABLE_FOR_FIXED_ROLLING_BACKTEST__STATIC_ONLY`

## 1. Continuity preflight
- Re-read Part-50 branch ledger blob `d2ef47b2e810b0ad56baf8e01c37cb4a0cdc1599`, report blob `b09e5ead37438466fcb9dee687dad7d63975d3e4`, QA blob `1134e1f50636f9d73b45f591addbe52eb3c5da07`.
- Reused Library Mother File Continuation 1–53 and Master Research Archive 1–81; no Engine A–E, CORE-672, raw archive or accepted PASS work rebuilt.
- Inspected `pipeline/walk_forward_backtest.py`, blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`, spans around lines 515–540, 631–655, 657–768.
- Created isolated branch `research-only/part51-metric-denominator-integrity-audit` from Part-50 commit `9ba983d95e6987a661e2993bf098332e31b21875`.

## 2. Static metric-denominator findings
1. Top-30 predictions are appended per cutoff (around lines 593–618); precision uses `len(pred)` for every target (around lines 691–705). This is a pooled Top-30-per-cutoff denominator, not a separately reported matured-label denominator.
2. Hits use `(pred[FUT{h}_HIGH_PCT] >= threshold).sum()`. Missing/immature forward returns compare false and are not counted as hits, but remain in `len(pred)`; thus they can be counted as non-hits rather than UNKNOWN/excluded. Static semantic risk only; no runtime counts generated.
3. Recall and base rate use `all_by_date=df[df.DATE in cutoffs]` (around lines 697–705), i.e. all rows on selected dates. This is broader than prediction candidates `x`, which require non-null tomorrow score and history depth >=20 (around lines 524–527). The numerator is selected Top-30 predictions while the winner denominator/base-rate population is raw-date rows. The code does not label or reconcile this cross-population estimand.
4. Universe winners use comparisons on all raw-date forward returns; missing/partial labels can fail comparison while remaining in `len(all_by_date)`. This can depress base rate and distort lift. No matured denominator or UNKNOWN count is emitted.
5. Full-universe calibration (around lines 729–740) creates `y=(FUT... >= threshold).astype(int)`. Missing/immature comparisons can become zero before `_calibration_stats`; its later finite-value mask cannot restore UNKNOWN labels.
6. State, transition-signature, winner-separation, diagnostic-separation and behavioural-DNA summaries (around lines 706–728, 742–766) use direct threshold comparisons and do not publish per-horizon matured, censored, UNKNOWN or exclusion counts.
7. Feature-ablation aggregation computes hits/TOP_N, hits/UNIVERSE_WINNERS and UNIVERSE_WINNERS/UNIVERSE_ROWS (around lines 659–675), without an explicit exact maturity or UNKNOWN disposition in the inspected aggregate.
8. Therefore precision, recall, base rate, lift, calibration and state performance are not accepted as validated evidence until populations are aligned, labels independently matured, and denominators conserved. No numeric performance result is recalculated or claimed.

## 3. Required metric contract — specified only
For each frozen cutoff, target and horizon report raw-date rows; eligible-universe rows; scored candidates; selected Top-N; matured labels; immature/censored; availability/source UNKNOWN; invalid identity/action/source; matured winners and non-winners. Precision must use selected Top-N with matured labels. Recall must state its universe and use the same eligible universe and matured horizon. Base rate = matured winners / matured eligible universe; lift = precision / same-population base rate. Calibration uses only matured, source-valid labels. UNKNOWN/censored rows remain separately counted. Publish RAW_DATE_ONLY and ELIGIBLE_UNIVERSE separately with exact integer reconciliation.

## 4. Authorization and non-action record
- Part-14/26 separate explicit test-only authorization remains pending. Continuation request is treated as authorization for this read-only audit only.
- Production edits 0; research helper/test edits 0; tests executed 0; workflow dispatches 0; backtests 0.
- NSE requests/downloads/processing 0; external contact 0; spend ₹0; no PR, merge or main-branch write.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.

## 5. Fixed Rolling Backtest hard gates
Raw archive 198/200; `sec_bhavdata_full_01022026.csv` and `sec_bhavdata_full_08112026.csv` UNKNOWN. Exchange session-spine acceptance unresolved. PIT membership/ISIN 0 accepted/BLOCKED. NSE downstream simulation/backtest-use permission UNRESOLVED/HARD GATE. Matured labels, stable candidate disposition, row conservation and same-population metrics not accepted. Fixed Rolling Backtest BLOCKED/NOT RUN. No 2%–20% performance claim or candidate release.

## 6. Next step
After explicit test-only authorization, add isolated research-only unit tests for per-horizon matured denominator accounting, same-population precision/recall/base-rate/lift, UNKNOWN/censored exclusion, calibration maturity masks and exact row conservation. No production walk-forward patch or workflow dispatch without separate approval.
