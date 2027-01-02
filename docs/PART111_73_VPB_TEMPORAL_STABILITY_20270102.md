# PART-111/73 — VPB Chronological Stability Diagnostic
Date: 2027-01-02 | ₹0 | retained Run #553 only

## Preflight
- Main ledger on main: blob 92a3862099ed25c23267b5158388dfd802251fec; latest recorded entry PART-111/64.
- G0 permission record: blob ef9df10bd657a27adca5735e6e30a6572a2a5881; BLOCKED; approval provenance UNVERIFIED; scopes empty.
- PART-111/65–72 checked; prior PASS work not repeated. This is a new temporal stability analysis across all seven VPB signals.

## Source and method
- Existing Run #553 artifact #17138800063, workflow run 50098090645.
- ZIP: 63,733,200 bytes; SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd; integrity PASS.
- Panel 510,916 rows; universe 259,326 rows; 100 cutoffs, 2026-07-24 to 2026-12-10.
- Feature-valid 248,239; 11,087 history-incomplete rows excluded.
- First 70 cutoffs: 2026-07-24 to 2026-10-29. Last 30: 2026-10-30 to 2026-12-10.
- Cutoff-only RVOL20, EMA20/EMA50 structure, prior-20-session breakout and three combined VPB stages.
- Strict next-global-session High touch labels; exact paise comparisons; no partial windows or imputation.
- 42/42 aggregate signal-target-horizon rows reproduced PART-111/67 counts exactly.
- Saved Python script recreated the 84-row CSV byte-for-byte.

## Main result
For +5% H+5, only 1/7 signals kept lift >1 in both periods; 6/7 lost lift in the last 30 cutoffs.

| Signal | First-70 precision | Last-30 precision | First-70 recall | Last-30 recall | Last-30 lift |
|---|---:|---:|---:|---:|---:|
| VOLUME_EXPANSION_RVOL15 | 34.30% | 39.01% | 17.99% | 17.68% | 1.107 |
| PRICE_STRUCTURE | 32.34% | 28.06% | 28.19% | 20.70% | 0.796 |
| BREAKOUT_20D | 37.82% | 33.90% | 3.77% | 4.32% | 0.961 |
| VOLUME_PLUS_STRUCTURE | 38.28% | 31.55% | 6.46% | 3.93% | 0.895 |
| PREBREAKOUT | 29.74% | 21.57% | 2.43% | 1.47% | 0.612 |
| TRIPLE_CONFIRMATION | 42.59% | 34.91% | 2.18% | 1.33% | 0.990 |
| EARLY_ACCUMULATION_PROXY | 36.40% | 30.08% | 4.28% | 2.60% | 0.853 |

Across the six target/horizon cells, stable lift>1 signal counts were +2 H+1 1/7; +2 H+3 1/7; +2 H+5 1/7; +5 H+1 5/7; +5 H+3 2/7; +5 H+5 1/7.

## Limits and acceptance
This is a retrospective chronological split, not independent prospective proof. Symbols recur and forward windows overlap. Outcomes are intraday-high touches, not executable P&L. PIT identity NOT PROVEN; G0 BLOCKED; no live scan or collection; production unchanged.
Decision: PART111_73_VPB_TEMPORAL_STABILITY_PASS_DIAGNOSTIC__42_OF_42_AGGREGATE_ROWS_REPRODUCED__ONLY_1_OF_7_STABLE_LIFT_FOR_PLUS5_H5__G0_BLOCKED__PIT_NOT_PROVEN__PRODUCTION_UNCHANGED__INR0

Full detailed evidence and reproducibility files are saved in Library at /PRECISION-WIRES/PART-111-73/.
