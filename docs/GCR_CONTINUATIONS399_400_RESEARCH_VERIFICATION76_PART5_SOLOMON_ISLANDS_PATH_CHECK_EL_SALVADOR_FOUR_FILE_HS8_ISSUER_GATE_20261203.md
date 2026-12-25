# Research Verification 76 — Part 5 / GCR Continuations 399–400: Solomon Islands path check and El Salvador four-file HS8 audit
Date: 2026-12-03 (Asia/Kolkata)

## 1. Preflight and duplicate prevention
- Reopened the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 manifest. The current inventory already contains accepted work C388–C398; no unchanged QA was repeated.
- Fixed-63 cohort remains 63 countries. At the preflight snapshot, 9 countries remained NOT_INVENTORIED; next was SLB Solomon Islands, followed by SLV El Salvador.
- Existing Angola C388 path check and Albania C389 four-file audit were reused from the current GitHub ledger. Existing BDI/BIH/BLZ/BOL/COL/CPV/DOM work C390–C398 was also reused; no duplicate work was initiated.

## 2. C399 — Solomon Islands (SLB) bounded path check
- Ran country-specific semantic Library searches for Solomon Islands import/export HS8 value/quantity files.
- Recursively inspected the known trade roots /DGCIS Trade Data, /Trade Data, /Trade_Data, and /TradeData; no Solomon Islands country file or folder was surfaced in those inspected roots.
- Status is PATH_CHECKED only. This does NOT mean no trade exists or that the entire Library is empty of possible aliases. Reopen only on a new country file/folder, source receipt or distinct path.

## 3. C400 — El Salvador (SLV) four-file inventory and raw integrity
Four Library workbooks were found and materialized:
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | EL_SALVADOR_IMPORT_HS8_VALUE.xlsx | 31 | 11,466 | 07880ef9294ac412462573bd07372d57f22f86ee4f9a58540c27365ca70b1df7 |
| Import quantity | EL_SALVADOR_IMPORT_HS8_QUANTITY.xlsx | 31 | 10,011 | e48d267b8878c5eef8810c96367916d3aa0dd5a2ec7da9d4d86d176dffca3b99 |
| Export value | EL_SALVADOR_EXPORT_HS8_VALUE.xlsx | 1,087 | 154,603 | b2c139f335da30abba58c462856674ad247f69c1e4b40505e32e12af944742a1 |
| Export quantity | EL_SALVADOR_EXPORT_HS8_QUANTITY.xlsx | 1,087 | 101,286 | 4e96de572e3ec32de56516290fb2fd008edefb18b9335025a700e1f8a426396d |

## 4. Exact pair and strict-HS8 QA
- Import value/quantity: 31/31 exact HS-string matches; 0 unmatched; 0 duplicate codes; 0 description mismatches; 0 country-label mismatches; 0 blank units.
- Export value/quantity: 1,087/1,087 exact HS-string matches; 0 unmatched; 0 duplicate codes; 0 description mismatches; 0 country-label mismatches; 2 blank Unit Name rows (HS99930010 SAMPLES and HS99930090 SPECIAL TRANSACTIONS N.E.S.).
- Strict numeric HS8: import 31/31; export 1,077/1,087. Ten seven-digit source strings remain unmodified: 9071090, 9042219, 8045029, 7129020, 9109912, 7122000, 9109911, 8062010, 9093129, 8102000. No padding, fuzzy matching, parent-code substitution or inferred corrections.
- Pairing gate PASS both directions; strict-HS8 gate Import PASS / Export PARTIAL.

## 5. Workbook values and official aggregate reconciliation
The 12 monthly USD columns (April 2025–March 2026) sum to:
- India imports from El Salvador: USD 3.899354m.
- India exports to El Salvador: USD 184.421340m.
- Combined workbook monthly sum: USD 188.320694m.
- Export non-HS8 lines account for USD 0.459736m; strict-HS8 export lines account for USD 183.961604m.

Official Embassy of India Guatemala / DGCIS-DGFT FY2025-26 country table reports El Salvador exports USD164.59m, imports USD3.60m, total USD168.19m. Therefore the workbook monthly sums exceed the official benchmark by USD19.831340m (12.05%) on exports and USD0.299354m (8.32%) on imports; combined difference USD20.130694m (11.97%). This is a material unresolved reconciliation exception. Do not treat the workbook's 12-month totals as verified national annual trade totals or overwrite them with Embassy figures. The official figures are a comparison benchmark only.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage are not present in the files and remain UNKNOWN.

## 6. Leading HS8 product patterns in the workbooks
### India imports from El Salvador — top HS8 by 12-month displayed USD
| HS8 | Description | USD |
|---|---|---:|
| 76020010 | Aluminium scrap | 1,072,318 |
| 47071000 | Unbleached kraft/corrugated paper waste and scrap | 909,517 |
| 47079000 | Other paper waste and scrap | 441,599 |
| 74040012 | Copper scrap | 372,796 |
| 44034200 | Teak | 154,093 |
| 85319000 | Parts of signalling/traffic-control equipment | 144,012 |
| 47072000 | Other bleached paper waste/scrap | 122,320 |
| 33012990 | Other essential oils/resinoids | 109,138 |
| 33013099 | Other resinoids | 103,328 |
| 90183100 | Syringes, with or without needles | 97,529 |

### India exports to El Salvador — top HS8 by 12-month displayed USD
| HS8 | Description | USD |
|---|---|---:|
| 87112029 | Motorcycles >75cc to <=250cc | 28,981,994 |
| 30049099 | Other retail medicines | 13,907,094 |
| 21011110 | Flavoured instant coffee | 9,479,806 |
| 69072100 | Ceramic tiles, water absorption <=0.5% | 8,944,000 |
| 87032199 | Passenger cars, spark-ignition <1,000cc | 7,274,066 |
| 72106100 | Flat-rolled steel coated with aluminium-zinc alloys | 6,024,853 |
| 87032291 | Passenger cars, 1,000–1,500cc | 5,295,083 |
| 84295900 | Other mechanical shovels/excavators/loaders | 4,897,392 |
| 87112019 | Scooters >75cc to <=250cc | 3,900,116 |
| 30049079 | Other antihypertensive medicines | 3,175,705 |
| 30021290 | Other immunological products | 3,046,806 |
| 87032191 | Passenger cars <=1,000cc | 2,960,802 |
| 30049069 | Other NSAID/analgesic/antipyretic medicines | 2,413,741 |
| 76051100 | Non-alloy aluminium wire >7mm | 2,371,471 |
| 30049049 | Other anticancer drugs | 2,328,144 |

## 7. Listed Indian issuer / product linkage
- **TVS Motor Company (NSE: TVSMOTOR)**: its official El Salvador market page identifies local distributor Moto Premium and lists motorcycles including 99.7cc, 124.76cc, 159.7cc, 177.4cc and 197.75cc models. This supports a listed-issuer / country / motorcycle-product presence, with product engine capacity overlapping the broad HS87112029 and scooter HS87112019 bands. It does not identify the HS8 export consignments or attribute the workbook USD28.982m motorcycle line to TVS.
- **Bajaj Auto (NSE: BAJAJ-AUTO)**: official El Salvador market site lists Pulsar/Discover/Boxer motorcycles in 124–249cc classes and a local distributor. This also supports country/product presence in the relevant capacity range, not shipment-level attribution.
- Exact HS8 exporter/shipper attribution remains NOT_ESTABLISHED for both TVS and Bajaj. No company revenue, market share, order book, margin or stock signal is inferred from the national HS8 totals.
- No listed issuer is assigned to the aluminium/paper/copper scrap import lines or to the pharma, car, tile and coffee exports without named shipment/contract evidence.

## 8. Acceptance matrix
| Gate | Result |
|---|---|
| Four Library files found | PASS |
| Import exact pairing | PASS 31/31 |
| Export exact pairing | PASS 1,087/1,087 |
| Import strict HS8 | PASS 31/31 |
| Export strict HS8 | PARTIAL 1,077/1,087 |
| Export blank units | OPEN 2 rows |
| FY25-26 official aggregate reconciliation | OPEN / MATERIAL MISMATCH |
| Source filter receipt / extraction timestamp / HS mapping vintage | UNKNOWN |
| Country-product listed issuer presence | VERIFIED for TVS and Bajaj motorcycle product presence |
| Exact listed issuer-to-HS8 shipment | NOT_ESTABLISHED |
| Country FULL_PASS / GCR composite / rank / stock signal | NOT_AUTHORIZED |

## 9. Next actions and safeguards
1. Obtain original DGCIS/TradeStat extraction receipt, query/filter parameters and exact extraction timestamp for all four El Salvador files; reconcile the USD19.831m export and USD0.299m import differences with the official FY2025-26 Embassy table.
2. Recover official source mapping for the ten seven-digit HS strings and two blank quantity units; do not pad codes or impute units.
3. Seek public issuer filings, customer/contract disclosures or shipment-level data to attribute motorcycle HS8 lines to TVS/Bajaj; until then keep attribution NOT_ESTABLISHED.
4. Continue with the next fixed-63 NOT_INVENTORIED country, Tajikistan (TJK), after fresh preflight.

## 10. Integrity
- Raw SHA-256 captured from exact Library bytes. Source data rows were not edited.
- ₹0 spend, no paid APIs, no external contact, no workflow dispatch, no production changes.
- CORE-672, engines A–E, production selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 remain untouched. UNKNOWN is neither PASS nor FAIL.
