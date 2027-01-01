# PRECISION-WIRES V11.3 — PART-111/52
Date: 2027-01-01 (Asia/Kolkata)
Scope: offline feature-threshold and missed-winner pattern diagnostic on retained Run #553 artifact only.
Cost: INR 0.

## Preflight
- Main Continuity Ledger freshly read from `main`: blob `7049bf513063ad02ac5c6f566774096d8984d9bd`; PART-111/51 present.
- G0 permission record freshly read: blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`; approval provenance `UNVERIFIED`; issuer, authorized entity, datasets, purposes, retrieval modes and workflow scopes empty.
- Library PART-111/51 evidence and QA files retrieved; retained Run #553 archive available locally from prior artifact download. No new NSE data collection, endpoint probe, workflow dispatch, backtest/replay, or production edit.

## Source and population
- Retained ZIP artifact #17138800063 / workflow run 50098090645.
- ZIP bytes: 63,733,200; SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Historical data: 510,916 rows, 200 sessions, 3,030 symbols.
- Walk-forward universe: 259,326 cutoff-symbol rows; Top-30 predictions: 3,000.
- Feature-valid population: 258,994; 332 rows excluded because prior 20-session history is incomplete.
- H+1 valid labels: 258,842; 152 unknown future labels excluded. H+3/H+5 valid labels: 258,994 each.
- Exact stored Top-30 membership reconciled: 3,000/3,000.

## Feature definitions
All features use historical data only. Previous-session rolling windows use `shift(1)`. Future-high columns are labels only.
1. Volume expansion: current TTL_TRD_QNTY divided by prior-20-observed-session mean, tested at 1.2x, 1.5x, and 2.0x.
2. Price structure: positive 5-session and 20-session close returns, each above its same-cutoff cross-sectional median.
3. Confirmed close breakout: current close >= prior-20-session maximum high.
4. Intraday breakout: current high >= prior-20-session maximum high.
5. Near-breakout: current close is 0%–2% or 0%–5% below prior-20-session maximum high.
No imputation, forward-fill, synthetic data or look-ahead.

## Key result A — near-breakout as a standalone positive signal
The 0%–2% near-breakout rule has lift below 1.0 in all 9 target/horizon cells. Lift range: 0.1855–0.6592.
The broader 0%–5% band also has lift below 1.0 in all 9 cells; range 0.2274–0.7482.
This rejects treating proximity to the prior 20-session high, by itself, as a positive winner signal in this retained archive. It does not prove near-breakout is universally harmful or that a negative model weight should be added.

For +5% / H+1, near-breakout 0%–2%: n=19,558; TP=1,071; FP=18,487; precision=5.4760%; recall=4.6047%; lift=0.6094; Top-30-excluded winner capture=4.7461%.

## Key result B — volume threshold trade-off (+5% / H+1)
| Threshold | Signals | TP | FP | Precision | Recall | Lift | Capture of Top-30-excluded winners |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.2x | 57,974 | 7,323 | 50,651 | 12.6315% | 31.4846% | 1.4057 | 29.6375% |
| 1.5x | 40,702 | 5,734 | 34,968 | 14.0878% | 24.6528% | 1.5678 | 22.6713% |
| 2.0x | 25,823 | 4,135 | 21,688 | 16.0129% | 17.7781% | 1.7820 | 15.8690% |

Lowering volume threshold broadens winner capture but increases false positives; raising it improves precision/lift but reduces recall. No threshold is selected for production.

## Key result C — all target/horizon cells
- The complete rule metrics artifact contains 108 confusion-matrix rows covering +2%, +3%, +5% across H+1/H+3/H+5 for Top-30, volume thresholds, price structure, close/intraday breakout, near-breakout bands and combinations.
- The feature-pattern artifact contains 144 mutually exclusive pattern rows (16 combinations × 9 target/horizon cells) to attribute winners and non-winners across volume 1.5x, price structure, near-breakout 0%–2%, and close breakout.
- Top-30 baseline is retained unchanged; these are diagnostic overlays only, not replacements for the production selector.

## Reproducibility and hashes
- Script: `PART111_52_REPRODUCE.py`; SHA-256 `6c851e6d87734e33f629c37a7f6c690217c8dce82b5c807684a774b7a9ea5d30`.
- Rule metrics CSV: SHA-256 `5ad26ef3ad1bd3341ed469a5172eff9d9ae411c2f88b7fa7d54e6648d5a8e092`.
- Feature-pattern distribution CSV: SHA-256 `e842a5d985c146b9c8a187cb5d617ac60f8952cff59ac2a16a4e82b8fb5cb8c6`.
- QA JSON: SHA-256 `ea6ff2d8494c1bc81c445cd55689ac91d33b9d029bc3b4928e7d5017d96ce639`.
- Script ran twice in separate clean output directories; both exit code 0; rule metrics and feature-pattern CSVs reproduced byte-identically.

## Acceptance
- New reproducible threshold/pattern diagnostic: PASS.
- Independent script rerun: PASS.
- Near-breakout-as-positive-signal hypothesis: REJECTED for this archive diagnostic.
- Predictive accuracy improvement: NOT PROVEN; no before/after model test or authorized backtest was run.
- V11.3 production acceptance: NOT ACCEPTED.
- PIT/ISIN acceptance: NOT ESTABLISHED.
- G0: BLOCKED; approval provenance UNVERIFIED.
- No new collection, backtest/replay, workflow dispatch, or production edit.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

Decision: `PART111_52_NEAR_BREAKOUT_LIFT_BELOW_1_IN_ALL_9_CELLS__VOLUME_THRESHOLD_PRECISION_RECALL_TRADEOFF_REPRODUCED__NO_PRODUCTION_CHANGE__NO_ACCURACY_LIFT_CLAIM__G0_BLOCKED__INR0`