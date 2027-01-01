# PRECISION-WIRES V11.3 — PART-111/51
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 impact priority estimate; not a measured score.
Scope: retained Run #553 artifact only; no new collection, no new backtest/replay, no model fit, no production edit. Cost ₹0.

## Preflight
- Main Continuity Ledger read from `main`, latest blob `1c4669925768971960ffd19202bd672f57609157`; PART-111/50 present.
- G0 live permission record blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`: `BLOCKED`; approval provenance `UNVERIFIED`; issuer, authorized entity, datasets, purposes, retrieval modes and workflow scopes remain empty.
- Existing retained Run #553 artifact #17138800063 from workflow run 50098090645 re-used read-only. ZIP 63,733,200 bytes, SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`, ZIP integrity PASS. No new NSE collection or endpoint probe.

## New reproducible research output
Recomputed historical features for 259,326 cutoff-symbol rows using the retained 200-session processed file (510,916 records, 200 dates, 3,030 symbols):
1. Volume expansion = current traded quantity / mean quantity of the previous 20 observed sessions >= 1.5.
2. Positive price structure = positive 5-session and 20-session close returns, each exceeding the same-cutoff cross-sectional median.
3. Confirmed breakout = current close >= maximum high of the previous 20 observed sessions.
4. Triple confluence = all three conditions simultaneously.
All historical windows use `shift(1)`; no future information, imputation or forward-fill enters features. Future high-touch fields are used only as labels.

- 332 rows lack the full prior-20-session feature window; they are excluded from feature metrics, not imputed.
- H+1 has 152 additional unknown future labels; H+3/H+5 labels have no missing values in the eligible rows.
- Nine target/horizon cells (+2/+3/+5 × H+1/H+3/H+5), six feature rules each = 54 confusion-matrix rows.

## Key results: +5% / H+1
Universe base rate: 8.985791%.
- Volume expansion alone: 40,702 rows; precision 14.087760%; recall 24.652823%; lift 1.567782.
- Positive price structure alone: 60,414 rows; precision 10.461151%; recall 27.172277%; lift 1.164188.
- Confirmed triple confluence: 5,850 rows; TP 1,149; FP 4,701; precision 19.641026%; recall 4.940023%; lift 2.185787. It misses 95.059977% of universe winners; only 5.091731% of Top-30-excluded winners satisfy the strict triple rule.
This is a useful diagnostic separation signal, but too low-recall to serve as a standalone missed-winner solution. It does not justify changing any selector.

For +3% / H+1, triple-confluence precision 36.478632%, recall 3.439273%, lift 1.521758. For +2% / H+1, precision 52.085470%, recall 2.914228%, lift 1.289444.

## Reproducibility and artifacts
- Reproduction script SHA-256: `7f7079e4c631fed63abab5176a7f3ee3e12a8c19f77a4a6fff294ca68d4dc798`.
- Full 54-row feature metrics CSV SHA-256: `de49f0315c87021fe4ee0133c6b1f63027dab61f5d3b7e482c37bc82d2a812ac`.
- Core summary CSV SHA-256: `3172f91fb2742944208df3eb52b5b986223107acfaf75909448c13cb14510a16`.
- QA JSON SHA-256: `4be852097889c17ef6b3f87b72ee9283542be974187086ca6ea50acba652474f`.
- Script rerun in a clean working directory returned exit code 0 and reproduced the full metrics CSV byte-identically.
- Source ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.

## Decision and invariant protection
New feature calculation and independent rerun: PASS.
Predictive accuracy improvement: NOT PROVEN. No before/after model test or authorized backtest was run.
V11.3 production acceptance: NOT ACCEPTED. PIT/ISIN acceptance: NOT ESTABLISHED. G0: BLOCKED.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR remain unchanged.
No new collection, no backtest/replay, no production edit. Cost ₹0.

Decision: `PART111_51_VOLUME_PRICE_BREAKOUT_DIAGNOSTIC_REPRODUCED__PLUS5_H1_TRIPLE_LIFT_2_185787__RECALL_4_940023_PCT__FN_95_059977_PCT__NO_ACCURACY_LIFT_CLAIM__G0_BLOCKED__INR0`