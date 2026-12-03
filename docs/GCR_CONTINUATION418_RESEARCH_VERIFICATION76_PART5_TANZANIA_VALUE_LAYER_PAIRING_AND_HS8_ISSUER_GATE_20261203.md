# Research Verification 76 — Part 5 / GCR Continuation 418: Tanzania value-layer completion of prior quantity-only inventory
Date: 2026-12-03 (Asia/Kolkata)
Country: Tanzania (TZA)
Period: FY2025-26 (FY2026-27 columns excluded)

## 1. Preflight and duplicate control
- Reopened the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest.
- Reused C417 Tanzania quantity-only audit rather than reprocessing quantity data. C417 had already verified Import Quantity (310 rows) and Export Quantity (5,909 rows), strict-HS8 counts, blank descriptions and units.
- New value-layer files have now surfaced in the Library. This continuation closes the missing value/quantity pairing gate only; it does not repeat the quantity-only audit or alter separate Tanzania BOP C266/C119 work.

## 2. New value files and raw integrity
| Direction / layer | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | TANZANIA_REP_IMPORT_VALUE_INR_USD.xlsx | 310 | 64,218 | 3e74a68bbe3b452c997291246c1a568263bc25cc3b2d484aee7c5001124d1448 |
| Export value | TANZANIA_REP_EXPORT_VALUE_INR_USD.xlsx | 5,909 | 1,226,707 | 62fa824ec44fea7120d506110a7407c97b1343d5e6dbc60f6e6d5e9f5b18bc4e |

Reused quantity files from C417:
- TANZANIA_REP_IMPORT_QUANTITY.xlsx — 310 rows, SHA-256 2239ec28a98cbe2aafb5679e8690eb66c45155a73760bcdca03e12ae255c41e8.
- TANZANIA_REP_EXPORT_QUANTITY.xlsx — 5,909 rows, SHA-256 1f4a7204f10806968bd3386388f249c6e420a97b98337dbe5da548c3b9a4fcb2.

All four files label Country Name as TANZANIA REP.

## 3. Pairing and strict-HS8 gates
- Import value/quantity exact HS-string pairing: 310/310; zero unmatched, duplicate codes, description mismatches or country-label mismatches. Strict numeric HS8: 270/310; 40 non8 source strings unchanged.
- Export value/quantity exact HS-string pairing: 5,909/5,909; zero unmatched, duplicate codes, description mismatches or country-label mismatches. Strict numeric HS8: 5,700/5,909; 209 non8 source strings unchanged.
- Quantity-file blank descriptions: 0 import / 29 export (reused C417). Blank/whitespace units: 2 import / 3 export (reused C417). Units remain heterogeneous and are not aggregated.
- Pairing gate PASS both directions; strict-HS8 gate PARTIAL both directions.

## 4. Period coverage and annual value totals
- Both value workbooks contain all 12 FY2025-26 USD month columns and six FY2026-27 columns. Calculations below use only the 12 FY2025-26 columns; no FY2026-27 value is included.
- India imports from Tanzania: USD 3,602.607468m.
- India exports to Tanzania: USD 5,420.104517m.
- Combined: USD 9,022.711985m.
- High Commission of India Dar es Salaam / official country profile reports FY2025-26 exports USD5.42bn, imports USD3.60bn and bilateral trade USD9.02bn. Workbook sums reconcile to those rounded official figures.
- This aggregate reconciliation does not establish source filter/query receipt, extraction timestamp or effective HS mapping vintage; all three remain UNKNOWN.

## 5. Product patterns in the FY2025-26 workbook
### India imports from Tanzania — top HS8
| HS8 | Description | USD |
|---|---|---:|
| 74020010 | Blister copper for electrolytic refining | 1,018,461,723 |
| 74020090 | Other unrefined copper / copper anodes | 670,271,718 |
| 26030000 | Copper ores and concentrates | 417,733,103 |
| 74031100 | Copper cathodes and cathode sections | 259,104,664 |
| 71081290 | Other unwrought gold | 128,102,757 |
| 71101119 | Other unwrought/platinum in powder form | 89,506,039 |
| 52010024 | Foreign cotton, staple length >=30mm | 52,093,557 |
| 27011920 | Steam coal | 44,900,479 |
| 44089090 | Other wood sheets | 37,408,927 |
| 78019920 | Unrefined lead | 27,395,080 |

- Strict-HS8 import subtotal USD2,857.861502m; non8 import USD744.745966m.
- Major non8 import exceptions: HS string 8013100 cashew nuts in shell USD390.582849m; 7136000 pigeon peas USD203.731384m; 7132020 Bengal gram USD98.333268m; 8044000 avocados USD34.559085m. These seven-digit strings are not padded or treated as strict HS8.
- Copper-related HS8 codes 74020010 + 74020090 + 26030000 + 74031100 total USD2,365.571208m, about 65.66% of all Tanzania import workbook value. This is the strongest product concentration in the import basket.

### India exports to Tanzania — top HS8
| HS8 | Description | USD |
|---|---|---:|
| 27101944 | Automotive diesel fuel | 1,782,749,831 |
| 27101241 | Motor gasoline | 1,119,282,750 |
| 30049099 | Other retail medicines | 116,708,305 |
| 87112029 | Motorcycles >75cc to <=250cc | 89,790,454 |
| 89012000 | Tankers | 86,959,165 |
| 17011490 | Other cane sugar | 84,331,287 |
| 76051100 | Non-alloy aluminium wire >7mm | 47,423,898 |
| 17019990 | Other refined sugar | 45,699,324 |
| 27101949 | High-flash/high-speed diesel fuel | 41,199,202 |
| 10063099 | Other semi/wholly milled rice | 40,822,906 |

- Strict-HS8 export subtotal USD5,404.204344m; non8 export USD15.900173m. Largest non8 export string is HS3032300 frozen tilapia USD7.525788m; no padding.
- Selected petroleum HS27 export lines 27101944 + 27101241 + 27101949 total USD2,943.231783m. The top two alone are USD2,902.032581m; the product mix is strongly fuel/petroleum concentrated.
- Quantity totals are not aggregated across heterogeneous units.

## 6. Listed Indian issuer / country-product channel evidence
The official High Commission of India country profile identifies the following Indian companies and product presence in Tanzania:
- **Mahindra & Mahindra (NSE: M&M)** and **Escorts Kubota (NSE: ESCORTS)** — tractors/farm equipment.
- **Ashok Leyland (NSE: ASHOKLEY)** and **Eicher Motors (NSE: EICHERMOT)** — commercial vehicles.
- **Bajaj Auto (NSE: BAJAJ-AUTO)** and **TVS Motor (NSE: TVSMOTOR)** — motorcycles and three-wheelers.
- **Hester Biosciences (NSE: HESTERBIO)** — animal-vaccine sector presence.
- The High Commission also names Tata/Ashok Leyland/Eicher commercial vehicles and other Indian companies in the market.
These are verified country/product-channel links, not shipment-level attribution. The files contain no named exporter, consignee, bill-of-entry or invoice identifiers. Exact HS8 assignment of the USD89.790m motorcycle line, USD116.708m retail-medicine line or any fuel/vehicle product to a named listed issuer remains NOT_ESTABLISHED. No listed-company revenue, order book, margin or stock signal is inferred.

## 7. Acceptance matrix
| Gate | Result |
|---|---|
| Four Library files found | PASS |
| Import exact pairing | PASS 310/310 |
| Export exact pairing | PASS 5,909/5,909 |
| Import strict HS8 | PARTIAL 270/310 |
| Export strict HS8 | PARTIAL 5,700/5,909 |
| Blank descriptions | 0 import / 29 export |
| Blank units | 2 import / 3 export |
| FY2025-26 month coverage | PASS; 12 months used, FY26-27 excluded |
| Official aggregate cross-check | PASS at rounded USD9.02bn bilateral level |
| Source filter/query receipt, extraction timestamp, HS mapping vintage | UNKNOWN |
| Country/product listed issuer channels | VERIFIED |
| Exact issuer-to-HS8 shipment attribution | NOT_ESTABLISHED |
| Country FULL_PASS / GCR composite / rank / stock signal | NOT_AUTHORIZED |

## 8. Next actions
1. Obtain official TIA/DGCIS filter receipt, extraction timestamp and effective HS mapping vintage for all four Tanzania files.
2. Resolve 40 import and 209 export non8 source strings, 29 blank export descriptions and 2/3 blank units only with source-backed corrections.
3. Obtain shipment/customer/contract evidence before assigning any HS8 flow to M&M, Escorts Kubota, Ashok Leyland, Eicher, Bajaj, TVS or Hester.
4. Continue with next fixed-63 NOT_INVENTORIED member, Ukraine (UKR), after fresh preflight.

## 9. Integrity and continuity
- Reused C417 quantity-only QA and hashes; no unchanged quantity processing was repeated.
- New value files raw SHA-256 captured; no source rows edited.
- TZA C266/C119 national Q2-2026 portfolio net-only work remains a separate partial/blocked national-validation gate; trade-overlay PASS does not close BOP assets/liabilities.
- ₹0 spend, no paid APIs, no external contact, no workflow dispatch or production changes.
- CORE-672, Engines A–E, production selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
