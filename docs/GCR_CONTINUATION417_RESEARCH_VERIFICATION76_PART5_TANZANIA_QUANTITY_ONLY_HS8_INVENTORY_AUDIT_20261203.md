# GCR Continuation 417 — Tanzania (TZA) quantity-only HS8 inventory audit
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate control
- Reopened current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 inventory. C414 Tajikistan was read back; TLS path check and Türkiye complete import/export audit already existed in the current manifest, so neither was repeated.
- TZA was the next NOT_INVENTORIED member. Library search found two country-labelled quantity workbooks, but no corresponding import/export value workbooks in the exact-name/semantic search results. This is a quantity-only partial inventory, not a four-file trade audit.

## 2. Raw Library files and integrity
| Direction / layer | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import quantity | TANZANIA_REP_IMPORT_QUANTITY.xlsx | 310 | 41,271 | 2239ec28a98cbe2aafb5679e8690eb66c45155a73760bcdca03e12ae255c41e8 |
| Export quantity | TANZANIA_REP_EXPORT_QUANTITY.xlsx | 5,909 | 687,083 | 1f4a7204f10806968bd3386388f249c6e420a97b98337dbe5da548c3b9a4fcb2 |

Both workbooks identify Country Name as TANZANIA REP. Their columns interleave FY2025-26 and FY2026-27 months; do not combine the two periods.

## 3. Quantity-only quality checks
| Check | Import quantity | Export quantity |
|---|---:|---:|
| Rows | 310 | 5,909 |
| Unique HS source values | 310 | 5,909 |
| Duplicate codes | 0 | 0 |
| Strict numeric 8-digit codes | 270/310 | 5,700/5,909 |
| Non-eight-digit codes retained unchanged | 40 | 209 |
| Blank descriptions | 0 | 29 |
| Blank/whitespace units | 2 | 3 |

- Import quantity unit distribution: KGS 229, NOS 62, CTM 8, CBM 5, MTR 1, LTR 1, kg 1, TON 1, plus one whitespace-only and one null Unit Name.
- Export quantity unit distribution: KGS 3,814, NOS 1,726, SQM 201, PRS 53, LTR 37, MTR 26, TON 24, CBM 14, KG 4, THD 3, MTS 2, CTM 1, kg 1, plus two whitespace-only and one null Unit Name.
- Do not aggregate quantities across heterogeneous units. Do not pad non-eight-digit codes or infer missing descriptions.

## 4. Missing value layer and gates
- No country-specific TANZANIA_REP_IMPORT_VALUE or TANZANIA_REP_EXPORT_VALUE workbook was surfaced in the Library searches. Without value files, there is no value/quantity pair, USD product ranking, bilateral total reconciliation or product-to-listed-issuer allocation.
- Import value/quantity pairing: NOT_TESTED (value file missing).
- Export value/quantity pairing: NOT_TESTED (value file missing).
- HS8 status: quantity-only partial; import 270/310 and export 5,700/5,909 strict numeric 8-digit source values.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage: UNKNOWN.
- Listed issuer exact-HS8 linkage: NOT_ESTABLISHED; no value/product ranking or company assignment.

## 5. Acceptance and next actions
1. Obtain matching Tanzania import and export value workbooks from the same FY2025-26 extraction, preserving source rows and metadata.
2. Obtain source filter/query receipt, extraction timestamp and effective HS mapping vintage.
3. Only then perform exact source HS-code matching, value leaders, official aggregate reconciliation and listed-issuer/company product checks.
4. Continue the fixed-63 queue with Ukraine (UKR), for which import/export value files surfaced but quantity files were not found; keep the missing quantity gate explicit.

## 6. Integrity and constraints
- Raw SHA-256 values computed from exact Library workbook bytes.
- No rows edited, codes padded, values inferred or unlike units aggregated.
- ₹0 spend; no paid APIs; no external contact; no workflow dispatch or production integration.
- Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL.
