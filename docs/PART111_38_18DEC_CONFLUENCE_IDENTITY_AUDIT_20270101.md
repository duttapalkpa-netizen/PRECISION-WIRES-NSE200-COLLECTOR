# PRECISION-WIRES V11.3 — PART-111/38
Date: 2027-01-01 (Asia/Kolkata)
Priority: 95/100
Mode: retained date-matched evidence audit; ₹0; no new collection, replay, backtest, workflow dispatch, or production change.

## 1. Preflight and continuity
- Main repository remains PUBLIC; live Main Ledger blob SHA-1 `5e877839892968a1bc45bb8e153ed35563fa551`; its canonical tail still does not reconcile recent PART-111 continuation work.
- G0 permission register remains `BLOCKED`; approval provenance `UNVERIFIED`; no new source collection or endpoint probing.
- PART-111/37 descriptive candidate-gate audit and prior PASS calculations were not repeated.
- Scope selected: use the retained 18-Dec-2026 confluence cohort and date-matched identity reconciliation to test whether the 18 candidate rows are consistently joined to the same-session bhavcopy and dual-source ISIN identity evidence.

## 2. Source integrity
| Retained source | Bytes | SHA-256 | Rows × columns |
|---|---:|---|---:|
| `2026-12-18_Full_Bhavcopy.csv` | 405,026 | `f483a67f0bff49c691be457e2910642993dd1d942a0584563191ac7b1f146ed2` | 3,582 × 15 |
| `part98_18dec_identity_source_reconciliation.csv` | 278,142 | `e43ca88790d788f4b8bfae883d705fbac83d706f53c85ac0ca48c823b948b3c3` | 2,803 × 14 |
| `PART-111-21_EARLY_BREAKOUT_CONFLUENCE_AUDIT.csv` | 3,277 | `471d275f89ee6d977d6773503f2d41326e73f52c2c10915d2334aafa671fda70` | 18 × 18 |

## 3. New reproducible research output — date-matched identity join
- All 18 confluence rows joined one-to-one on `(SYMBOL, SERIES, DATE1)` to the 18-Dec full bhavcopy.
- All 18 joined one-to-one to the 18-Dec identity reconciliation.
- Candidate close price and delivery percentage matched the bhavcopy exactly for 18/18.
- `identity_compare_status=BOTH_SOURCES_ISIN_MATCH` for 18/18.
- The confluence-file ISIN, `PART34_ISIN`, and `RUN614_ISIN` agreed for 18/18.
- Raw MII field values across the 18 candidates were uniform: `SctyTpFlg=0`, `PrtdToTrad=0`, `SctyStsNrmlMkt=6`, `ElgbltyNrmlMkt=1`, `DelFlg=N` (18/18 each). These are preserved as raw codes only; no semantic or legal eligibility meaning is inferred.

## 4. Confluence subgroup
- Two-of-three confluence: 11/18.
- Three-way confluence: 3/18 — `MARICO`, `NTPC`, `BIOCON`.
- The three-way subgroup is a descriptive technical subset, not a proven winner set, current alert, or validated predictive rule.
- This is a new identity/field consistency validation, not a new forward-outcome calculation.

## 5. Accuracy and acceptance boundary
- New improvement: 18/18 candidate identities are cross-source ISIN-consistent and their price/delivery fields agree with the date-matched bhavcopy. This removes identity ambiguity within this small cohort.
- No forward outcome file was joined; +2%, +3%, +5% H+1/H+3/H+5 matured outcomes are not computed here.
- No frozen selector positive/negative prediction snapshot or complete dated eligible universe was supplied by these sources.
- TP/FP/FN/TN, precision and recall remain `NOT_COMPUTABLE`.
- Raw MII code values do not by themselves establish current tradability or production eligibility. No stock is promoted as a current trading recommendation.

## 6. Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and separate GCR unchanged.
No new collection, replay, backtest, production edit, or spend. ₹0.

## 7. Artifacts and hashes
- Candidate-level audit CSV: `PART111_38_18DEC_CONFLUENCE_IDENTITY_AUDIT.csv`; SHA-256 `b1348d51f64bde07bb44ae04b3b20454f6461957174d79cda5ea33541c0e734c`.
- Aggregate summary CSV: `PART111_38_18DEC_CONFLUENCE_IDENTITY_SUMMARY.csv`; SHA-256 `f4e9c79fa6e91133cd6d03f91c919220444a7bcb1c28554bcb6d73977b2b1b86`.
- QA JSON: `PART111_38_QA.json`; SHA-256 `5d985c85988b182180bbdf320a20d2baeacde3e08250248d5a1ca88d24ed8ce1`.

Decision:
`PART111_38_18DEC_18_CANDIDATE_CONFLUENCE_ROWS_JOINED_TO_DATE_MATCHED_BHAVCOPY_AND_TWO_SOURCE_ISIN_IDENTITY__18_OF_18_PRICE_DELIVERY_AND_ISIN_MATCH__11_TWO_OF_THREE__3_THREE_WAY_MARICO_NTPC_BIOCON__RAW_MII_CODES_RETAINED_UNINTERPRETED__NO_FORWARD_OUTCOME_OR_SELECTOR_VALIDATION__G0_BLOCKED__INR0`
