# Research Verification 76 — Part 5 / GCR Continuation 390: El Salvador four-file HS8 trade and listed-issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate control
- Reopened the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 HS8 trade inventory before selecting the next eligible country.
- C388 Angola (AGO) bounded path check and C389 Albania (ALB) four-file trade audit are already recorded in `docs/GCR_CONTINUATIONS388_389_RESEARCH_VERIFICATION76_PART5_ANGOLA_PATH_CHECK_ALBANIA_FOUR_FILE_HS8_ISSUER_GATE_20261203.md`; no repeat was performed.
- Current queue's next NOT_INVENTORIED country was SLV El Salvador. Four exact-named Library files were located and selected.
- No changes to CORE-672, Engines A-E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0, weights, trade gates or workflow dispatch.

## 2. Library files and raw-byte integrity
| Direction / layer | File | Product rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | EL_SALVADOR_IMPORT_HS8_VALUE.xlsx | 31 | 11,466 | 07880ef9294ac412462573bd07372d57f22f86ee4f9a58540c27365ca70b1df7 |
| Import quantity | EL_SALVADOR_IMPORT_HS8_QUANTITY.xlsx | 31 | 10,011 | e48d267b8878c5eef8810c96367916d3aa0dd5a2ec7da9d4d86d176dffca3b99 |
| Export value | EL_SALVADOR_EXPORT_HS8_VALUE.xlsx | 1,087 | 154,603 | b2c139f335da30abba58c462856674ad247f69c1e4b40505e32e12af944742a1 |
| Export quantity | EL_SALVADOR_EXPORT_HS8_QUANTITY.xlsx | 1,087 | 101,286 | 4e96de572e3ec32de56516290fb2fd008edefb18b9335025a700e1f8a426396d |

## 3. Exact pair and HS8 QA
- Import value/quantity exact HS-string key join: 31/31; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Strict numeric 8-digit codes: 31/31. Import quantity unit distribution: KGS 19, NOS 11, CBM 1; no blank units or descriptions.
- Export value/quantity exact HS-string key join: 1,087/1,087; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Strict numeric 8-digit codes: 1,077/1,087. Ten seven-digit code strings retained unchanged; no padding, fuzzy join or parent-code substitution.
- Export quantity unit distribution: KGS 726, NOS 314, SQM 27, CTM 7, MTR 5, PRS 2, KG 2, whitespace-only blank 2, TON 1, CRT 1. Two blank/whitespace Unit Name values remain unresolved; no unit inference or aggregation across units.
- All four workbooks expose 12 monthly columns (April 2025 through March 2026). No annual total row is present; annual workbook sums below are calculated from the 12 displayed monthly USD/INR columns.

## 4. Workbook values and official aggregate reconciliation
- Import 12-month row-sum: USD 3,899,354; INR 346,670,907, i.e. USD 3.899354m / INR 34.667091 crore.
- Export 12-month row-sum: USD 184,421,340; INR 16,342,595,288, i.e. USD 184.421340m / INR 1,634.259529 crore.
- Combined workbook row-sum: USD 188.320694m.
- Embassy of India Guatemala/El Salvador/Honduras official country page, citing DGCIS and DGFT financial-year statistics, reports El Salvador FY2025-26 exports USD164.59m, imports USD3.60m, total USD168.19m. The Library workbook row-sums exceed this benchmark: export +USD19.831340m (~12.05%); import +USD0.299354m (~8.32%); combined +USD20.130694m (~11.97%).
- This is a material unresolved aggregate mismatch. Do not label the workbook sums as reconciled national totals or use them for cross-country rank/score. Preserve workbook monthly values as observed; source filter/query receipt, extraction timestamp, effective HS mapping vintage and reason for the aggregate difference remain UNKNOWN.
- Official source: https://audit.indemguatemala.gov.in/eoi_pages/MTU3 (FY2025-26: export 164.59m, import 3.60m, total 168.19m; source line says DGCIS and DGFT).

## 5. HS8 product leaders in the Library workbook
### India imports from El Salvador — 31 HS8 rows, 12-month workbook sum
| HS8 | Description | USD |
|---|---|---:|
| 76020010 | Aluminium scrap | 1,072,318 |
| 47071000 | Waste/scrap of unbleached kraft paper or corrugated paperboard | 909,517 |
| 47079000 | Other paper/paperboard waste and scrap | 441,599 |
| 74040012 | Copper scrap | 372,796 |
| 44034200 | Teak | 154,093 |
| 85319000 | Parts of signalling/traffic-control equipment | 144,012 |
| 47072000 | Waste/scrap of other paper/paperboard made of bleached chemical pulp | 122,320 |
| 33012990 | Other essential oils/resinoids | 109,138 |
| 33013099 | Other resinoids | 103,328 |
| 90183100 | Syringes | 97,529 |

The top four metal/paper scrap lines total USD2.796m, about 71.7% of the workbook's USD3.899m import row-sum. This concentration is a data pattern only; the official bilateral import benchmark is USD3.60m and the workbook mismatch remains open.

### India exports to El Salvador — 1,087 rows, 12-month workbook sum
| HS8 | Description | USD |
|---|---|---:|
| 87112029 | Motorcycles, cylinder capacity >75cc and ≤250cc | 28,981,994 |
| 30049099 | Other medicines put up for retail sale | 13,907,094 |
| 21011110 | Flavoured instant coffee | 9,479,806 |
| 69072100 | Ceramic tiles, water absorption coefficient ≤0.5% | 8,944,000 |
| 87032199 | Spark-ignition passenger vehicles, engine <1,000cc | 7,274,066 |
| 72106100 | Flat-rolled iron/non-alloy steel plated/coated with aluminium-zinc alloys | 6,024,853 |
| 87032291 | Spark-ignition motor cars, 1,000–1,500cc | 5,295,083 |
| 84295900 | Other mechanical shovels, excavators and shovel loaders | 4,897,392 |
| 87112019 | Scooters, cylinder capacity >75cc and ≤250cc | 3,900,116 |
| 30049079 | Other antihypertensive medicines | 3,175,705 |
| 30021290 | Other immunological products | 3,046,806 |
| 87032191 | Spark-ignition motor cars, engine ≤1,000cc | 2,960,802 |
| 30049069 | Other NSAID/analgesic/antipyretic medicines | 2,413,741 |
| 76051100 | Unalloyed aluminium wire, max cross-section >7mm | 2,371,471 |
| 30049049 | Other anticancer medicines | 2,328,144 |

Motorcycle/scooter HS8 lines 87112029 and 87112019 total USD32.882m. Medicine HS8 lines are also materially represented. These are workbook product patterns and not audited issuer revenue or independently reconciled national totals.

## 6. Listed Indian issuer / country / product gate
- **TVS Motor Company (NSE: TVSMOTOR)** is a verified country/product-sector research lead: its official El Salvador website lists motorcycles in the 75–250cc band (e.g. Raider 124.76cc, Apache RTR 160/180/200) and identifies an exclusive local distributor. TVS's 2017 official release records its Central America alliance covering El Salvador; a 2019 release records a Cadisa partnership in El Salvador. Sources:
  - https://www.tvsmotor.com/en/sv
  - https://www.tvsmotor.com/media/press-release/tvs-motor-company-strengthens-its-presence-in-central-america
  - https://www.tvsmotor.com/media/press-release/tvs-motor-company-strengthens-its-presence-in-central-america-by-partnering-with-cadisa-group-for-guatemala-and-el-salvador
- The TVS product range overlaps the generic HS 87112029 / 87112019 engine-capacity band. However, the Library trade files contain no exporter, importer, consignee, bill-of-entry, invoice, model, manufacturer or brand fields. Therefore **TVS-to-these-specific-HS8 shipments are NOT_ESTABLISHED**; country presence and model fit are not proof of shipment attribution.
- Pharma lines (HS30), instant coffee (HS21011110), ceramic tile (HS69072100), passenger vehicles and steel products are sector research leads only. No reviewed evidence ties a named listed Indian issuer to the exact El Salvador HS8 shipments. Do not assign these product totals to Cipla, Sun Pharma, Tata Consumer, Kajaria, Bajaj, TVS or any other issuer without explicit shipment/contract/customer evidence.
- No issuer revenue, order-book, margin, stock signal, country ranking or GCR composite score is inferred.

## 7. Acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | Exact filenames, 12 monthly periods |
| Import value/quantity pairing | PASS | 31/31 exact HS strings |
| Export value/quantity pairing | PASS | 1,087/1,087 exact HS strings |
| Import strict numeric HS8 | PASS | 31/31 |
| Export strict numeric HS8 | PARTIAL | 1,077/1,087; ten seven-digit exceptions |
| Quantity unit quality | PARTIAL | Two whitespace-only blank export units |
| Official annual aggregate reconciliation | FAIL / OPEN | Workbook sums materially exceed official Embassy FY25-26 totals |
| Source filter/query receipt | UNKNOWN | Not in Library files/context |
| Extraction timestamp | UNKNOWN | Not in Library files/context |
| Effective HS mapping vintage | UNKNOWN | Not in Library files/context |
| TVS country/product-sector presence | VERIFIED | Official TVS El Salvador pages and releases |
| TVS exact-HS8 shipment attribution | NOT_ESTABLISHED | No named exporter/importer/shipment/contract fields |
| Country FULL_PASS / GCR rank | NOT_AUTHORIZED | Coverage, source-vintage and reconciliation gates open |

## 8. Next actions
1. Recover the official DGCIS/TIA filter receipt and export/import query parameters used to create these workbooks; establish whether the workbook includes duplicate/revised/re-export rows or a different reporting basis.
2. Obtain the extract timestamp and effective HS mapping vintage; retain the ten non8 export strings unchanged until an official correction is supplied.
3. Resolve the two whitespace-only export quantity units from source evidence; do not infer units.
4. Seek issuer-specific export declaration, named distributor purchase records or company disclosure to test TVS shipment attribution; keep current status NOT_ESTABLISHED.
5. Continue with the next NOT_INVENTORIED fixed-63 country after fresh preflight. Do not rank or score until country coverage, period and source-vintage gates are comparable.

## 9. Integrity and invariants
- SHA-256 values computed from exact raw Library workbook bytes. No data rows edited; no HS padding/fuzzy joins/parent-code substitutions; no unit conversion or heterogeneous-unit aggregation.
- ₹0 spend; no paid APIs; no external contact; no production integration or workflow dispatch.
- Fixed 63-country cohort retained. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 and Engines A–E unchanged.
