# GCR Continuation 480 — Research Verification 89, Part 1
Date: 2026-12-08 (Asia/Kolkata)
Scope: Revalidate the DGCIS FY2025-26 QE/PC/HS mapping evidence available in the Library against the unresolved UAE crude HS8 provenance gate.
Status: MAPPING-WORKBOOK SNAPSHOT QA PASS; OFFICIAL DOWNLOAD BYTE-EQUIVALENCE UNKNOWN; TIA RECEIPT NOT_CAPTURED. GCR remains PARTIAL / NOT_ACCEPTED.
Spend: ₹0 | Official/free-source constraint preserved | No production integration.

## 1. Continuity and scope
- Reused the C474 UAE HS8 27090010 Value–Quantity row validation and C475–C479 official market-data acquisition findings.
- Reused the prior C466 mapping workbook hash as an identity cross-check; no UAE monthly Value–Quantity QA, Brent calculation, FX display calculation, NSE event-window calculation, or previous PASS work was repeated.
- Inspected the Library workbook `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx` as a newly available source artifact for this bounded revalidation.
- No changes to the immutable 63-country Q2-2026 BOP cohort, production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0, or production code.

## 2. Raw Library workbook identity
- File: `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`
- Materialized path: `/mnt/data/files/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`
- Size: 953,364 bytes
- SHA-256: `0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8`
- Workbook sheets: EXPORT, IMPORT.
- The SHA-256 exactly matches the previously recorded C466 mapping-workbook SHA-256. This establishes byte identity with that prior Library snapshot, not byte identity with a separately downloaded official DGCIS server response.

## 3. Structural and target-row QA
Both sheets contain 12,547 worksheet rows including one descriptive title row and 12,546 data rows.

| Check | EXPORT | IMPORT |
|---|---:|---:|
| Data rows | 12,546 | 12,546 |
| Nonblank ITCHS codes | 12,546 | 12,546 |
| Unique ITCHS codes | 12,546 | 12,546 |
| Duplicate ITCHS code keys | 0 | 0 |
| Exact HS8 27090010 rows | 1 | 1 |
| Major QE group | OTHERS | PETROLEUM, CRUDE AND PRODUCTS |
| PC group | PETROLEUM: CRUDE | PETROLEUM: CRUDE |
| Mapping-side unit | KGS | KGS |
| ITCHS description | PETROLEUM CRUDE | PETROLEUM CRUDE |

The target row is exact eight-digit code 27090010; no padding, truncation, fuzzy match, or parent-code substitution was used.

## 4. Acceptance boundary
| Gate | Status |
|---|---|
| Library workbook bytes materialized and readable | PASS |
| Workbook SHA-256 computed | PASS |
| Hash matches C466 recorded Library snapshot | PASS |
| EXPORT sheet row/key uniqueness QA | PASS |
| IMPORT sheet row/key uniqueness QA | PASS |
| Exact 27090010 target row in both sheets | PASS |
| Mapping-side unit KGS in both sheets | PASS |
| Official DGCIS server byte-equivalence | UNKNOWN / NOT_ESTABLISHED |
| Official mapping publication/effective-vintage provenance beyond workbook label | PARTIAL |
| TIA CAPTCHA-completed extraction receipt/filter parameters | NOT_CAPTURED |
| TIA extraction timestamp/timezone | NOT_CAPTURED |
| UAE Value/Quantity original-file provenance | PARTIAL / UNKNOWN (C474 finding retained) |
| NSE UDiFF event-window raw files | NOT_CAPTURED (C479 finding retained) |
| NIFTY ENERGY/NIFTY 50 event-window OHLC raw CSV | NOT_CAPTURED (C479 finding retained) |
| RBI reference-rate raw Excel | NOT_CAPTURED (C479 finding retained) |
| Company-specific UAE crude procurement linkage | UNKNOWN |
| Official H+1/H+3/H+5 market-adjusted returns | NOT_TESTED |
| Event-caused stock impact | UNKNOWN |

## 5. Interpretation
The FY2025-26 Library mapping snapshot confirms that HS8 27090010 is mapped to KGS on both EXPORT and IMPORT sheets. This is consistent with the KGS unit in the previously audited UAE crude quantity workbook. It closes the mapping-snapshot row QA only; it does not authenticate the Library workbook as byte-identical to a fresh official DGCIS download, prove the effective mapping vintage used by the TIA export, or supply the TIA filter/CAPTCHA receipt.

No HS4-to-HS8 allocation, importer-level company allocation, landed-price inference, or stock-return causality is introduced.

## 6. Next exact action
Obtain the ordinary official TIA extraction receipt and its visible filter summary for FY2025-26 / U ARAB EMTS / Import / HS8 / 27090010 / Value + Volume, plus extraction timestamp/timezone and official mapping-vintage evidence. Separately, acquire the C479-listed official NSE UDiFF, NIFTY ENERGY/NIFTY 50 and RBI raw event-window files through their ordinary official UI download controls. Preserve original bytes, exact source URLs, filenames, timestamps/timezones and SHA-256 before parsing. Then validate actual issuer procurement linkage before any H+1/H+3/H+5 market-adjusted return calculation.

## 7. Constraints
₹0; official/free sources only; no paid APIs/subscriptions; no external contact; no CAPTCHA bypass, access-control bypass, or automated broad crawl; no synthetic rows, fabricated timestamps, inferred source promotion, HS8 imputation, or unsupported causal claims. UNKNOWN is neither PASS nor FAIL. No workflow dispatch, PR merge, production integration, cohort rebuild, or production-weight change.
