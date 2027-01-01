# PRECISION-WIRES V11.3 — PART-111/43
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 — exact root-cause trace for 332 score-null rows
Mode: retained Run #553 artifact only; ₹0; no new collection, dispatch, backtest, replay or production edit.

## Preflight
- Main Continuity Ledger current blob before this Part: `91ea72d8dd0baa4ab0e133faaa69bd0a19a73c10`.
- G0 `config/permissions/nse_research_permission.json` remains `BLOCKED`; approval provenance `UNVERIFIED`; no datasets, purposes, retrieval modes or workflow refs authorized.
- PART-111/41 PASS checks reused; no repeated audit.

## Retained source integrity
- GitHub Actions Run #553 / artifact #17138800063. ZIP: 63733200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- `outputs/backtest/walk_forward_universe_probabilities.csv`: 259,326 rows; source SHA-256 previously verified in PART-111/41 as `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`.
- `data/processed/nse_eq_200_sessions.csv`: 510,916 rows, read from the same retained artifact.

## New exact row-level finding
- All 332 blank-`RANKING_SCORE` rows matched exactly to processed data by `CUT_OFF + SYMBOL`; unmatched 0.
- All 332 had `HISTORY_DEPTH_AT_T = 20`; the rows span 82 cutoffs.
- Independent feature-window derivation confirms `RET20` is unavailable at depth 20; `RS20` and `ACCEL` consequently inherit missingness.
- Code defines `RET20 = CLOSE_PRICE.pct_change(20) * 100`, which requires 21 observations. But the cutoff universe admits rows at `HISTORY_DEPTH_AT_T >= 20`. Therefore the first eligible observation has no 20-period return.

## Verified propagation path
`RET20` missing → `RS20` and `ACCEL` missing → `_hidden_recovery_score()` returns missing because it uses `ACCEL` → `RECOVERY_SCORE` missing → `SEPARATION_SCORE` and `RARE20_SPECIALIST_SCORE` missing because both include `RECOVERY_SCORE` → `LATENT_WINNER_EVIDENCE` missing → weighted `RANKING_SCORE` missing.

This closes the root-cause question for these 332 rows. It is a deterministic feature-window / eligibility-boundary mismatch, not evidence of random missing source fields.

## Safe correction and limits
- Preserve the intended 20-period return semantics; do not replace `pct_change(20)` with `pct_change(19)` and do not impute/fill values.
- Add explicit score-feature completeness QA and classify first-eligible-session rows as unscorable until a 21st observation exists; any future universe denominator must be reconciled explicitly.
- No score correction or replay was run because G0 remains BLOCKED and existing permission policy prohibits simulation/backtest. No predictive accuracy lift is claimed.
- This identifies a deterministic root cause and a safe fail-closed correction specification; it does not prove improved predictive accuracy.

## Acceptance
- PASS: exact 332/332 cutoff-symbol joins; 332/332 depth=20; 332/332 RET20-window insufficiency; 82 affected cutoffs; code-path propagation verified.
- HOLD: denominator impact and any corrected diagnostic comparison, pending separate authorization and accepted PIT/session data.
- BLOCKED: G0; no new data collection or backtest.
- Unchanged: Production Selector, RANKING_SCORE definition, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2, separate GCR.

Decision: `PASS_ROOT_CAUSE_VERIFIED_332_OF_332__HISTORY_DEPTH_20_VS_PCT_CHANGE_20_NEEDS_21_ROWS__FAIL_CLOSED_CORRECTION_SPECIFIED__NO_SCORE_REWRITE__NO_ACCURACY_LIFT_CLAIM__G0_BLOCKED__INR0`
