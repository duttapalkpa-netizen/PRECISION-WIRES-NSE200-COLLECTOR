# PRECISION-WIRES V11.3 — PART-111/72
Date: 2027-01-02 | ₹0 | offline retained-evidence Decimal micro-audit

## Preflight and hard boundaries
- Main Continuity Ledger was freshly read from `main`; blob SHA-1 `92a3862099ed25c23267b5158388dfd802251fec`; latest reconciled entry remains PART-111/64. PART-111/65–71 are retained in Library/QA evidence but are not merged into the main ledger.
- G0 permission record blob SHA-1 `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`; approval provenance `UNVERIFIED`; all dataset/purpose/retrieval/workflow scopes empty.
- Reused the three exact retained boundary rows from PART111_71_H1_BOUNDARY_DISAGREEMENTS.csv. No new NSE collection, endpoint probe, workflow dispatch, live scan, model fit, formal backtest/replay, production edit or spend.

## New measurable result: exact +5% boundary root-cause test
For each retained row, recomputed the threshold from original decimal-text close/high values using Python Decimal:
`next_session_high >= close_price × 1.05`.

- Rows tested: 3
- Exact Decimal hits: 3/3
- Stored percentage labels meeting `>= 5`: 0/3
- False-negative boundary classifications: 3/3
- Exact computed returns: 5.00%, 5.00%, 5.00%
- Stored percentage value in all three rows: `4.999999999999982`

| Cutoff | Symbol | Close | Next-session high | Exact 5% threshold | Exact result |
|---|---|---:|---:|---:|---|
| 2026-09-23 | DUCON | 1.60 | 1.68 | 1.680 | Hit |
| 2026-08-25 | RAJMET | 3.20 | 3.36 | 3.360 | Hit |
| 2026-09-25 | SIMPLXREA | 125.40 | 131.67 | 131.670 | Hit |

**Root cause established for these three rows:** floating-point percentage representation fell infinitesimally below the exact 5% boundary, so a stored-value `>= 5` comparison returned false despite the raw-price Decimal threshold being met. This is a label-boundary false negative, not evidence of a genuine missed price move. Do not round or mutate source prices; use Decimal/raw-price threshold comparisons for label generation.

## H+3/H+5 defect status
PART-111/66 already produced corrected forward-label-v2 using exact raw-price Decimal comparisons and strict T+1..T+h windows. Its 18/18 summary cells matched the separate PART-111/65 Decimal reconciliation. The original stored H+3/H+5 labels remain rejected as ground truth because the upstream rolling-window formula is defective. The corrected derived labels do not prove that a trained model, stored ranking, PIT identity or production selector has been repaired.

## Status
- +5% H+1 three-row root-cause diagnosis: `PASS_DIAGNOSTIC`.
- H+3/H+5 corrected label-v2 evidence: prior `PASS_DIAGNOSTIC` reused, not repeated; original stored labels remain `REJECTED/HOLD`.
- PIT identity: `NOT_PROVEN`.
- G0: `BLOCKED`.
- Prospective lead time, Radar precision/recall, missed-winner reduction and live 2%–50% detection: `NOT_ESTABLISHED`.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2 and separate GCR: unchanged.

## Artifacts
- `PART111_72_PLUS5_BOUNDARY_ROOT_CAUSE.csv` — SHA-256 `d5f4300d1cef385479d34b7746d5b9e33578ff0d9e58ac635ca478697361ae70`
- `PART111_72_QA.json` — SHA-256 `23d202365f78ee5adf46d4ad2d737ea32096c1c9cdd8c3f3c852d3cc9b243b9d`
- `PART111_72_EVIDENCE_REPORT.md` — SHA-256 `f2c454bf231d4d0805fb13dbd047ed2f7191b9a68988a16420e5e753ef1d6ee0`

Decision: `PART111_72_PLUS5_BOUNDARY_FLOAT_ROUNDING_ROOT_CAUSE_PASS_DIAGNOSTIC__H3_H5_LABEL_V2_PRIOR_EVIDENCE_REUSED__PIT_NOT_PROVEN__G0_BLOCKED__PRODUCTION_UNCHANGED__INR0`
