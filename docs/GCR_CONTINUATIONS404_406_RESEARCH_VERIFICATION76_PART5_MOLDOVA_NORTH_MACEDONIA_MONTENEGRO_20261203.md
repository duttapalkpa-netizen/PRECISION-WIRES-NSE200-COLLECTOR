# Research Verification 76 — Part 5 / GCR Continuations 404–406: Moldova path check, North Macedonia HS8 audit, Montenegro path check
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight / duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C403 Morocco.
- C404 Moldova (MDA), C405 North Macedonia (MKD), C406 Montenegro (MNE) were the next three members.
- Moldova and Montenegro received bounded path checks; North Macedonia had two country workbooks and was audited.

## 2. C404 Moldova and C406 Montenegro
| Continuation | Country | Result |
|---|---|---|
| C404 | Moldova (MDA) | Exact-name/title and semantic Library searches found no country-specific Import/Export HS8 files; /MOLDOVA and /Moldova paths not found. PATH_CHECKED only. |
| C406 | Montenegro (MNE) | Exact-name/title and semantic Library searches found no country-specific files; /MONTENEGRO and /Montenegro paths not found. A semantically surfaced generic export workbook was inspected and its Country Name rows were KAZAKHSTAN, so it was rejected as unrelated. PATH_CHECKED only. |

PATH_CHECKED is a bounded Library discovery status, not proof of no trade, zero trade or FULL_PASS.

## 3. C405 North Macedonia — exact files and raw-byte integrity
| Direction | Library workbook | Tabs | Rows | Bytes | SHA-256 |
|---|---|---|---:|---:|---|
| Import | Macedonia_IMPORT_HS8.xlsx | VALUE_INR_USD + QUANTITY + AUDIT | 79 / 79 | 23,033 | 900bad3134668d5a44586267a10f80da5c0b2c6d1f7b2ee98db59684f41f0c9a |
| Export | Macedonia_EXPORT_HS8.xlsx | VALUE_INR_USD + QUANTITY + AUDIT | 479 / 479 | 109,921 | f4ab189e44f3977afb05478dcdc2527bfecb75b5a9095e31edefc6bb610d7460 |

## 4. Exact pairing and HS8 gate
- Import VALUE/QUANTITY ordered HS sequence, descriptions and country labels match 79/79; zero unmatched, duplicates, blank descriptions. Export sequence, descriptions and country labels match 479/479; zero unmatched, duplicates, blank descriptions.
- **Critical source defect:** Import workbook AUDIT explicitly says two seven-digit numeric codes were padded with leading zero: 9096149 → 09096149 and 9096240 → 09096240. These are not accepted as strict HS8 because the original raw code strings were altered upstream. Both rows remain quarantined; their combined value is USD5,959. Verified strict import HS8 = 77/79; export strict HS8 = 479/479.
- Quantity Unit Name blank: Import 1; Export 1. Other units are heterogeneous and are not aggregated.
- Source country label is MACEDONIA in all rows; retained as the source alias for fixed-cohort North Macedonia (MKD), not silently rewritten.
- Both files contain 12 monthly USD columns (April 2025–March 2026).

## 5. FY2025-26 trade totals and official reconciliation
| Direction | Workbook USD sum | Strict-HS8 accepted subtotal |
|---|---:|---:|
| India imports from North Macedonia | 1,357,438 | 1,351,479 |
| India exports to North Macedonia | 31,166,938 | 31,166,938 |
| Combined | 32,524,376 | — |

Embassy of India Sofia's North Macedonia brief (August 2026) reports FY2025-26 exports USD31.17m, imports USD1.36m, total USD32.53m. This closely reconciles to workbook sums at rounded level. Source: https://www.indembsofia.gov.in/page/brief-on-india-north-macedonia-relations/.

## 6. Strict-HS8 product leaders
### India imports from North Macedonia
| HS8 | Product | USD |
|---|---|---:|
| 87089500 | Safety airbags with inflator system; parts | 393,667 |
| 86072100 | Air brakes and parts | 180,940 |
| 87089200 | Silencers and exhaust pipes | 135,832 |
| 85011011 | Micromotors, output ≤37.5 W | 69,989 |
| 90031100 | Plastic frames and mountings | 67,321 |
| 85322400 | Multilayer ceramic fixed capacitors | 57,750 |
| 87089300 | Clutches and parts | 44,892 |
| 85459090 | Other electrical carbon/graphite articles | 37,187 |
| 86079920 | Tramway parts | 34,542 |
| 73079990 | Other non-galvanised pipe fittings | 34,076 |

### India exports to North Macedonia
| HS8 | Product | USD |
|---|---|---:|
| 29419090 | Other antibiotics | 6,968,142 |
| 30042019 | Other cephalosporins and derivatives | 3,765,875 |
| 87019300 | Tractors, engine power >37 kW to ≤75 kW | 2,281,421 |
| 72023000 | Ferro-silico-manganese | 1,839,898 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 1,122,387 |
| 30049099 | Other retail medicines | 868,925 |
| 87019200 | Tractors, engine power >18 kW to ≤37 kW | 687,291 |
| 29420090 | Other organic compounds | 663,326 |
| 85389000 | Other parts of heading 8538 | 637,805 |
| 86079990 | Other railway parts | 620,181 |

## 7. Listed Indian issuer / product relevance
- **Mahindra & Mahindra Ltd. (NSE M&M; BSE 500520)** is a listed Indian issuer. NSE filing confirms the symbol and scrip code: https://nsearchives.nseindia.com/corporate/Pooja_05112026130154_Outcome5Nov.pdf.
- Mahindra's official farm-equipment site for Macedonia says Mahindra tractors are sold and distributed through Evro Stil DOO in Bitola: https://www.mahindrafarmequipment.com/macedonia/.
- The workbook records HS87019300 and HS87019200 tractor exports totalling USD2,968,712, about 9.53% of India exports to North Macedonia. Embassy brief also lists agricultural/forestry tractors among India's main exports to North Macedonia: https://www.indembsofia.gov.in/page/brief-on-india-north-macedonia-relations/.
- This verifies a listed-issuer/country/product channel at category level. It does NOT prove the two HS8 export rows were shipped by Mahindra or quantify Mahindra revenue; no exporter/invoice/consignee allocation is in the workbook.
- Pharmaceuticals (antibiotics and cephalosporins) are large export categories, but no exact listed Indian issuer shipment attribution is established by reviewed sources.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Both workbooks found | PASS | Import and Export workbooks with VALUE/QUANTITY/AUDIT tabs |
| Import exact pairing | PASS | 79/79 exact sequence |
| Export exact pairing | PASS | 479/479 exact sequence |
| Import strict HS8 | PARTIAL | 77/79 verified; two source codes already padded |
| Export strict HS8 | PASS | 479/479 eight-digit strings |
| Blank descriptions / country labels | PASS | Zero |
| Blank quantity units | PARTIAL | One in each direction |
| Aggregate total cross-check | PASS | Embassy rounded FY25-26 totals match |
| Source query/filter receipt | UNKNOWN | Not supplied |
| Extraction timestamp | PARTIAL | Export AUDIT includes source filenames with 2026-12-01 timestamps; import AUDIT lacks source filenames |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Mahindra product-country relationship | VERIFIED | Official distributor/channel evidence |
| Exact Mahindra shipment attribution | NOT_ESTABLISHED | No exporter/invoice/consignee IDs |
| Country FULL_PASS / trade score / stock signal | NOT_AUTHORIZED | Import padding defect, blank units, provenance and shipment attribution gates remain open |

## 9. Next action
- Keep MKD at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Recover the two original import code strings from an unmodified source export or official receipt; do not infer/pad.
- Obtain source filter receipt and effective HS mapping vintage; seek exporter/invoice/consignee evidence before assigning tractor exports to Mahindra.
- Continue next fixed-63 NOT_INVENTORIED member after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
