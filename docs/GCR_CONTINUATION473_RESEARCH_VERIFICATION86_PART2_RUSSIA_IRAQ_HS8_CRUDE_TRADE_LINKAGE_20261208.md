# GCR Continuation 473 — Research Verification 86, Part 2
Date: 2026-12-08 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Objective
Advance the single active chain: Trade → Commodity → Indian Listed Company → Stock Market Impact. Scope remains FY2025-26 India imports of crude petroleum, ITC-HS 27090010, from Russia, Iraq and UAE. Research only; no production signal or selector changes.

## Continuity / duplicate prevention
- Reused C472 final report blob `7bc143ebcc1c7a5d7f14e986c3aa69998bb1a3fa` and current Master Continuity Ledger blob `0b2ec4d9a43a9f00c5a102efb9a838b7c21289a1`.
- Reused C471/C472 issuer evidence: Russia–BPCL/IOC, Iraq–BPCL/IOC/HPCL, UAE–HPCL/IOC. Exact issuer-level national HS8 allocation remains UNKNOWN.
- No procurement re-research, no BOP/IMF route, no 63-country cohort change, no NSE raw archive re-download, no production code or selector changes.
- The C472 country-volume snapshot (Russia 81.0 MT; Iraq 47.1 MT; UAE 27.3 MT) is retained as context, not replaced by these FY25-26 HS8 rows.

## HS8 source recovery — exact retained Library workbooks
Two country pairs were located in the Library and independently materialized. Each workbook contains one exact HS 27090010 row for the named country and 12 monthly fields (Apr-2025 through Mar-2026). Quantity unit is KGS; value fields are INR and USD.

| Country | Quantity (kg) | Quantity (MT) | Import value (INR crore) | Import value (USD bn) |
|---|---:|---:|---:|---:|
| Russia | 81,048,518,344 | 81.0485 | 359,186.98 | 40.8231 |
| Iraq | 47,113,290,090 | 47.1133 | 203,096.13 | 23.0888 |

Annual totals are the arithmetic sum of the 12 monthly HS8 row values. No interpolation or HS4 substitution was used.

### Exact source files and SHA-256
| Country / measure | Library filename | Size (bytes) | SHA-256 |
|---|---|---:|---|
| Russia quantity | RUSSIA_IMPORT_QUANTITY_FY2025-26.xlsx | 105,409 | `ae6978634aab3aeedd58469e4ed22b21be017c23245e1976cb1e68cd8e71b628` |
| Russia value | RUSSIA_IMPORT_VALUE_FY2025-26.xlsx | 163,104 | `05ae6210362f4b9543fd4e736c62d8eab9f847e2365260b9780f236126cf8d23` |
| Iraq quantity | IMPORT_QUANTITY_2025-26.xlsx | 13,797 | `4885e6311ff915249a9d226ead3af8145c7428c92a6dff70912033cf9e1cb64b` |
| Iraq value | IMPORT_VALUE_INR_USD_2025-26.xlsx | 17,316 | `297364d4cc2df6591dc4db3edcc6ed330ddf3d47ce5c87a5eb927e8bd6247428` |

Library metadata shows the four files were created on 2026-12-01/02. The exact TIA query receipt, extraction timestamp/timezone, filter snapshot and mapping-vintage receipt were not present in the recovered workbooks; therefore source-file byte integrity and row-level HS8 capture are PASS, while full acquisition-provenance acceptance remains PARTIAL.

## UAE gap
No UAE / U ARAB EMTS HS8 27090010 import Value–Quantity workbook pair was located in the searched Library results. The official TIA Data Extraction interface supports FY, country, Import, HS8, Value/Volume and CSV/Excel download, but its published workflow requires captcha at submission/download. No UAE row is inferred from the C472 27.3 MT snapshot or from Saudi Arabia data. UAE remains NOT_CAPTURED / UNKNOWN.

## Issuer and market-impact boundary
- Reuse the existing C471/C472 procurement disclosures for BPCL, IOC and HPCL; do not infer company-level procurement shares from national customs values.
- MRPL remains a sector comparator only.
- Official NSE UDiFF event-window dataset, aligned event timestamp, Nifty Energy/Nifty 50 controls, crude benchmarks and USD/INR controls have not yet been joined to these two country HS8 rows.
- H+0/H+1/H+3/H+5 impact: NOT_TESTED. Causal stock-market impact: UNKNOWN. No stock signal or trade recommendation is produced.

## Part-2 acceptance
- Russia HS8 27090010 value/quantity row + monthly completeness + SHA-256: PASS (retained-file scope).
- Iraq HS8 27090010 value/quantity row + monthly completeness + SHA-256: PASS (retained-file scope).
- Full official TIA extraction provenance: PARTIAL.
- UAE HS8 value/quantity: NOT_CAPTURED.
- Company-specific allocation: UNKNOWN.
- Official NSE event-window / H+0,H+1,H+3,H+5 impact: NOT_TESTED.
- C473 overall: PARTIAL / NOT PASS; no aggregate market-impact conclusion authorized.

## Next single action
Recover the UAE FY2025-26 India-import HS8 27090010 Value and Volume export with its TIA filter/query receipt, captcha-completed export evidence, extraction timestamp/timezone, mapping vintage and SHA-256. Then proceed to the single aligned official NSE event-window join across all three origins.

₹0 spend; free official sources only. UNKNOWN is neither PASS nor FAIL. Preserve the fixed 63-country cohort and all V11.3 production invariants. No PR merge or production integration.
