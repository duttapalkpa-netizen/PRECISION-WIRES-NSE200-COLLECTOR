# PRECISION-WIRES V11.3 — PART-111/65
Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0
Priority: exact-decimal H+1 +20% boundary and H+1/H+3/H+5 maturity audit.

## 1. Preflight and boundaries
- Main Continuity Ledger freshly read from GitHub `main`; blob SHA-1 `92a3862099ed25c23267b5158388dfd802251fec`; latest recorded completion before this part: PART-111/64.
- G0 permission record freshly read from `config/permissions/nse_research_permission.json`; blob SHA-1 `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision BLOCKED; approval provenance UNVERIFIED; issuer, entity, datasets, purposes, retrieval modes and workflow scopes empty.
- Retained Run #553 Actions artifact #17138800063 read-only; no new NSE collection, endpoint probe, workflow dispatch, replay/backtest, production edit or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

## 2. Source integrity and population
- ZIP bytes: 63,733,200; SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Daily panel: 510,916 rows; walk-forward universe: 259,326 cutoff-symbol rows; global session dates: 200 (2026-03-13 to 2026-12-17).
- Duplicate panel (DATE,SYMBOL): 0; duplicate universe (CUT_OFF,SYMBOL): 0.
- Source price fields were read as original CSV text and converted to Python Decimal. Threshold rule: `HIGH_PRICE >= CLOSE_PRICE × (1 + target/100)`. No float epsilon or tolerance.

## 3. H+1 +20% exact Decimal reconciliation
- Mature H+1 rows: 258,728.
- Stored +20% hits (stored percentage text parsed as Decimal): 47.
- Exact raw-price Decimal +20% hits: 150.
- Disagreements: 103; stored-only: 0; exact-only: 103.
- All 103 exceptions are exact-boundary cases: stored FUT1_HIGH_PCT is `19.999999999999996`, while the source close/high decimals satisfy an exact 20% threshold. They are not genuine sub-20% misses. Correct Decimal boundary treatment removes all 103 H+1 +20% classification disagreements.
- Other H+1 boundary comparisons: +2% disagreements 2; +3% 0; +5% 30; +10% 28; +50% 0. Exact counts are in the reconciliation CSV.

## 4. Maturity audit
| Horizon | Mature rows | Immature rows |
|---|---:|---:|
| H+1 | 258,728 | 598 |
| H+3 | 257,657 | 1,669 |
| H+5 | 256,731 | 2,595 |

- Maturity requires all next h global session dates and a same-symbol HIGH_PRICE on every date. No partial window, forward-fill or imputation is accepted.
- The H+1/H+3/H+5 maturity populations are distinct; downstream metric denominators must use each horizon's own mature set.
- H+3/H+5 exact-price label disagreements remain substantial (see CSV). This Decimal boundary audit does not fix the upstream rolling-window formula defect identified in PART-111/64.

## 5. Acceptance
- H+1 +20% exact Decimal boundary audit: PASS_DIAGNOSTIC; 103/103 apparent misses were exact 20.00% source-price boundaries.
- H+1 other threshold reconciliation: quantified; decimal differences recorded, not silently rounded.
- H+1/H+3/H+5 complete-session maturity counts: PASS_DIAGNOSTIC.
- H+3/H+5 trusted forward-label reconciliation: HOLD; the prior formula defect remains and exact forward labels need a separate corrected label-v2 review.
- Predictive precision/recall, winner coverage, accuracy lift and live Radar: NOT_ACCEPTED / NOT_AUTHORIZED. No stock recommendation generated from this diagnostic.
- G0 BLOCKED. No collection, workflow dispatch, backtest/replay, production change or spend.

## 6. Artifacts
- `PART111_65_DECIMAL_LABEL_RECONCILIATION.csv`
- `PART111_65_H1_20_DECIMAL_BOUNDARY_EXCEPTIONS.csv`
- `PART111_65_MATURITY_AUDIT.csv`
- `PART111_65_CUTOFF_MATURITY_COVERAGE.csv`
- `PART111_65_QA.json`
- `PART111_65_HASH_MANIFEST.txt`
- `part111_65_decimal_maturity_audit.py`

Decision: `PART111_65_H1_20_DECIMAL_BOUNDARY_103_OF_103_EXPLAINED__MATURITY_AUDIT_PASS_DIAGNOSTIC__H3_H5_LABEL_RECONCILIATION_HOLD__G0_BLOCKED__PRODUCTION_UNCHANGED__INR0`.
