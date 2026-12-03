# GCR Continuation 403 — Morocco MAR four-tab VALUE/QUANTITY HS8 trade and listed-issuer product gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26 (April 2025–March 2026)
Fixed cohort: 63 countries; denominator unchanged.

## 1. Mandatory preflight / duplicate prevention
- Reopened current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 manifest after C399–C402.
- C395–C402 path checks and C388–C394 country audits were reused; no repeat accepted QA.
- Morocco was next fixed-63 NOT_INVENTORIED member. The Library country folder contains two workbooks, each with VALUE, QUANTITY and AUDIT tabs. They are treated as four logical data layers, not four separate physical files.

## 2. Exact Library files and raw-byte integrity
| Direction | Library workbook | Tabs | Data rows | Bytes | SHA-256 |
|---|---|---|---:|---:|---|
| Import | MOROCCO_IMPORT_HS8.xlsx | VALUE + QUANTITY + AUDIT | 320 / 320 | 79,615 | 7d6a5f256edf03369e124c54f91affbc604048ae22c9e1d2babe569f717b68d1 |
| Export | MOROCCO_EXPORT_HS8.xlsx | VALUE + QUANTITY + AUDIT | 2,566 / 2,566 | 623,893 | 2dd1dfa494ce82b86da353c635a246cf67df4930d4ab2740c34a59fa5c5c3751 |

## 3. Pairing, HS8 and row-quality QA
- Import VALUE/QUANTITY: 320/320 exact ordered HS-string sequence; description and country sequences also match; 0 unmatched; 0 duplicate HS codes; 0 blank descriptions; 0 blank country labels. Strict numeric HS8 308/320; 12 non8 codes retained unchanged. Quantity units: KGS 218, NOS 77, MTR 9, KG 5, SQM 6, CBM 1, LTR 1, TON 1, and 1 blank (plus source casing variant kg 1).
- Export VALUE/QUANTITY: 2,566/2,566 exact ordered HS-string sequence; description and country sequences match; 0 unmatched; 0 duplicate HS codes; 0 blank descriptions; 0 blank country labels. Strict numeric HS8 2,513/2,566; 53 non8 codes retained unchanged. Quantity units: KGS 1,652, NOS 730, SQM 123, MTR 19, PRS 15, TON 11, CTM 7, KG 4, CBM 2, CRT 1, and 2 blank.
- Both workbook AUDIT tabs independently record VALUE/QUANTITY sequence match = TRUE, unique-code counts equal row counts, and non-eight-digit code counts 12 (import) and 53 (export). No zero-padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous-unit aggregation.

## 4. FY25-26 value totals and aggregate corroboration
| Direction | 12-month workbook USD sum | Strict-HS8 subtotal | Non8 subtotal |
|---|---:|---:|---:|
| India imports from Morocco | 2,896,860,702 | 2,895,937,404 | 923,298 |
| India exports to Morocco | 1,067,530,379 | 972,035,385 | 95,494,994 |
| Combined | 3,964,391,081 | — | — |

- Both workbooks contain all 12 monthly USD columns from April-2025-26 through March-2025-26.
- The official Department of Commerce TIA dashboard displays Morocco at approximately USD1.07bn Indian exports and USD2.9bn imports for FY2025-26 (YTD label on dashboard). The workbook totals reconcile closely at rounded level, but this aggregate check does not certify source receipt, extraction filter or HS vintage. Source: https://trade-analytics.commerce.gov.in/public.
- PIB reported bilateral India–Morocco trade of around USD4bn in calendar 2025, a separate period benchmark that is broadly consistent in scale, not a FY25-26 exact reconciliation. Source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2303550&lang=48&reg=1.

## 5. Largest strict-HS8 products — India imports from Morocco
| HS8 | Product | USD |
|---|---|---:|
| 31053000 | Diammonium hydrogenorthophosphate (DAP) | 1,297,005,023 |
| 31031100 | Superphosphates containing ≥35% P2O5 | 551,327,893 |
| 28092010 | Phosphoric acid | 533,255,795 |
| 25102010 | Ground natural calcium phosphates | 361,891,166 |
| 31031900 | Other superphosphates | 88,613,590 |
| 31054000 | MAP / mixed ammonium phosphates | 8,631,387 |
| 28352610 | Calcium monobasic phosphate | 6,531,505 |

The top five phosphate/fertilizer lines sum to USD2.832bn, 97.76% of total imports. This is a highly concentrated strategic input channel, especially DAP, superphosphates, phosphoric acid and ground phosphate rock.

## 6. Largest strict-HS8 products — India exports to Morocco
| HS8 | Product | USD |
|---|---|---:|
| 87032291 | Passenger cars, 1,000–1,500cc spark ignition | 59,563,227 |
| 87032191 | Passenger cars, ≤1,000cc spark ignition | 31,875,880 |
| 29214290 | Other amino-sulphonic aniline compounds | 29,221,962 |
| 30049099 | Other retail medicines | 26,563,079 |
| 52094200 | Denim fabrics | 22,680,313 |
| 68022390 | Worked granite/stone products (source description “OTHERS”) | 20,658,166 |
| 10063019 | Other parboiled rice | 19,127,583 |
| 54023300 | Textured polyester yarn | 18,618,651 |
| 87051000 | Crane lorries | 17,547,497 |
| 30049049 | Other anticancer drugs | 17,262,531 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 17,147,048 |

Export is more diversified than imports; top two passenger-car codes sum USD91.44m. The 53 non8 export rows sum USD95.495m and remain outside strict-HS8 product ranking.

## 7. Listed Indian issuer / product relevance
### Verified product-level country exposure: Paradeep Phosphates Limited
- NSE filing confirms listed identity: **NSE PARADEEP**, BSE 543530. Source: https://nsearchives.nseindia.com/corporate/PPLTD_02112026162932_InvestorPresentation02112026.pdf.
- Government of India PIB annexure records PPL–OCP Morocco supply contracts: rock phosphate 1.6–1.8 million MT annually for 10 years (31-Dec-2023 to 30-Nov-2033); phosphoric acid 300,000–350,000 MT annually with quarterly renewal. Source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2245973&lang=1&reg=1.
- PPL's own sourcing page says Paradeep plant procures rock phosphate exclusively from OCP and its Goa facility buys phosphoric acid directly from OCP on a long-term basis. Source: https://paradeepphosphates.com/our-capabilities/sourcing-and-backward-integration.
- Product-level mapping is strong for Morocco-origin phosphate rock / natural calcium phosphate (HS 25102010) and phosphoric acid (HS 28092010). This verifies a listed-company-country-product relationship, but does NOT attribute the entire workbook import values or individual shipment records to PPL. The DAP/superphosphate HS8 lines are not allocated to PPL absent importer-level evidence.
- Chambal Fertilisers and Tata Chemicals have additional Morocco industrial exposure through IMACID; Moroccan regulator OCP filing records 33.3% holdings each alongside OCP, with phosphoric-acid production dedicated partly to Indian shareholders. This is JV exposure, not an attribution of the workbook's import entries. Sources: https://www.ammc.ma/sites/default/files/DR_OCP_031_2023_2.pdf and https://www.chambalfertilisers.com/index4a1a.html.

## 8. Provenance / acceptance matrix
| Gate | Result | Basis |
|---|---|---|
| Both country workbooks found | PASS | Two workbooks, four logical data tabs |
| Import VALUE/QUANTITY pair | PASS | 320/320 exact sequence |
| Export VALUE/QUANTITY pair | PASS | 2,566/2,566 exact sequence |
| Import strict HS8 | PARTIAL | 308/320; 12 non8 |
| Export strict HS8 | PARTIAL | 2,513/2,566; 53 non8 |
| Blank descriptions / country labels | PASS | Zero in both directions |
| Blank quantity units | PARTIAL | Import 1; Export 2 |
| 12 monthly USD columns | PASS | April 2025–March 2026 |
| Source receipt / filter parameters | UNKNOWN | Not in workbook |
| Extraction timestamp | PARTIAL | AUDIT tabs list source filenames with 2026-12-01 timestamps; exact query/export event not independently evidenced |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| PPL Morocco product relationship | VERIFIED | Official contract + company sourcing disclosure |
| Exact exporter/importer/shipment allocation to PPL | NOT_ESTABLISHED | No bill-of-entry, invoice, importer or transaction ID |
| Country FULL_PASS / trade score / stock signal | NOT_AUTHORIZED | Strict-HS8 exceptions, blank units, provenance and transaction allocation remain open |

## 9. Next action
- Keep MAR as FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Obtain official source query/filter receipt and effective HS mapping vintage; resolve non8 codes only against official source corrections, never by padding.
- Seek shipment-level importer evidence before assigning the phosphate import totals to PPL or any other listed company.
- Continue next fixed-63 NOT_INVENTORIED member, Moldova (MDA), after fresh Library and GitHub preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. Fixed-63 denominator retained; CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
