# Research Verification 75 — Part 4 / GCR Continuation 377
Date: 2026-12-03
Scope: Argentina (ARG), fixed-63 bilateral HS8 product inventory, FY2025-26.

## Mandatory preflight and duplicate prevention
- Reopened the current PRECISION-WIRES V11.3 Continuity Acceptance Ledger, GCR Master Priority Queue, Historical Task Registry, RV75 Part-1/2/3 reports and fixed-63 inventory before selecting the next task.
- Fixed cohort remains 63 rows / 63 unique country codes. Previous PASS and exception work for Peru, Uruguay, Serbia, Nigeria, Malaysia, Kazakhstan, Poland and the C373 five-country exception audit was reused, not repeated.
- Argentina was selected from the manifest's NOT_INVENTORIED rows after Library semantic search located a four-file FY2025-26 set.

## Source files and raw-byte identity
| Direction / measure | Library file | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | ARGENTINA_IMPORT_VALUE_INR_USD_2025-26.xlsx | 300 | 967363019b685c39fd2613d5e22bba4305e87923781c0aabb43bed679fe76de7 |
| Import Quantity | ARGENTINA_IMPORT_QUANTITY_VOLUME_2025-26.xlsx | 300 | 36dc651643622c1f373dea758d741e7e67129a80ee4cd918cad3239b64082472 |
| Export Value | ARGENTINA_EXPORT_VALUE_INR_USD_2025-26.xlsx | 2,482 | 0fa6ffde5336807030d3d6ebbe7dc28e72ea9c336acf74045f0b280f4f525e04 |
| Export Quantity | ARGENTINA_EXPORT_QUANTITY_VOLUME_2025-26.xlsx | 2,482 | b8eca08a064142ae43aa62964daf72ff7a2f50530d7db018401af4c781b9ff0e |

All four files contain a Data sheet. All nonblank country labels are ARGENTINA.

## Pairing and HS8 QA
- Import: Value 300 rows / 300 unique HS codes; Quantity 300 rows / 300 unique HS codes; exact intersection 300; Value-only 0; Quantity-only 0; duplicates 0; blank HS codes 0; shared-code description mismatches 0; country-label mismatches 0.
- Export: Value 2,482 rows / 2,482 unique HS codes; Quantity 2,482 rows / 2,482 unique HS codes; exact intersection 2,482; Value-only 0; Quantity-only 0; duplicates 0; blank HS codes 0; shared-code description mismatches 0; country-label mismatches 0.
- All rows have nonblank descriptions and country labels. Quantity workbooks have no blank Unit Name values.
- Strict 8-digit numeric HS structure: Import 283/300 (17 non-8-digit); Export 2,442/2,482 (40 non-8-digit). Original source codes retained unchanged. No left-padding, fuzzy matching, parent-code substitution, unit conversion or inferred values.
- Decision: Import pair PASS; Export pair PASS; strict-HS8 PARTIAL. This is not a source-vintage or country FULL_PASS.

## FY2025-26 strict-HS8 annual USD product leaders
Annual USD is the sum of the twelve monthly USD columns. Only exact 8-digit numeric HS codes are included. These are bilateral India–Argentina trade values, not company-level procurement or sales evidence.

### India imports from Argentina — top products
| HS code | Description | Annual USD |
|---|---|---:|
| 15071000 | Crude soya-bean oil, whether or not degummed | 2,848,080,971 |
| 71081290 | Other unwrought gold | 902,062,968 |
| 15121110 | Crude sunflower-seed oil | 817,570,060 |
| 27090010 | Petroleum crude | 110,358,495 |
| 27131110 | Raw petroleum coke for anode-making in aluminium industry | 40,134,549 |
| 44032110 | Saw logs and veneer logs | 24,166,344 |
| 41044100 | Full grains / grain-splits of bovine leather in dry state | 22,587,905 |
| 44032290 | Other | 21,083,636 |
| 10039000 | Other barley | 18,173,961 |
| 27111200 | Liquefied propane | 15,696,960 |

### India exports to Argentina — top products
| HS code | Description | Annual USD |
|---|---|---:|
| 27101944 | Automotive diesel fuel, not containing biodiesel | 176,495,721 |
| 87112029 | Motorcycles, cylinder capacity >75cc and <=250cc | 48,959,143 |
| 38089399 | Other herbicides / anti-sprouting / plant-growth regulators | 41,082,141 |
| 84099941 | Diesel-engine parts for motor vehicles, n.e.s. | 30,540,734 |
| 87113020 | Motorcycles, cylinder capacity >250cc and <=500cc | 27,148,268 |
| 84082020 | Engines of cylinder capacity >250cc | 23,132,496 |
| 87089900 | Other motor-vehicle parts and accessories | 18,545,980 |
| 40117000 | Tyres for agricultural or forestry vehicles and machines | 17,243,480 |
| 39069090 | Other acrylic polymers in primary forms | 14,063,790 |
| 72023000 | Ferro-silico-manganese | 12,720,892 |

## Evidence boundaries and acceptance
- Source-side TIA filter/export receipts, extraction timestamp, mapping classification vintage/revision and effective date were not present in the four workbooks: UNKNOWN / NOT_CAPTURED.
- The bilateral product leaders do not identify the Indian listed-company supplier/customer, executed shipment/contract, revenue/cost exposure, substitution risk, margin impact or market materiality. Issuer link remains NOT_ESTABLISHED.
- No synchronized FX/commodity/sector/NSE/VIX/FPI-DII market panel was captured for this country task. No country score, country rank, 1–5 session edge or stock signal is produced.
- Argentina manifest row updated to FILES_FOUND_PAIRING_PASS; Import and Export pair gates PASS; strict HS8 PARTIAL; source vintage UNKNOWN; issuer link NOT_ESTABLISHED.
- Full fixed-63 comparable matrix remains PARTIAL / NOT_CERTIFIED. This report does not claim completion of the 63-country comparison.

## Next unfinished work
1. Continue the next NOT_INVENTORIED fixed-cohort country with the strongest four-file Library evidence; do not reopen Argentina's unchanged pair audit.
2. Separately resolve official source/filter receipt and FY mapping-vintage evidence.
3. Build issuer transmission only from official annual reports, exchange filings, named supplier/customer disclosures, executed contracts or shipment evidence.
4. Keep synchronized market panel and any composite/ranking blocked until required country and issuer gates pass.

## Invariants
₹0 spend; free official sources only; no paid APIs, no external contact, no CAPTCHA bypass, no fabricated data/timestamps, no forced rankings. Fixed 63-country cohort remains immutable. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 remain unchanged. No production integration or trade trigger.
