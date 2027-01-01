# PRECISION-WIRES V11.3 — PART-111/53
Date: 2027-01-01 (Asia/Kolkata)
Scope: per-cutoff stability analysis of retained Run #553 archive only. No new collection, no backtest/replay, no model fit, no production edit. Cost ₹0.

## Preflight
- Main Continuity Ledger freshly read from `main`: blob `f5a1bc869cb56c2e7f9d5f3a5ced989e40eb4cac`; PART-111/52 present.
- G0 permission record freshly read: blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`; approval provenance `UNVERIFIED`; issuer, authorized entity, datasets, purposes, retrieval modes and workflow scopes empty.
- Library PART-111/52 evidence and feature-pattern artifact reviewed. Retained Run #553 ZIP re-used read-only.

## Source and method
- Source artifact #17138800063 / workflow run 50098090645; 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Historical 200-session processed file and walk-forward universe / predictions reused. Universe: 259,326 cutoff-symbol rows; feature-valid: 258,994; 332 rows excluded for incomplete prior-20-session history; 100 cutoff dates; Top-30 membership 3,000/3,000.
- Computed daily precision, recall, lift and Top-30-excluded winner capture for 8 rules × 9 target/horizon cells = 7,200 daily metrics; summarized median, IQR, min/max and number of cutoffs with lift >1 across 72 combinations.
- Rules: volume expansion 1.2x / 1.5x / 2.0x, price structure, close breakout, intraday breakout, volume1.5x+price, and volume1.5x+price+close breakout.
- Features use only prior observed history with shift(1); future-high columns are labels only. No imputation, forward-fill, model fitting, threshold tuning or production edits.

## Stability findings
- +5% H+1: volume 1.5x had lift >1 in 97/100 cutoffs; median lift 1.66 (IQR 1.44–1.87); median recall 24.62%; median Top-30-excluded winner capture 22.51%.
- +5% H+1: volume 2.0x had lift >1 in 97/100 cutoffs; median lift 1.86 (IQR 1.59–2.24); median recall 18.33%; median Top-30-excluded winner capture 16.19%. More precision/lift, less coverage.
- +5% H+1: triple rule (volume1.5x + price structure + close breakout) had lift >1 in 92/100 cutoffs; median lift 2.75 (IQR 1.75–3.57); median precision 22.22%; median recall 5.21%; median Top-30-excluded winner capture 5.40%. The strongest separation rule remains a low-recall filter, not a winner-capture solution.
- +5% H+3: volume1.5x lift >1 in 99/100 cutoffs; median lift 1.67; median recall 24.68%. Volume2.0x lift >1 in 99/100; median lift 1.83; median recall 17.95%.
- +2% H+5: volume1.5x lift >1 in only 53/100 cutoffs; median lift approximately 1.00. This is not a stable positive signal at that target/horizon.
- +2% H+3: close breakout lift >1 in only 13/100 cutoffs (median lift 0.83); intraday breakout >1 in 36/100 (median 0.97). Price structure alone >1 in 20/100 (median 0.93). These rules should not be treated as standalone positive signals for this target/horizon.

## Interpretation / limitations
- Per-cutoff stability is a new descriptive robustness diagnostic; it is not an independent out-of-sample validation. Cutoffs may overlap and are not 100 statistically independent samples.
- Lift >1 is not proof of profitability, calibrated probability, or predictive accuracy improvement. No before/after model test, costs, execution replay, or authorized backtest was run.
- No threshold or feature is recommended for production. Results do not justify a selector change.

## Reproducibility
- Script SHA-256: `49684f4ad919cd265ded302971ee9929cc7f2d40e0e2a2c28f898fa9129aaae1`.
- Daily cutoff metrics CSV SHA-256: `f4c7511eed3ffb573a26671d63e586130c0547b57cf8d7dd9225d2fc4f917332`.
- Stability summary CSV SHA-256: `db795c29dc17a767c6b53702cf8f4597158ebabece245482e71fc150a1ccd99f`.
- QA JSON SHA-256: `c266537d52aee4c1ae591350edae7aa2160ea46b3739bc538de2ba362a2b718b`.
- Two clean reruns both exit 0 and reproduce daily metrics CSV, summary CSV and QA JSON byte-identically.

## Acceptance
- New per-cutoff stability diagnostic: PASS.
- Independent deterministic rerun: PASS.
- Predictive accuracy improvement: NOT PROVEN.
- V11.3 production acceptance: NOT ACCEPTED.
- PIT/ISIN acceptance: NOT ESTABLISHED.
- G0: BLOCKED; approval provenance UNVERIFIED.
- No new collection, no backtest/replay, no production edit. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. Cost ₹0.

Decision: `PART111_53_PER_CUTOFF_STABILITY_REPRODUCED__PLUS5_H1_VOLUME15_LIFT_GT1_97_OF_100__TRIPLE_LIFT_GT1_92_OF_100_BUT_RECALL_5_21_PCT__PLUS2_H5_VOLUME15_NOT_STABLE__NO_ACCURACY_LIFT_CLAIM__G0_BLOCKED__INR0`