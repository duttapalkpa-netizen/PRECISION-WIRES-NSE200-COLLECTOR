# GCR Continuation 424 — Malaysia (MYS) country–product–listed-issuer transmission bridge
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral merchandise trade overlay; FY2025-26; research-only; ₹0.
Decision: AWL Agri Business (NSE: AWL) Malaysia–crude-palm-oil sourcing channel VERIFIED at company-country-product level. National HS8 line is NOT allocated to AWL. Malaysia remains PARTIAL / NOT FULL PASS; source receipt, extraction timestamp and effective HS mapping vintage remain UNKNOWN. No GCR score, country rank, market signal or trade recommendation.

## 1. Continuity and duplicate-prevention preflight
- Re-fetched the current Master Continuity & Acceptance Ledger (pre-task blob SHA a32393402862838d9364015ade832455a00ca444), GCR Master Priority Queue (blob SHA 0c6e045966156b24dd0eac7ab58bda2fae43f21f), Historical Task Registry (blob SHA 13067ae5ee53b28badc57edb9cbbb8f2df723c77), fixed-63 trade manifest (blob SHA 8f411170f9222a4bf1af57b51c5ebbe216f467cf), C375 Malaysia/Kazakhstan report and C422/C423 cross-country bridge reports.
- MYS is fixed-cohort member; no cohort rebuild or denominator change.
- Reused C375 accepted exact pair QA: Import 3,224/3,224 and Export 5,475/5,475 exact HS-code joins; zero unmatched, duplicate, description or country-label mismatches. Non-8-digit codes remain 24 import / 283 export. No pair arithmetic rerun.
- Reused C422 country-product issuer bridge and C423 Morocco provenance method. This task addresses C375's explicit unfinished Malaysia issuer-transmission gate.

## 2. Existing FY2025-26 Library HS8 evidence (reused, not reprocessed)
Strict-8-digit import leaders from C375:
| HS8 | Product | Annual USD |
|---|---|---:|
| 15111000 | Crude palm oil and fractions | 2,948,330,881 |
| 27090010 | Petroleum crude | 578,049,562 |
| 85423100 | Monolithic integrated circuits — digital | 514,620,378 |
| 84715000 | Digital processing units | 387,890,780 |
| 70071900 | Other toughened/tempered safety glass | 332,893,980 |
| 40051000 | Rubber compounded with carbon black/silica | 317,453,790 |
| 76012010 | Alloyed aluminium ingots | 228,091,073 |
| 74081990 | Copper wire, cross-section ≤6 mm | 227,443,768 |
| 84733010 | Parts/accessories of microprocessors | 205,695,792 |
| 84111200 | Turbo-jets, thrust >25 kN | 203,314,440 |

Strict-8-digit export leaders from C375:
| HS8 | Product | Annual USD |
|---|---|---:|
| 84111200 | Turbo-jets, thrust >25 kN | 444,367,740 |
| 27101961 | Distillate oil | 363,079,357 |
| 27101944 | Automotive diesel fuel | 315,422,362 |
| 27101920 | Aviation turbine fuel | 246,997,341 |
| 27101939 | Aviation turbine fuel, kerosene type | 229,180,902 |
| 76011010 | Non-alloyed aluminium ingots | 197,635,535 |
| 27101959 | Grade HV | 155,131,105 |
| 71131911 | Jewellery parts | 143,873,487 |
| 29024300 | P-xylene | 142,133,104 |
| 27101241 | Motor gasoline | 130,268,983 |

Values are C375 workbook sums, descriptive annual FY2025-26 data. The original DGCIS filter/export receipts, authenticated extraction timestamp/timezone and applicable HS mapping vintage were not captured. Do not treat these as vintage-certified or audited official country totals. The FY2026-27 DGCIS portal note says its current data use the latest 2026-27 mapping; that does not prove the mapping vintage applied to the FY2025-26 workbook exports.

## 3. New official issuer-country-product evidence: AWL and Malaysian palm oil
- AWL Agri Business Limited's FY2024-25 annual report identifies Malaysia and Indonesia as crude-palm-oil source countries; it states that more than 70% of its palm oil comes from Wilmar International, its parent company. This establishes an official sourcing-origin disclosure, but not the Malaysia-specific share of AWL's Wilmar procurement.
- AWL's Q4 FY25 investor presentation states that Malaysia and Indonesia are among its top four palm-oil origin suppliers and that more than 70% of its palm-oil imports are from Wilmar. It also reports AWL as India's largest edible-oil importer and approximately 3 million MT per annum of palm-oil procurement by AWL (management/industry estimate context).
- A Bernama report dated 12-Sep-2026 quotes AWL's MD/CEO as saying AWL imports close to 1.5 million tonnes of palm oil annually and about 70% comes from Malaysia. Malaysia's MPOB palm-news page reproduced the report on 14-Sep-2026.
- This is a direct issuer-country-product sourcing channel for Malaysia → crude palm oil (HS15111000), with material company-level volume evidence. It is stronger than mere country presence or generic product capability.
- It does NOT establish that AWL bought the full national India-import HS15111000 workbook value USD2.948331bn, nor any fixed share of that national value. The workbook contains no importer, bill-of-entry, supplier, consignee or purchase-order field. Do not multiply AWL's tonnage by a national average price or allocate the country line to AWL.
- Issuer identifier: AWL Agri Business Limited, NSE symbol AWL. Do not use legacy Adani Wilmar name as the current listed issuer name without noting former name.

## 4. Cross-check against bilateral official/public trade context
- Department of Commerce TIA portal identifies DGCIS as its source, data updated through September 2026, and notes that current data are classified using the latest DGCIS 2026-27 mapping. The portal includes a Trade Watch — Country view and country commodity extraction.
- IBEF's FY2025-26 India–Malaysia summary reports India exports USD6.82bn and imports USD14.17bn; vegetable oils USD3.18bn, electronic goods USD2.70bn, non-ferrous metals USD1.45bn and machinery USD1.40bn among leading import categories. These broad category totals are a contextual cross-check only; they are not an exact reconciliation to the C375 HS8 workbook values or a substitute for source receipts.
- The Ministry of External Affairs' India–Malaysia brief describes mineral fuels, machinery and electrical goods among major exports, and vegetable oils, machinery, mineral fuels and electrical equipment among major imports. This supports the broad channel taxonomy, not issuer-level customs attribution.
- WITS/UN Comtrade 2024 HS8542 data show Malaysia as one of India's sources of integrated circuits, but this older HS6/2024 evidence is context only and is not mixed into FY2025-26 HS8 rankings.

## 5. Transmission map and evidence grades
| Direction | Product channel | Indian listed sector / issuer | Evidence grade | Gate |
|---|---|---|---|---|
| Malaysia → India | Crude palm oil HS15111000 | Edible-oil refining / AWL (NSE AWL) | Direct issuer sourcing-origin and volume statement | COUNTRY_PRODUCT_CHANNEL_VERIFIED; customs-line allocation UNKNOWN |
| Malaysia → India | Integrated circuits HS85423100; digital processing units HS84715000 | Electronics / EMS / industrial computing | Product exposure only | ISSUER_NOT_ESTABLISHED |
| Malaysia → India | Crude petroleum HS27090010 | Refining / OMCs | Product exposure only | ISSUER_NOT_ESTABLISHED |
| Malaysia → India | Aluminium, copper wire, rubber compounds, safety glass | Metals / cables / tyres / auto / construction | Product exposure only | ISSUER_NOT_ESTABLISHED |
| India → Malaysia | Jet engines HS84111200 | Aerospace / engine supply chain | HS8 export line only | ISSUER_NOT_ESTABLISHED |
| India → Malaysia | Diesel, ATF, gasoline and other petroleum products | Refining / OMCs | HS8 export lines only | ISSUER_NOT_ESTABLISHED |
| India → Malaysia | P-xylene, jewellery parts, aluminium ingots | Chemicals / gems / metals | HS8 export lines only | ISSUER_NOT_ESTABLISHED |

No sector/stock market confirmation was performed. Do not infer earnings sensitivity, procurement share, market share, margins, order book, dated catalyst or equity alpha from these trade lines.

## 6. Gate status
| Gate | Status |
|---|---|
| MYS fixed-63 membership | PASS (reused) |
| Four FY25-26 Library files identified | PASS (reused) |
| Import Value–Quantity exact pair | PASS 3,224/3,224 (reused) |
| Export Value–Quantity exact pair | PASS 5,475/5,475 (reused) |
| Strict HS8 completeness | PARTIAL (24 import / 283 export non8) |
| AWL–Malaysia–crude palm oil sourcing channel | PASS at company-country-product level |
| National HS15111000 value allocated to AWL | UNKNOWN / NOT_ESTABLISHED |
| Other Malaysia HS8 issuer attribution | NOT_ESTABLISHED |
| DGCIS source/filter/export receipt | NOT_CAPTURED |
| Authenticated extraction timestamp/timezone | UNKNOWN |
| Effective FY25-26 HS mapping vintage | UNKNOWN |
| Issuer financial materiality / revenue sensitivity | NOT_CAPTURED |
| Synchronized market panel and matured H+1/H+3/H+5 response | NOT_CAPTURED |
| Comparable 63-country score / rank | NOT_AUTHORIZED |

## 7. Next bounded actions
1. Seek the original DGCIS/TIA export receipt or query record for the four Malaysia workbooks, including partner, direction, FY period, report type, HS mapping revision, extraction time and timezone. Do not treat the portal's current 2026-27 mapping note as FY25-26 vintage proof.
2. For AWL, seek an official exchange filing or annual-report detail that quantifies Malaysia-specific purchases/supplier volumes and country revenue/cost sensitivity; do not allocate the national HS8 total.
3. For electronics and petroleum leaders, identify listed issuers only through dated official supplier/customer/contract/annual-report or exchange disclosures. Do not infer from sector similarity.
4. Keep KAZ missing Import Value as a separate open manifest exception; do not substitute duplicate quantity workbooks.
5. Continue remaining country product/issuer evidence in the fixed cohort. Only calculate the 40/25/20/10/5 research-priority score after the 63-country input coverage, period, strict-HS8, source-vintage and issuer-evidence gates are sufficiently comparable under an explicit coverage rule.

## 8. Sources
- AWL Annual Report FY2024-25: https://adaniwilmar.1702digital.com/wp-content/uploads/2025/07/Annual-Report-2024-2025.pdf
- AWL Q4 FY25 investor presentation: https://www.awl.in/wp-content/uploads/2025/08/Earnings-PPT-Q4FY25.pdf
- AWL Annual Report FY2025-26 (NSE archives): https://nsearchives.nseindia.com/annual_reports/AR_29388_AWL_2025_2026_A_19656253_13062026144340.pdf
- Bernama report, 12-Sep-2026: https://www.bernama.com/en/news.php?id=2606519
- Malaysian Palm Oil Board / Prestasi Sawit page, 14-Sep-2026: https://prestasisawit.mpob.gov.my/ms/palmnews/news/39952
- Department of Commerce TIA portal: https://trade-analytics.commerce.gov.in/public
- TIA data notes and country extraction navigation: https://trade-analytics.commerce.gov.in/public/de?pg=de
- IBEF India–Malaysia trade FY2025-26: https://www.ibef.org/indian-exports/india-malaysia-trade
- MEA India–Malaysia bilateral relations: https://www.mea.gov.in/Portal/ForeignRelation/India-Malaysia-bilateral-relations-2025.pdf
- WITS/UN Comtrade India HS8542 imports by partner, 2024: https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2024/tradeflow/Imports/partner/ALL/product/8542

## 9. Integrity controls
Fixed cohort remains 63 rows; no additions/substitutions. ₹0, free sources only, no paid APIs, external contact, synthetic data, HS padding, fuzzy mapping, unit conversion, mixed-unit quantity aggregation or forced issuer attribution. No production workflow or selector change. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
