# PRECISION-WIRES V11.3 — PART-111/40
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 — retained full-universe outcome reconciliation
Mode: ₹0; existing archived artifact only; no new NSE collection, workflow dispatch, replay, production edit or merge.

## 1. Mandatory preflight and permission gate
- GitHub repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; visibility PUBLIC; default branch `main`.
- Main Continuity Ledger was freshly fetched from `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md`; live content already includes PART-111/38 and PART-111/39 and records the controlling gates.
- G0 `config/permissions/nse_research_permission.json`: decision `BLOCKED`; approval provenance `UNVERIFIED`; issuer, authorized entity, datasets, purposes, retrieval modes and workflow scope remain unset. No new collection, source probing, dispatch, backtest or production modification was performed.
- Prior PASS evidence was reused. No duplicate identity or cohort validation was rerun.

## 2. Retained artifact and reproducibility
- Source: GitHub Actions Run #553, artifact #17138800063, retained full artifact ZIP.
- ZIP bytes: 63,733,200.
- ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd` (matches the previously recorded Part-64 / Part-62 hash).
- `outputs/backtest/walk_forward_predictions.csv`: 1,649,668 bytes; SHA-256 `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`.
- `outputs/backtest/walk_forward_universe_probabilities.csv`: 106,295,295 bytes; SHA-256 `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`.
- Universe: 259,326 `(CUT_OFF, SYMBOL)` rows; selected: 3,000 rows; 100 cutoffs from 2026-07-24 through 2026-12-10; exactly 30 selected rows per cutoff.
- Duplicate universe keys: 0; duplicate selected keys: 0; selected keys outside universe: 0; selected-vs-universe forward-label text mismatches: 0.
- Exact stored CSV decimal text was parsed with `Decimal`, avoiding binary-float threshold promotion. No imputation or forward-fill.

## 3. New full-universe 2% / 3% / 5% high-touch diagnostic
Positive prediction definition: the retained V11.4 walk-forward Top-30 rows per cutoff are predicted positive; the remaining universe rows are predicted negative. Outcome definition: `FUT1_HIGH_PCT`, `FUT3_HIGH_PCT`, or `FUT5_HIGH_PCT` >= target threshold. These are future maximum-high / high-touch labels, not close-capture and not executable trade returns.

| Target | Horizon | Valid universe labels | Universe positives | Selected | TP | FP | FN / missed winners | TN | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +2% | H+1 | 259,174 | 104,700 | 3,000 | 1,943 | 1,057 | 102,757 | 153,417 | 64.7667% | 1.8558% |
| +3% | H+1 | 259,174 | 62,153 | 3,000 | 1,491 | 1,509 | 60,662 | 195,512 | 49.7000% | 2.3989% |
| +5% | H+1 | 259,174 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 233,560 | 23.1000% | 2.9734% |
| +2% | H+3 | 259,326 | 182,902 | 3,000 | 2,935 | 65 | 179,967 | 76,359 | 97.8333% | 1.6047% |
| +3% | H+3 | 259,326 | 129,736 | 3,000 | 2,867 | 133 | 126,869 | 129,457 | 95.5667% | 2.2099% |
| +5% | H+3 | 259,326 | 59,571 | 3,000 | 2,523 | 477 | 57,048 | 199,278 | 84.1000% | 4.2353% |
| +2% | H+5 | 259,326 | 208,439 | 3,000 | 2,974 | 26 | 205,465 | 50,861 | 99.1333% | 1.4268% |
| +3% | H+5 | 259,326 | 166,015 | 3,000 | 2,951 | 49 | 163,064 | 93,262 | 98.3667% | 1.7776% |
| +5% | H+5 | 259,326 | 94,767 | 3,000 | 2,817 | 183 | 91,950 | 164,376 | 93.9000% | 2.9726% |

H+1 has 152 censored/unknown universe labels, excluded from both positive and negative counts. All 3,000 selected rows have matured labels for all three horizons. H+3 and H+5 have no missing labels in this retained file.

## 4. Independent reconciliation and accuracy boundary
- Exact `CUT_OFF+SYMBOL` membership and selected label parity passed on all 3,000 selected rows.
- The +5% H+1 result independently reconciles to the prior Part-64/Part-59 primary-universe counts: 23,307 positives, TP 693, FP 2,307, FN 22,614, precision 23.10%, recall 2.9734%. This is a consistency check, not a new acceptance of the underlying dataset.
- The nine matrices extend the prior 5/10/20 target set to +2/+3/+5 for H+1/H+3/H+5 using exact decimal-text thresholding. This is a new reproducible diagnostic output and a measurement-integrity improvement; it is not evidence of a production model improvement.
- Crucial scope limitation: the predictions are from the V11.4 Historical Winner Separation Engine's walk-forward Top-30, not the unchanged V11.3 Production Selector. The selected Top-30 is treated as a diagnostic positive set only.
- The underlying historical panel has the known 200-label / 188-unique-session / 12 holiday-duplicate defect recorded in the Main Ledger. PIT membership and per-session identity continuity remain unaccepted. Therefore these TP/FP/FN/TN counts are descriptive diagnostics only and must not be promoted to accepted V11.3 selector accuracy, deployable precision/recall, or trade performance.
- G0 remains BLOCKED. No data acquisition, new backtest, workflow dispatch, trade replay, production edit or spend.

## 5. Artifacts
- `qa/results/part111_40_full_universe_2_3_5_metrics_20270101.csv` SHA-256: `ca6057492ed6f3bf08de4d3a454d971e98ae350087c55ccce751a9e16fb9e093`.
- `qa/results/part111_40_full_universe_qa_20270101.json` SHA-256: `598c579d391a70fa247e1b5356a8751774ca6f0277131a5895b0ace510c66a50`.
- Report SHA-256: `1cc24bcefa5cd1365d6d71cc3480865eea6a25e07f14b7d2d41fbefc9ce3b7a6`.

## 6. Invariants and decision
Production Selector, `RANKING_SCORE`, `+1 PRESSURE_FADE`, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. ₹0 spend.

Decision: `PART111_40_FULL_UNIVERSE_2_3_5_H1_H3_H5_DIAGNOSTIC_PASS__100_CUTOFFS_259326_UNIVERSE_ROWS_3000_TOP30__EXACT_DECIMAL_REDERIVATION__ZERO_DUPLICATE_KEYS__ZERO_SELECTED_LABEL_DRIFT__V11_4_ONLY_NOT_V11_3_SELECTOR__PIT_NOT_ACCEPTED__G0_BLOCKED__NO_NEW_COLLECTION_NO_PRODUCTION_CHANGE__INR0`.