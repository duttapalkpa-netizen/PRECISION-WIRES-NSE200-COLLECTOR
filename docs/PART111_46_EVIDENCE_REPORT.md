# PART-111/46 — Exact key and matured-label reconciliation
Date: 2027-01-01; ₹0; retained Run #553 only; no collection, dispatch, backtest, replay or production edit.
Preflight: Main Ledger blob f02f071932016f4f4bf9f2255316c7137d049644; G0 blob ef9df10bd657a27adca5735e6e30a6572a2a5881, BLOCKED, approval UNVERIFIED. Prior PASS reused.
Source: Run #553 / artifact #17138800063; ZIP 63,733,200 bytes; SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd; ZIP integrity PASS.
Exact joins: universe 259,326 unique CUT_OFF+SYMBOL keys; selected 3,000 unique keys; duplicate keys 0; selected outside universe 0; selected forward-label mismatches 0. Blank RANKING_SCORE keys 332; selected score-null keys 0.
| Target | Horizon | Null rows with valid label | Positive | Negative |
|---:|:---:|---:|---:|---:|
| 2% | H+1 | 332 | 144 | 188 |
| 3% | H+1 | 332 | 105 | 227 |
| 5% | H+1 | 332 | 48 | 284 |
| 2% | H+3 | 332 | 250 | 82 |
| 3% | H+3 | 332 | 202 | 130 |
| 5% | H+3 | 332 | 114 | 218 |
| 2% | H+5 | 332 | 282 | 50 |
| 3% | H+5 | 332 | 246 | 86 |
| 5% | H+5 | 332 | 167 | 165 |
This independently reproduces PART-111/44 excluded-positive counts and closes PART-111/45's cross-artifact population-identity assumption for these 332 rows. None was selected; TP/FP unchanged. No accuracy lift claim.
Acceptance: exact key reconciliation PASS; 332 row-level outcome attribution PASS. Predictive accuracy improvement NOT PROVEN. V11.3 production metrics NOT ACCEPTED; this is V11.4 diagnostic only. G0 BLOCKED; PIT/ISIN NOT ESTABLISHED; backtest NOT AUTHORIZED/NOT RUN; production unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2 and separate GCR unchanged.
Decision: PART111_46_ORIGINAL_ARTIFACT_EXACT_KEY_RECONCILIATION_PASS__332_SCORE_NULL_ROWS_CONFIRMED__9_TARGET_HORIZON_LABEL_COUNTS_REPRODUCED__ZERO_SELECTED_NULL_KEYS__NO_ACCURACY_LIFT_CLAIM__G0_BLOCKED__INR0.
