# GCR Continuation 414 — El Salvador SLV C413 row-count/truncation correction
Date: 2026-12-03 (Asia/Kolkata)
Scope: correction of C413 only; no new country and no change to the fixed 63-country cohort.

## 1. Why this correction was opened
- Mandatory preflight reopened the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 manifest, and both prior SLV reports C390 and C413.
- C390 and C413 list the same four file names, byte sizes and SHA-256 values. Therefore C413 was not a new raw-file version or a newly captured dataset.
- C390 records Export Value/Quantity 1,087/1,087 exact matches. C413 instead records 927/996 rows and 69 quantity-only records. The C413 claim was checked against the exact original bytes because it conflicts with the earlier accepted result.

## 2. Raw-byte identity — all four files unchanged
| File | Bytes | SHA-256 |
|---|---:|---|
| EL_SALVADOR_IMPORT_HS8_VALUE.xlsx | 11,466 | 07880ef9294ac412462573bd07372d57f22f86ee4f9a58540c27365ca70b1df7 |
| EL_SALVADOR_IMPORT_HS8_QUANTITY.xlsx | 10,011 | e48d267b8878c5eef8810c96367916d3aa0dd5a2ec7da9d4d86d176dffca3b99 |
| EL_SALVADOR_EXPORT_HS8_VALUE.xlsx | 154,603 | b2c139f335da30abba58c462856674ad247f69c1e4b40505e32e12af944742a1 |
| EL_SALVADOR_EXPORT_HS8_QUANTITY.xlsx | 101,286 | 4e96de572e3ec32de56516290fb2fd008edefb18b9335025a700e1f8a426396d |

Both export workbooks have one Data sheet with 1,087 product data rows. The SHA-256 values are byte-identical to C390 and C413. This is not a new source version; it is a C413 audit row-boundary/truncation error.

## 3. Correct row counts and exact pair QA
| Direction | Value rows | Quantity rows | Exact ordered HS-key match | Unmatched | Duplicate HS keys |
|---|---:|---:|---:|---:|---:|
| Import | 31 | 31 | 31/31 | 0 | 0 |
| Export | 1,087 | 1,087 | 1,087/1,087 | 0 | 0 |

- Both pairs match in exact source HS string, ordered sequence, description and Country Name. No shared-code description or country-label mismatches; no blank descriptions or country labels.
- Export does NOT have 69 quantity-only records. All 1,087 value rows and 1,087 quantity rows align exactly.
- C413 counted only an incomplete prefix (927 export-value rows and 996 export-quantity rows), omitting 160 value rows and 91 quantity rows from its comparison. The “69 quantity-only” conclusion is invalid and is withdrawn.
- Strict numeric HS8: Import 31/31 PASS; Export 1,077/1,087 PARTIAL. Ten seven-digit source strings remain unchanged; no padding, fuzzy matching, parent substitution or code normalization.
- The 10 non8 export value rows total USD459,736. They are:
  - 9071090 USD47,037
  - 9042219 USD4,272
  - 8045029 USD874
  - 7129020 USD9,561
  - 9109912 USD4,986
  - 7122000 USD125,735
  - 9109911 USD660
  - 8062010 USD139,968
  - 9093129 USD126,629
  - 8102000 USD14
- Export quantity unit distribution: KGS 726, NOS 314, SQM 27, CTM 7, MTR 5, PRS 2, KG 2, TON 1, CRT 1, and 2 whitespace-only blank units (HS99930010 and HS99930090). No unit inference or cross-unit aggregation.

## 4. Corrected workbook sums and reconciliation
- Import 12-month USD row-sum: USD3,899,354.
- Export 12-month USD row-sum: USD184,421,340.
- Combined workbook row-sum: USD188,320,694.
- The C413 export total USD155,431,810 is not the full workbook total. The first 927 export-value rows sum to USD155,431,987; C413 also differs from that prefix sum by USD177. The full workbook includes 1,087 rows and totals USD184,421,340.
- Official Embassy of India Guatemala page (DGCIS/DGFT FY2025-26): exports USD164.59m, imports USD3.60m, total USD168.19m. Corrected workbook vs official benchmark: export +USD19.831340m (+12.05%); import +USD0.299354m (+8.32%); combined +USD20.130694m (+11.97%). Aggregate reconciliation remains OPEN; source filter/query receipt, extraction timestamp and effective HS mapping vintage remain UNKNOWN.
- Source: https://audit.indemguatemala.gov.in/eoi_pages/MTU3.

## 5. Product and listed-issuer implications (unchanged from C390)
- Largest imports: aluminium scrap HS76020010 USD1.072318m; unbleached kraft/corrugated paper scrap HS47071000 USD0.909517m; other paper waste HS47079000 USD0.441599m; copper scrap HS74040012 USD0.372796m.
- Largest exports: motorcycles HS87112029 USD28.981994m; retail medicines HS30049099 USD13.907094m; flavoured instant coffee HS21011110 USD9.479806m; ceramic tiles HS69072100 USD8.944m; passenger cars HS87032199 USD7.274066m; aluminium-zinc-coated steel HS72106100 USD6.024853m; 1,000–1,500cc cars HS87032291 USD5.295083m; earthmoving machinery HS84295900 USD4.897392m; scooters HS87112019 USD3.900116m.
- TVS Motor's official El Salvador page lists motorcycles and three-wheelers and states that the local distributor is the exclusive distributor for the TVS brand. This verifies a listed-company country/product-channel lead. It does not prove TVS exported the workbook's HS87112029/87112019 lines or allocate any portion of USD32.882110m to TVS. Exact exporter/consignee/shipment attribution remains NOT_ESTABLISHED. Source: https://www.tvsmotor.com/en/sv.
- No issuer is assigned to the paper/metal scrap imports, medicines, coffee, tiles, passenger cars or steel lines without transaction-level or contract evidence.

## 6. Corrected acceptance state
| Gate | Correct result |
|---|---|
| Four source files / raw hashes | PASS; identical to C390/C413 |
| Import exact pair | PASS 31/31 |
| Export exact pair | PASS 1,087/1,087 |
| False 69 quantity-only exception in C413 | WITHDRAWN |
| Import strict HS8 | PASS 31/31 |
| Export strict HS8 | PARTIAL 1,077/1,087; 10 non8 |
| Export blank units | PARTIAL; 2 |
| Official FY25-26 aggregate reconciliation | OPEN; material mismatch |
| Source receipt / filter / extraction timestamp / HS vintage | UNKNOWN |
| TVS country/product channel | VERIFIED |
| Exact issuer shipment attribution | NOT_ESTABLISHED |
| SLV FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED |

## 7. Record correction / duplicate prevention
- C390 remains the accepted exact-pair and full-workbook row-sum audit.
- C413's 927/996 row count, 69 quantity-only claim, 9 non8 count, USD155.431810m export total, and derived export ranking denominator are superseded by this C414 correction.
- The C413 report is retained for audit history and will carry a visible correction notice. Do not repeat unchanged raw-file QA. Reopen only on a new SHA/version, official source filter receipt, timestamp, HS mapping vintage, aggregate reconciliation evidence, unit evidence or named shipment/contract attribution.
- Manifest remains FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.

## 8. Constraints
₹0 spend; no paid APIs; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL.
