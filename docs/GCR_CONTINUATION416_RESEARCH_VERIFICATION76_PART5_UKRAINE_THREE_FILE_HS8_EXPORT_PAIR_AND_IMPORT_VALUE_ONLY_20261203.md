# GCR Continuation 416 — Research Verification 76 Part 5 / Ukraine three-file HS8 trade overlay
Date: 2026-12-03 (Asia/Kolkata)
Country: Ukraine (UKR)
Fixed cohort: 63 countries; denominator unchanged

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 trade manifest. TZA C415 and SLV C413/C414 correction were already recorded; no repeat.
- UKR is the next NOT_INVENTORIED trade-overlay country. Existing Ukraine BOP C134/C257/C258 work is separate: asset/liability/semantic bridge PASS but observation vintage PENDING/NOT_ESTABLISHED. No repeat of IIP extraction, stale PDF or IMF query.
- Targeted Library search found three Ukraine trade workbooks: import value, export value and export quantity. No Ukraine import quantity workbook was found after exact-name and semantic searches. No Ukraine country folder exists in the inspected Library root paths.

## 2. Raw files and byte integrity
| Direction / layer | File | Data rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | UKRAINE_IMPORT_VALUE.xlsx | 364 | 68,812 | a7a77e20cf187a82881a11aa42d32df6374c474a4125b28e60b281db4eb3e4eb |
| Import quantity | NOT FOUND | — | — | — |
| Export value | UKRAINE_EXPORT_VALUE.xlsx | 1,474 | 261,880 | a15e0bcec944203ab57de2ffd66967c20fcf57d32cefebc49095e72640e9339a |
| Export quantity | UKRAINE_EXPORT_QUANTITY.xlsx | 1,474 | 160,312 | 64ba3eff585e184799a67dfeb8cff4b870a8542a46dfc17f049d037524b033de |

All three available files have a single Data sheet. Country Name is UKRAINE in every data row. Files contain FY2025-26 monthly columns plus six FY2026-27 months; only the 12 FY2025-26 monthly USD columns are included below. FY2026-27 columns are kept separate.

## 3. Pairing and strict-HS8 QA
- Import value: 364 rows; no import quantity counterpart. Import pair is NOT_TESTED / PARTIAL, not PASS.
- Export value/quantity: exact ordered HS-string match 1,474/1,474; zero unmatched on either side, zero duplicate HS keys, zero shared-code description mismatches, zero country-label mismatches. Export pair PASS.
- Strict numeric HS8: Import value 354/364 (10 non8 exceptions); Export 1,393/1,474 (81 non8 exceptions). No code padding, fuzzy matching, parent-code substitution or unit conversion.
- Import value has two blank descriptions. Export value and quantity each have ten blank descriptions. Export quantity has two blank Unit Name cells: HS99930010 SAMPLES and HS99930090 SPECIAL TRANSACTIONS N.E.S.
- The export quantity file unit mix is KGS 1,077; NOS 342; PRS 23; SQM 14; TON 5; MTR 3; KG 2; LTR 2; CRT 1; THD 1; CTM 1; CBM 1; blank 2. Units are preserved exactly; KG and KGS are not normalized.

## 4. FY2025-26 USD values and product leaders
### India imports from Ukraine — value-only provisional ranking
- Import value workbook sum: USD850,674,273. Official Embassy FY25-26 import benchmark is USD851.03m; aggregate difference USD0.356m (about 0.04%). This does not replace the missing quantity file.
- Strict-HS8 top lines:
  1. HS15121110 crude sunflower seed oil — USD780,093,729 (about 91.7% of the workbook import value)
  2. HS84553000 rolls for rolling mills — USD7,701,830
  3. HS15071000 crude soya-bean oil — USD6,732,422
  4. HS10019910 wheat — USD5,631,383
  5. HS10049000 other oats — USD5,247,643
  6. HS84559000 other parts of metal rolling mills — USD3,696,204
  7. HS29232010 lecithins — USD3,361,956
  8. HS84622900 other metal-forming machinery — USD3,111,849
  9. HS89080000 vessels and floating structures for breaking up — USD2,842,333
  10. HS86071910 railway axles/wheels — USD2,592,818
- Ten non8 import strings total USD2,646,663. Largest is seven-digit HS7131010 yellow peas USD1,928,050. Other non8 lines include coriander seeds, dried products, legumes, reptiles and other agricultural items. Non8 codes remain outside the strict ranking.

### India exports to Ukraine — paired value/quantity ranking
- Export value workbook sum: USD220,136,109. Official Embassy FY25-26 export benchmark is USD220.14m; aggregate difference about USD3,891.
- Strict-HS8 top lines:
  1. HS30049099 other retail medicines — USD20,321,566
  2. HS72071920 mild-steel billets — USD13,025,490
  3. HS21069099 other food preparations — USD11,141,468
  4. HS21011120 unflavoured instant coffee — USD8,045,178
  5. HS30042099 other retail medicaments containing antibiotics — USD7,577,185
  6. HS10063099 semi/wholly milled rice — USD7,157,681
  7. HS40117000 tyres for agricultural/forestry vehicles — USD6,618,718
  8. HS69072100 ceramic tiles — USD4,531,748
  9. HS30049082 other antiepileptic drugs — USD4,516,635
  10. HS39232990 other plastic sacks/bags — USD4,353,128
- 81 non8 export strings total USD15,467,675. The largest is HS3061720 vannamei shrimp USD6,414,615. No code padding or product inference from non8 strings.

## 5. Listed Indian issuer / product-country linkage
### Strongest import-side link: crude sunflower oil
- AWL Agri Business Ltd (NSE AWL; formerly Adani Wilmar) FY2024-25 Annual Report explicitly lists Ukraine and Russia as sources for crude sunflower oil, and states that sunflower oil is almost entirely imported. The Library workbook shows HS15121110 crude sunflower oil USD780.094m, the dominant Ukraine-origin import line.
- Therefore AWL has a VERIFIED Ukraine–sunflower-oil sourcing/product relationship. However, the trade workbooks contain no importer/consignee names, bills of entry or invoice IDs; the USD780.094m cannot be attributed to AWL. Exact shipment/company allocation remains NOT_ESTABLISHED. Source: https://www.awl.in/wp-content/uploads/2025/07/Annual-Report-2024-2025.pdf.

### Export-side link: pharmaceuticals
- Embassy of India Kyiv says pharmaceuticals account for the majority of Indian exports to Ukraine and identifies Indian pharmaceutical company representation.
- Sun Pharmaceutical Industries Ltd (NSE SUNPHARMA) official Ukraine page identifies Ranbaxy Pharmaceuticals Ukraine as a Sun Pharma company distributing generic medicines across Ukraine. Ukraine's State Service for Medicines and Drugs Control also records Dr. Reddy's Laboratories, Sun Pharma, Hetero and other Indian pharma companies participating in an IPMA meeting in April 2026.
- This verifies country/product-channel presence for Sun Pharma and Dr. Reddy's in the pharmaceutical market, consistent with the workbook's medicine lines. It does not prove either company supplied any particular HS30049099/30042099 shipment or allocate the recorded USD values. Exact shipment attribution remains NOT_ESTABLISHED.
- Sources: https://www.sunpharma.com/ukraine/ and https://www.dls.gov.ua/en/news/working-meeting-with-representatives-of-the-indian-pharmaceutical-manufacturers-association/.

## 6. Official aggregate benchmark
Embassy of India Kyiv / Department of Commerce FY2025-26 figures: India exports to Ukraine USD220.14m; imports from Ukraine USD851.03m; total USD1.07bn. The available workbooks sum to exports USD220.136109m and imports USD850.674273m, combined USD1.070810382bn. Export matches closely; import differs by USD0.356m (~0.04%). This is a strong rounded aggregate check, not proof of exact source filter, extraction timestamp or HS mapping vintage. Source: https://www.eoiukraine.gov.in/economy.php.

## 7. Acceptance matrix
| Gate | Result |
|---|---|
| Fixed-63 membership / preflight | PASS |
| Import value file | FOUND; 364 rows |
| Import quantity file | MISSING |
| Import value-quantity pair | PARTIAL / NOT_TESTED |
| Export value-quantity pair | PASS 1,474/1,474 |
| Strict HS8 import value | PARTIAL 354/364 |
| Strict HS8 export | PARTIAL 1,393/1,474 |
| FY25-26 aggregate reconciliation | STRONG rounded match; import USD0.356m difference |
| Source receipt/filter/query parameters | UNKNOWN |
| Extraction timestamp | UNKNOWN |
| Effective HS mapping vintage | UNKNOWN |
| AWL Ukraine–sunflower-oil channel | VERIFIED; exact importer allocation NOT_ESTABLISHED |
| Sun Pharma / Dr Reddy's Ukraine pharma channels | VERIFIED; exact shipment allocation NOT_ESTABLISHED |
| Country FULL_PASS / GCR ranking / stock signal | NOT_AUTHORIZED |

## 8. Exact next action
1. Locate the missing Ukraine import quantity file from the same extraction and matching FY2025-26 period; do not substitute export quantity or generic Ukraine data.
2. Obtain official source filter receipt, query parameters, extraction timestamp and effective HS mapping vintage.
3. Search issuer-specific filings, importer/consignee records or contracts to establish AWL and pharma-company shipment attribution. Until then keep these as country/product channel links only.
4. Continue the next fixed-63 NOT_INVENTORIED member after fresh GitHub and Library preflight.

## 9. Constraints
₹0 spend; no paid APIs; no external contact; no workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL.
