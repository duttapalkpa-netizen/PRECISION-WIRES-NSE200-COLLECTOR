# GCR Continuation 387 — Research Verification 76 Part 4 / Mongolia four-file HS8 trade and listed-issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Country: Mongolia (MNG)
Period label in workbooks: FY2025-26

## 1. Preflight and duplicate control
- Reopened the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 HS8 trade inventory before selection.
- Existing Mongolia BOP work C179/C190/C191/C221/C222/C234/C235 is a separate national portfolio-flow source gate. It remains PARTIAL / NOT PASS with portfolio asset/liability observations and vintage not captured. The known PxWeb/API retrieval routes are closed for repeat through the same retrieval surface. No BOP route was retried and no IMF panel/cohort was rebuilt.
- The fixed-63 trade inventory had MNG as NOT_INVENTORIED, not previously trade-audited. Four exact Library workbooks were found and selected as the next eligible trade overlay country.
- No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A-E, IPO-PLX V2.0, weights, trade gates or workflows were changed.

## 2. Library files and raw-byte integrity
| Direction / layer | Library filename | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | MONGOLIA_IMPORT_HS8_VALUE.xlsx | 10 | 8,318 | c214e190dbcb4e5d9984f7dec1a84c766b6826080452ab4778bdbe9f45417693 |
| Import quantity | MONGOLIA_IMPORT_HS8_QUANTITY.xlsx | 10 | 7,848 | 570d2d7dae1863d2e91fe9cc6e437e352a071c6cf39d8f7b07b728dbd1a0fee0 |
| Export value | MONGOLIA_EXPORT_HS8_VALUE.xlsx | 476 | 65,548 | c49351f7355c62ebb65360c4a1a8c1525db5fdca5e84c08a7add32d30b03e3c8 |
| Export quantity | MONGOLIA_EXPORT_HS8_QUANTITY.xlsx | 476 | 47,217 | ff028b6d75eb0e20da3d2e31cf82c8615704c5cc7e43342700ee445b19054e78 |

## 3. Pairing and strict HS8 QA
- Import value/quantity: exact HS-string keys in identical ordered rows; 10/10 matched; 0 unmatched either side; 0 duplicate codes; 0 shared-code description mismatches; 0 country-label mismatches. All 10 codes are exactly eight numeric digits. Quantity units: KGS 7, NOS 3; no blank units.
- Export value/quantity: exact HS-string keys in identical ordered rows; 476/476 matched; 0 unmatched either side; 0 duplicate codes; 0 shared-code description mismatches; 0 country-label mismatches. Strict numeric HS8: 464/476. Twelve seven-digit source strings remain exceptions and are not padded or fuzzy-matched. Export quantity has 2 blank Unit Name values; remaining units: KGS 310, NOS 153, SQM 10, PRS 1.
- Pairing gate: PASS for both directions. Strict-HS8 gate: Import 10/10 PASS; Export PARTIAL (464/476; 12 non8 exceptions). No code normalization, unit conversion, parent-code substitution or aggregation across heterogeneous units.

## 4. Period coverage and value totals — important limitation
- Import value workbook contains 11 monthly USD columns (May 2025 through March 2026 as represented in the file); April-2025-26 is absent. The workbook contains only 10 HS rows. Sum of the 11 displayed monthly USD columns is USD 1,125,534. This is an observed workbook sum only, NOT a full-FY import total.
- Export value workbook contains 12 monthly USD columns (April 2025 through March 2026). Sum of the displayed monthly USD columns is USD 35,760,776. This is a workbook sum, not an independently source-vintage-verified national annual total.
- Export non8 rows = 12, aggregate displayed USD = USD 171,643. Strict-HS8 export rows account for USD 35,589,133.
- Do not compare these workbook sums as if they were fully reconciled to calendar-2025 Embassy figures: the period basis differs, import April is absent, and the source filter/receipt and extract vintage are unknown.
- Official Embassy of India Ulaanbaatar / MEA brief (data attributed to Mongolia NSO) gives calendar-2025 India's exports to Mongolia USD 99.332m, imports USD 1.480m, total USD 100.812m. This is a separate calendar-year benchmark only, not a validation of these FY-labelled workbook rows. Source: https://audit.eoimongolia.gov.in/pages/MTY4 and MEA-sourced guide https://www.diplo.in/guides/mongolia/trade-and-investment.

## 5. HS8 product leaders in the Library workbooks
### India imports from Mongolia — 11-month displayed subtotal, not annual
| HS8 | Description | USD subtotal |
|---|---|---:|
| 51022010 | Goat hair (other than Angora) | 808,862 |
| 51021190 | Other wool/hair (source description: “OTHERS”) | 169,041 |
| 51051000 | Carded wool | 96,726 |
| 84733030 | Parts/accessories of printed circuit boards | 33,038 |
| 90142000 | Aeronautic/space navigation instruments | 10,251 |
| 84314990 | Parts of machinery of headings 8426/8429/8430 | 3,712 |
| 84099949 | Other diesel/semi-diesel engine parts | 2,615 |
| 51072090 | Other woollen yarn | 1,016 |
| 85391000 | Sealed-beam lamp units | 168 |
| 38089299 | Other fungicides | 105 |

The import rows are dominated by animal hair/wool codes (51022010, 51021190, 51051000, 51072090). Given only 10 rows and 11 months, this is not a complete country import basket.

### India exports to Mongolia — 12-month displayed workbook sum
| HS8 | Description | USD |
|---|---|---:|
| 84021100 | Water-tube boilers, steam production >45 t/hour | 12,429,366 |
| 84162000 | Other furnace burners, including combination burners | 4,070,169 |
| 30049099 | Other retail medicines | 2,681,118 |
| 87041010 | Off-highway dumpers, specified weight/payload | 2,104,211 |
| 19053100 | Sweet biscuits | 1,267,550 |
| 73053190 | Other longitudinally welded tubes/pipes | 1,183,510 |
| 30024129 | Other vaccines/biological preparations (source description: “OTHER”) | 602,322 |
| 82071900 | Other rock-drilling/earth-boring tools and parts | 531,536 |
| 30049011 | Ayurvedic medicaments | 476,576 |
| 73063090 | Other welded circular non-alloy steel tubes/pipes | 437,479 |
| 30024123 | Measles, mumps and rubella vaccine | 414,940 |
| 84295100 | Front-end shovel loaders | 353,370 |

The largest recorded export concentration is industrial boiler/burner equipment (HS 84021100 + 84162000 = USD 16,499,535, about 46.1% of the workbook's USD 35.761m export sum). This is a trade-pattern observation, not issuer revenue attribution.

## 6. Listed Indian issuer / country / product linkage gate
- **No issuer-to-exact-HS8 shipment attribution is established by the four workbooks.** The files do not name exporters, manufacturers, consignees, invoice IDs or shipment-level counterparties.
- Thermax Limited is a listed Indian industrial energy/boiler company and its official materials confirm boiler/industrial-energy capability and broad international business, but the reviewed official material does not establish a Mongolia shipment or contract corresponding to HS 84021100 or 84162000. Therefore Thermax is a product-capability research lead only; exact HS8 issuer link = NOT_ESTABLISHED. Sources: https://www.thermaxglobal.com/annual-reports/digital-annual-report-2025-26/message-from-the-md-and-ceo.html and https://www.thermaxglobal.com/annual-reports/digital-annual-report-2025-26/geographical-presence.html.
- Mahindra & Mahindra's official global-presence page lists Mongolia under Farm Equipment / Sales, and the Mongolian Embassy records discussion of potential Mahindra/Tata vehicle cooperation. This is country-level commercial presence / opportunity context only. It does not prove the HS 87041010 off-highway dumper export was supplied by Mahindra; exact HS8 issuer link = NOT_ESTABLISHED. Sources: https://www.mahindra.com/our-businesses/global-presence and https://delhi.embassy.mn/post/4686.
- Embassy of India trade brief identifies mining machinery, medicines, mechanical/auto parts and steel pipes/tubes among major Indian exports; it does not attribute the listed HS8 workbook lines to named Indian listed issuers. Source: https://www.diplo.in/guides/mongolia/trade-and-investment.
- No listed issuer has been assigned Mongolia's goat-hair/wool imports. No revenue, order book, margin, stock signal or capital-flow inference is made.

## 7. Source-vintage / provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | All four exact filenames and workbook bytes retrieved |
| Import value/quantity pairing | PASS | 10/10 exact HS-key alignment |
| Export value/quantity pairing | PASS | 476/476 exact HS-key alignment |
| Import strict HS8 | PASS | 10/10 exact 8-digit numeric strings |
| Export strict HS8 | PARTIAL | 464/476; 12 seven-digit exceptions retained |
| Monthly coverage | PARTIAL | Import April absent; only 10 import product rows |
| Source receipt/filter/query parameters | UNKNOWN | Not present in files/context |
| Extraction timestamp | UNKNOWN | Not present in files/context |
| Effective HS mapping vintage | UNKNOWN | Not present in files/context |
| Exporter/consignee shipment attribution | UNKNOWN | No transaction-level identifiers |
| Listed issuer exact-HS8 link | NOT_ESTABLISHED | Capability/country presence is not shipment proof |
| MNG national BOP dual-leg validation | BLOCKED / PARTIAL / NOT PASS | Separate prior workstream C179–C235; not altered here |
| Country FULL_PASS / GCR ranking / trade signal | NOT_AUTHORIZED | Multiple gates remain open |

## 8. Exact next action
1. Seek a distinct, auditable official/Library import extract that includes the missing April month and the full import product set; do not pad or infer missing data.
2. Obtain the official export filter receipt, query parameters, extract timestamp and effective HS mapping vintage for all four files.
3. Search official company filings/annual reports and contract disclosures for named Mongolia counterparties and exact products; keep all links at country/product-capability level until shipment/contract evidence is found.
4. Continue the fixed-63 country queue with the next NOT_INVENTORIED member only after fresh Library and GitHub preflight. No ranking or aggregation until the registered country gates and comparable coverage pass.

## 9. Integrity and constraints
- Raw SHA-256 values above were computed from the exact Library workbook bytes after materialization.
- No data rows were modified. Seven-digit HS strings were retained unchanged.
- ₹0 spend; no paid APIs; no external contact; no production integration; no workflow dispatch.
- Fixed 63-country denominator retained. UNKNOWN is neither PASS nor FAIL.
