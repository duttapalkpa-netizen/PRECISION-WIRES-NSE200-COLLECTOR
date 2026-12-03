# Research Verification 75 — Part 5 / GCR Continuation 378
Date: 2026-12-03
Scope: Mexico (MEX), fixed-63 bilateral HS8 product inventory, FY2025-26.

## Mandatory preflight and duplicate prevention
- Reopened the latest Continuity Acceptance Ledger, GCR Master Priority Queue, Historical Task Registry, fixed-63 manifest and RV75 Part-1 through Part-4 reports before selecting work.
- Reused completed country audits and C373 exceptions; no repeat of PASS work for Peru, Uruguay, Serbia, Nigeria, Malaysia, Poland or Argentina. No repeat of Kazakhstan's missing-Import-Value comparison.
- Mexico was still NOT_INVENTORIED in the immutable 63-row manifest. Library semantic search found four FY2025-26 Data workbooks, so it was selected.

## Four source workbooks and SHA-256
| Direction / measure | Library file | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | MEXICO_IMPORT_VALUE.xlsx | 1,283 | bd7a86def33bbd9a064667831ffb88e2f3741d9be8eb859b8eb3cbfef0cd9876 |
| Import Quantity | MEXICO_IMPORT_QUANTITY.xlsx | 1,283 | 0330cad3aadec5d8d38c453b4d3ca1116a530dd2931fe08f46887209bbdf1551 |
| Export Value | MEXICO_EXPORT_VALUE.xlsx | 3,671 | b2a9dc75e9e0d8890689484baa5d8674cdf89ae666b2eb8249c8361b8a4d8d18 |
| Export Quantity | MEXICO_EXPORT_QUANTITY.xlsx | 3,671 | c4df23a4586c47ecf9d725d13ac29b1ef66499660f8e60ef152653766db159de |

All four files contain a Data sheet. All country labels in both directions are MEXICO.

## Exact pairing / HS-code QA
- Import Value and Quantity each contain 1,283 rows and 1,283 unique nonblank HS codes. Exact intersection 1,283; Value-only 0; Quantity-only 0; duplicates 0; blank HS codes 0; shared-code description mismatches 0; country-label mismatch 0.
- Export Value and Quantity each contain 3,671 rows and 3,671 unique nonblank HS codes. Exact intersection 3,671; Value-only 0; Quantity-only 0; duplicates 0; blank HS codes 0; shared-code description mismatches 0; country-label mismatch 0.
- Strict numeric 8-digit HS structure: Import 1,277/1,283 (6 non-8-digit source codes); Export 3,606/3,671 (65 non-8-digit source codes). Original source strings retained unchanged. No padding, fuzzy match, parent-code substitution or unit conversion.
- Data-quality exceptions: Export HS 29143950 has a blank HS Description in both Value and Quantity workbooks; Export Quantity HS 68021000 has a blank Unit Name. No blank descriptions/units in the Import pair.
- Decision: Import pair PASS; Export pair PASS; strict-HS8 PARTIAL. Pair alignment does not establish official source vintage or country FULL_PASS.

## FY2025-26 strict-HS8 annual USD leaders
Annual USD is the sum of all 12 monthly USD columns. Only exact 8-digit numeric HS codes are included. These are bilateral trade totals, not listed-company supplier/customer or materiality evidence.

### India imports from Mexico — top products
| HS code | Description | Annual USD |
|---|---|---:|
| 27090010 | Petroleum crude | 332,763,573 |
| 85176290 | Other data transmission/reception apparatus | 239,400,443 |
| 26030000 | Copper ores and concentrates | 227,826,575 |
| 84715000 | Digital processing units | 226,096,677 |
| 71081290 | Other unwrought gold | 167,627,285 |
| 39041020 | Suspension-grade PVC resin | 92,933,520 |
| 27131190 | Other petroleum coke | 45,529,171 |
| 26131000 | Roasted molybdenum ores and concentrates | 37,791,913 |
| 85177990 | Other parts of transmission apparatus | 31,115,520 |
| 76020010 | Aluminium scrap | 31,000,777 |

### India exports to Mexico — top products
| HS code | Description | Annual USD |
|---|---|---:|
| 87032191 | Motor cars, spark-ignition, <=1,000cc | 505,622,715 |
| 87032291 | Motor cars, spark-ignition, 1,000–1,500cc | 367,672,207 |
| 85171300 | Smartphones | 234,511,948 |
| 87089900 | Other motor-vehicle parts and accessories | 226,876,055 |
| 87112029 | Motorcycles, >75cc and <=250cc | 224,044,234 |
| 87032391 | Motor cars, spark-ignition, 1,500–3,000cc | 189,462,114 |
| 30049099 | Other retail medicines | 133,130,778 |
| 71023910 | Worked non-industrial diamonds | 129,217,635 |
| 85176290 | Other data transmission/reception apparatus | 112,297,062 |
| 76011010 | Unalloyed aluminium ingots | 112,170,756 |

## Evidence boundary and acceptance
- TIA source/filter receipts, extraction timestamp, classification mapping revision/effective date and official source-vintage proof were not present in the four workbooks: UNKNOWN / NOT_CAPTURED.
- The bilateral totals do not identify Indian listed-company counterparties, executed contracts/shipments, revenue/cost exposure, margins, substitution risks or issuer materiality. Issuer link remains NOT_ESTABLISHED.
- No synchronized FX/commodity/sector/NSE/VIX/FPI-DII market panel was captured for this task. No composite score, country rank, 1–5 session edge or stock signal is produced.
- Manifest Mexico row updated: both pair gates PASS; strict HS8 PARTIAL; source vintage UNKNOWN; issuer link NOT_ESTABLISHED.
- Fixed-63 cohort remains immutable. Full comparable matrix remains PARTIAL / NOT_CERTIFIED.

## Next unfinished work
1. Continue remaining NOT_INVENTORIED cohort countries with four-file Library evidence; do not reopen Mexico's unchanged pair audit.
2. Obtain official source/filter receipts and mapping-vintage proof independently.
3. Map product exposure to Indian listed issuers only through official annual reports, exchange filings, named supplier/customer disclosures, executed contracts or shipment evidence.
4. Keep synchronized market panel and country scoring blocked until country and issuer evidence gates pass.

## Invariants
₹0 spend; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, fabricated timestamps, guessed HS8, fuzzy joins, unit conversion or forced ranking. Fixed 63-country cohort remains unchanged. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 remain unchanged. No production integration or trade trigger.
