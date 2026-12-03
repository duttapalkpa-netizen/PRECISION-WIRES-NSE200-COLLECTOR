# GCR Continuation 409 — Paraguay (PRY) two-workbook four-tab HS8 trade and listed issuer-product gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C408 Panama.
- C404–C408 accepted work reused; no repeat.
- Paraguay (PRY) was next NOT_INVENTORIED. Two workbooks were found, each with Combined_Value_Qty, Value, Quantity and Validation tabs. Logical Value/Quantity pairs are audited independently.

## 2. Library files and raw-byte integrity
| Direction | Workbook | Value/Quantity rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import | PARAGUAY_IMPORT_HS8.xlsx | 48 / 48 | 16,119 | 16024325921108c6169481323973c0398dc5bacc1c6f8e9d41503515a5c31ebf |
| Export | PARAGUAY_EXPORT_HS8.xlsx | 1,190 / 1,190 | 221,762 | 681436d7d0a8e46484185656e45cd423adda5318ad694cc0371d26e484778146 |

## 3. Exact pairing and strict-HS8 QA
- Import Value/Quantity exact ordered HS string, description and country sequence: 48/48. Export: 1,190/1,190. Zero unmatched, duplicate codes or blank descriptions.
- Import strict numeric HS8: 48/48 PASS. Export: 1,186/1,190 PARTIAL; four non8 source strings remain unchanged and sum USD346,527. No padding or fuzzy join.
- Quantity Unit Name blanks: Import 0; Export 2. Other units are heterogeneous; no cross-unit aggregation.
- Workbook Validation tabs independently record Import 48 paired rows / zero unpaired / 48 HS8 / zero non8; Export 1,190 paired / zero unpaired / 1,186 HS8 / four non8.
- **Additional description integrity defect:** Export HS8 38089362 is labelled “PETHIDINE(INN) INTERMEDIATE AND ITS SALT” (USD12,948,889). Official tariff sources classify 38089362 under heading 3808, herbicides/anti-sprouting/plant-growth regulators, goods specified in supplementary note 8; the official DPIIT mapping places pethidine intermediate under 29333326, not 38089362. Do not silently correct the workbook or assign this row to a pharma/UPL product. Keep the code as received and flag the code-description conflict for source correction. Sources: https://www.fundraksha.com/hsn/hsn-38089362 and https://www.dpiit.gov.in/static/uploads/2025/10/bd3c8880efbc57154bbde5915e04644f.pdf.

## 4. FY2025-26 values and official reconciliation
| Direction | Workbook USD | Strict-HS8 subtotal | Non8 subtotal |
|---|---:|---:|---:|
| India imports from Paraguay | 26,258,570 | 26,258,570 | 0 |
| India exports to Paraguay | 188,221,167 | 187,874,640 | 346,527 |
| Combined | 214,479,737 | — | — |

Embassy of India Asunción reports FY2025-26 exports USD188.22m, imports USD26.26m and total trade USD214.48m. The workbook totals reconcile at rounded level. Source: https://www.eoiasuncion.gov.in/bilateral-brief.php.

## 5. Largest strict-HS8 imports from Paraguay
| HS8 | Product | USD |
|---|---|---:|
| 76020010 | Aluminium scrap | 7,467,344 |
| 72044900 | Other waste and scrap | 6,341,622 |
| 74040012 | Copper scrap | 2,831,402 |
| 85459090 | Other electrical carbon/graphite articles | 2,387,152 |
| 33012990 | Other essential oils | 2,061,676 |
| 72042190 | Stainless-steel waste and scrap | 1,352,365 |
| 15200000 | Crude glycerol | 1,137,153 |
| 41041100 | Bovine leather, wet-blue | 848,378 |
| 78020010 | Lead scrap | 500,857 |
| 33012936 | Petitgrain oil | 262,647 |

Imports are concentrated in scrap metals, essential oils, glycerol and leather; no named Indian importer is identified by the workbook.

## 6. Largest strict-HS8 exports to Paraguay
| HS8 | Product / source description | USD |
|---|---|---:|
| 38089260 | Fungicides — goods specified in Supplementary Note 5 | 13,614,563 |
| 87033191 | Diesel passenger cars, engine ≤1,500cc | 13,111,604 |
| 38089362 | Description conflict: workbook says pethidine intermediate; official code is a Chapter 38 herbicide line | 12,948,889 |
| 67030010 | Human hair, dressed or worked | 7,948,998 |
| 87032291 | Passenger cars, spark ignition 1,000–1,500cc | 7,912,469 |
| 29372900 | Other steroidal hormones and derivatives | 6,565,777 |
| 29339990 | Other heterocyclic compounds | 4,414,724 |
| 52094200 | Denim | 3,811,412 |
| 76012020 | Alloyed aluminium billets | 3,731,950 |
| 40117000 | Tyres of a kind used on agricultural/forestry vehicles and machines | 3,665,488 |
| 87112029 | Motorcycles 75–250cc | 3,173,879 |
| 38089299 | Other fungicides | 3,067,942 |
| 30049099 | Other retail medicines | 3,046,604 |

The 38089362 line is numerically strict HS8 but its description conflicts with the official tariff classification; it is quarantined from product/issuer mapping until the source is corrected.

## 7. Listed Indian issuer / product relevance
### UPL Limited (NSE UPL; BSE 512070) — fungicide product-country exposure
- Embassy of India Asunción identifies UPL as an Indian company with presence in Paraguay and states UPL sells agrochemicals there. Source: https://www.eoiasuncion.gov.in/bilateral-brief.php.
- UPL's official annual-report disclosure lists UPL Paraguay S.A. as a crop-protection subsidiary with 78% equity interest (FY2022-23 subsidiary schedule). Source: https://nsearchives.nseindia.com/corporate/UPL_14082023183355_UPLAR2023.pdf.
- UPL official listing information confirms NSE symbol UPL and BSE scrip code 512070. Source: https://www.upl-ltd.com/investors/shareholder-center/listing-information.
- Strict-HS8 fungicide lines 38089260 + 38089299 total USD16,682,505. This is a verified listed-issuer/country/product-category relationship, not proof that UPL exported these exact lines. No exporter/invoice/consignee allocation is in the workbook.
- Do NOT map the USD12.949m 38089362 description-conflict line to UPL or pharmaceutical products.

### Mahindra & Mahindra Limited (NSE M&M; BSE 500520) — vehicle/tractor channel
- Embassy of India identifies Mahindra as present in Paraguay. Official Mahindra Paraguay site states Automotor S.A. became official representative in July 2025 and lists vehicles and tractors. Sources: https://mahindra.com.py/nosotros/ and https://mahindra.com.py/tractores/.
- The workbook contains tractor HS8701 exports totalling USD3,658,626 across multiple codes. This verifies product-category/country channel relevance only; exact exporter or Mahindra shipment attribution is NOT_ESTABLISHED.
- Passenger-car export lines are not assigned to Mahindra; no exact company shipment evidence.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Two country workbooks found | PASS | Import/Export with Value, Quantity, Combined, Validation tabs |
| Import Value/Quantity pairing | PASS | 48/48 exact |
| Export Value/Quantity pairing | PASS | 1,190/1,190 exact |
| Import strict HS8 | PASS | 48/48 |
| Export strict HS8 | PARTIAL | 1,186/1,190; four non8 |
| Blank descriptions | PASS | Zero |
| Blank quantity units | PARTIAL | Export 2; Import 0 |
| Code-description integrity | PARTIAL | HS38089362 description conflicts with official tariff classification |
| Aggregate FY25-26 check | PASS | Embassy 188.22m exports / 26.26m imports |
| Source receipt/filter/query parameters | UNKNOWN | Not present |
| Extraction timestamp | UNKNOWN | Not present |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| UPL product-country relation | VERIFIED | Listed UPL; Paraguay subsidiary and agrochemical presence; fungicide product lines |
| M&M product-country relation | VERIFIED | Listed M&M; Paraguay vehicle/tractor channel |
| Exact exporter/shipment allocation | NOT_ESTABLISHED | No exporter, importer, invoice or consignee IDs |
| Country FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED | Non8, blank units, description conflict, provenance and shipment allocation open |

## 9. Next action
- Keep PRY at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Obtain official correction/source receipt for HS38089362 description; retain original unchanged until confirmed.
- Obtain exporter/consignee/invoice-level evidence before assigning UPL or Mahindra any workbook value.
- Continue next fixed-63 NOT_INVENTORIED member, Romania (ROU), after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
