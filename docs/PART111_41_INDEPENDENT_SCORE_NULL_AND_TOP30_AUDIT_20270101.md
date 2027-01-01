# PRECISION-WIRES V11.3 — PART-111/41
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 — independent retained-artifact audit and score-null error attribution
Mode: ₹0; retained Run #553 only; no new NSE collection, no workflow dispatch, no backtest, no production edit.

## 1. Preflight
- Main Continuity Ledger freshly read from `main`; current blob before PART-111/41 append: `fe34536ce868883962b396113a4ab61dc3f9f6e0`.
- G0 `config/permissions/nse_research_permission.json`: `BLOCKED`; approval provenance `UNVERIFIED`; issuer, authorized entity, datasets, purposes, retrieval modes and workflow scope remain unset.
- Library preflight found PART-111/40 report, metrics CSV and QA JSON. Prior PASS checks were reused, not repeated.
- No new source collection, external source probing, workflow dispatch, backtest, replay, or production modification.

## 2. Independent re-computation
- Reused Run #553 / artifact #17138800063. ZIP 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Source full-universe CSV: 106,295,295 bytes; SHA-256 `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`.
- Source selected predictions CSV: 1,649,668 bytes; SHA-256 `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`.
- Independent implementation uses Python standard-library CSV and `Decimal`, with no production imports or network calls.
- Re-derived all 9 confusion matrices (+2/+3/+5 at H+1/H+3/H+5) and matched every stored PART-111/40 integer count exactly.
- 259,326 universe rows; 3,000 selected rows; 100 cutoffs; exactly 30 selected per cutoff. Duplicate keys 0; selected outside universe 0; selected outcome-text mismatch 0.
- Exact decimal vs binary-float classification mismatch: 0 across all 9 threshold/horizon combinations. Near-threshold rows within absolute delta <1e-12 were present (16–190 depending on pair) but none changed classification.

## 3. Selection membership verification
- Independently sorted each cutoff's universe by `RANKING_SCORE` descending, with SYMBOL ascending as deterministic tie-break and blank scores last.
- Retained selected set exactly equals the top 30 on all 100 cutoffs: 3,000/3,000 membership matches (100%).
- This confirms the retained Top-30 membership was generated consistently with `RANKING_SCORE` on this artifact. It does not establish PIT eligibility or V11.3 Production Selector validation.

## 4. New score-null defect and outcome attribution
- 332/259,326 universe rows (0.1280%) have blank `RANKING_SCORE`; these occur on 82 cutoffs.
- All 332 also have blank `RECOVERY_SCORE`, `SEPARATION_SCORE`, `RARE20_SPECIALIST_SCORE`, and `LATENT_WINNER_EVIDENCE` (332/332 each). Their `P5_H1`, `P10_H3`, `P20_H5`, `WINNER_PROBABILITY`, and `STATE_ADJ` fields are populated.
- No selected Top-30 row has a blank `RANKING_SCORE` (0/3,000).
- Matured high-touch positives among those 332 score-null rows:

| Target | Horizon | Score-null matured positives | Share of all FN in PART-111/40 |
|---|---:|---:|---:|
| +2% | H+1 | 144 | 0.1401% |
| +3% | H+1 | 105 | 0.1731% |
| +5% | H+1 | 48 | 0.2123% |
| +2% | H+3 | 250 | 0.1389% |
| +3% | H+3 | 202 | 0.1592% |
| +5% | H+3 | 114 | 0.1998% |
| +2% | H+5 | 282 | 0.1373% |
| +3% | H+5 | 246 | 0.1509% |
| +5% | H+5 | 167 | 0.1816% |

- These score-null rows are excluded from the top-30 membership because they cannot be ranked by `RANKING_SCORE`; the positive rows therefore fall into the negative / missed-winner side of the diagnostic confusion matrix.
- Root cause is NOT established. The shared null pattern suggests an upstream feature/score-generation omission, but this remains a hypothesis until the exact Run #553 code path and row-level inputs are independently traced. Do not fill, forward-fill, impute, or invent a fallback score. HOLD for provenance/code-path investigation.

## 5. Accuracy / correction decision
- PART-111/40 confusion-matrix counts are independently reproduced exactly; no parser or count correction was required.
- The new defect inventory adds a measurable missed-winner attribution bucket and verifies the selected Top-30 ranking membership. This improves auditability and error attribution, not the model's predictive performance.
- No new accuracy claim is promoted. PART-111/40 metrics remain descriptive V11.4 Historical Winner Separation diagnostics only, not V11.3 Production Selector performance.
- Known 200-label / 188-unique-session / 12 holiday-duplicate panel defect remains. PIT membership and historical per-session ISIN continuity remain unaccepted. G0 remains BLOCKED.

## 6. Artifacts
- `qa/results/part111_41_independent_audit_qa_20270101.json` SHA-256: `9784473310f616aa82f12283d956fcbbbab2bf8028e444e69ca5675dd25794bf`.
- `research/part111_41_independent_audit.py` SHA-256: recorded in the Main Ledger after GitHub read-back.
- Report SHA-256: recorded in the Main Ledger after GitHub read-back.

## 7. Invariants and decision
Production Selector, `RANKING_SCORE`, `+1 PRESSURE_FADE`, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. ₹0 spend.

Decision: `PASS_INDEPENDENT_DIAGNOSTIC_REPRODUCTION__TOP30_RANKING_SCORE_MEMBERSHIP_3000_OF_3000__ZERO_THRESHOLD_CLASSIFICATION_DRIFT__332_SCORE_NULL_ROWS_IDENTIFIED__ROOT_CAUSE_HOLD__V11_4_ONLY__PIT_NOT_ACCEPTED__G0_BLOCKED__INR0`.