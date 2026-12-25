# GCR Continuation 343 Part-1 — Nepal FY2025-26 Library HS8 trade-to-equity overlay addendum
Date: 2026-12-01 (Asia/Kolkata)
Country: NPL — Nepal (fixed 63-country cohort; Tier-2 India trade-exposure overlay)
Status: NEW LIBRARY FY2025-26 ITEM-WISE HS8 PAIRS CAPTURED AND AUDITED; COMMODITY TRANSMISSION PARTIAL; ISSUER/SHORT-HORIZON EQUITY EDGE UNKNOWN; NATIONAL Q2-2026 BOP UNCHANGED BLOCKED.

## 1. Preflight, prior work and reopen condition
- Re-fetched current GitHub Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and India Market Transmission Country Priority Layer. Re-read the Library Mother File and controlling C332 Nepal trade-to-equity report.
- C332 had completed only an aggregate FY2025-26 bilateral baseline and used CY2024 UN COMTRADE HS-2 for commodity detail; it explicitly required new official item-wise FY2025-26 HS8 payload + mapping/vintage/hash before reopening detailed trade analysis. New Nepal country-specific FY2025-26 IMPORT and EXPORT Library workbooks meet the new-payload trigger for a bounded addendum.
- Reused C332 policy/sector framing and prior source evidence; no duplicate DGCI&S aggregate arithmetic, no repeat NRB closed XLSX route, no IMF query, no cohort rebuild. NPL Q2-2026 national BOP remains BLOCKED / NOT PASS; no promotion or change to 63-country matrix.

## 2. Library workbooks and pair QA
Materialized existing Library files:
- /NEPAL/IMPORT_HS8/NEPAL_IMPORT_HS8_2025-26.xlsx — 104,916 bytes; SHA-256 bfe0ef9378a1db5279d4bfc2d7ea89a7ae1ca03888f7d668badc7ffb5bd280d6.
- /NEPAL/EXPORT_HS8/NEPAL_EXPORT_HS8_2025-26.xlsx — 1,406,267 bytes; SHA-256 bdd91dd64ee6d6b8296b0d745d167d96c22f5c95b246fc322ae1f15ce66d04a7.
- Each workbook has Combined, Validation, Non_8_Digit_HS, Description_Mismatch, Value_Source and Quantity_Source sheets. Combined rows preserve value and quantity in the same record, with PAIR_STATUS and HS_CODE_LENGTH fields.
- IMPORT: 537 value rows, 537 quantity rows; 537/537 paired one-to-one on HS Code; 0 unpaired; 0 description mismatches; no duplicate HS codes; 516 codes exactly 8 digits, 21 are 7-digit exceptions.
- EXPORT: 7,891 value rows, 7,891 quantity rows; 7,891/7,891 paired one-to-one on HS Code; 0 unpaired; one Description_Mismatch audit row for HS 62042913 where the value and quantity descriptions are both blank; no duplicate HS codes; 7,599 codes exactly 8 digits, 292 are 7-digit exceptions.
- Country labels are consistently NEPAL; no null HS Code, Country Name, value or quantity in Combined sheets. EXPORT has one blank HS Description (HS 62042913) and one blank Unit Name on HS 68021000; IMPORT has one whitespace-only Unit Name for SAMPLES (HS 99930010); EXPORT has two additional whitespace-only Unit Names for SAMPLES / SPECIAL TRANSACTIONS. These are data-quality exceptions, not silently repaired.
- Quantity units are mixed (KGS, NOS, SQM, PRS, CBM, LTR, MTR, TON, KG, MTS, etc.). Do not aggregate quantities across units or normalize labels without an approved mapping.
- Source-provenance boundary: the workbooks include separate Value_Source and Quantity_Source sheets and a validation summary, but do not establish the exact official source URL, extraction timestamp, user filter receipt, mapping-workbook bytes/hash or source-vintage identifier. Do not infer the publisher from filenames. Raw file hashes and pair QA are verified; full source provenance/mapping vintage remains PARTIAL.

## 3. FY2025-26 values and independent official reconciliation
Library workbook totals (sum of the annual 2025-26_USD and INR columns):
- India imports from Nepal: USD 1,942,103,058; INR 171,250,280,983.
- India exports to Nepal: USD 7,447,116,822; INR 658,255,332,358.
- Two-way Library total: USD 9,389,219,880; derived India surplus: USD 5,505,013,764.

Independent DGCI&S India–Nepal Country Profile Table 5 (FY April–March) gives:
- Exports USD 7,447.12m; imports USD 1,941.87m; volume USD 9,388.99m; balance USD 5,505.25m.
- Library vs DGCI&S displayed values: export +USD 0.003178m; import +USD 0.233058m; two-way +USD 0.229880m; surplus -USD 0.236236m. These small but non-zero differences are retained as reconciliation REVIEW, not rounded away or attributed to a cause without the original source/filter/mapping vintage.
- The Embassy Commerce Wing Brief independently states FY2025-26 bilateral merchandise trade around USD9.38bn; it is a rounded headline, not an item-level reconciliation.
- C332 prior baseline was USD9,388.99m; new Library sum is USD9,389.21988m. Do not silently replace the accepted baseline: record both and retain the discrepancy.

Official references:
- DGCI&S India–Nepal Country Profile: https://itj.dgciskol.gov.in/L3ptwkr4Wst1N5CjDF6W5lI0RmuIcTBqsnkQJhGC.pdf (Table 5, FY2025-26)
- Embassy of India Kathmandu Commerce Wing Brief: https://indembkathmandu.gov.in/commerce-wing-brief

## 4. FY2025-26 commodity map — strict eight-digit HS rows only
### India imports from Nepal
Strict-HS8 denominator USD 1,835,332,000. Top 10 USD 1,402,964,989 (76.442%).
| HS8 | Description | USD | Share |
|---|---|---:|---:|
| 15079010 | Soya bean oil, edible grade | 949,508,456 | 51.735% |
| 27160000 | Electrical energy | 130,809,846 | 7.127% |
| 15121910 | Sunflower oil, edible grade | 64,915,597 | 3.537% |
| 22029920 | Fruit pulp / fruit juice based drink | 54,520,432 | 2.971% |
| 53101013 | Hessian cloth, 100% jute | 48,882,450 | 2.663% |
| 15119020 | Refined bleached deodorised palmolein | 34,735,825 | 1.893% |
| 55092100 | Single yarn, >=85% polyester staple fibres | 33,972,681 | 1.851% |
| 55095100 | Other polyester staple yarn blended with artificial fibres | 31,771,395 | 1.731% |
| 44089010 | Sheets for plywood | 29,364,372 | 1.600% |
| 39269080 | Polypropylene articles, n.e.s. | 24,483,935 | 1.334% |

Soya-bean oil alone is 51.735% of strict-HS8 imports. The three edible-oil lines (soya, sunflower, palmolein) sum to USD1.049bn, about 57.17% of strict-HS8 imports. This is a concentrated processed-edible-oil channel; do not assume all value represents domestic Nepali-origin feedstock or a specific Indian importer.

### India exports to Nepal
Strict-HS8 denominator USD 7,196,884,820. Top 10 USD 2,641,334,253 (36.701%).
| HS8 | Description | USD | Share |
|---|---|---:|---:|
| 27101944 | Automotive diesel fuel | 900,330,039 | 12.510% |
| 27101241 | Motor gasoline | 426,156,916 | 5.921% |
| 27111990 | Other petroleum gases | 385,224,884 | 5.353% |
| 72031000 | Direct-reduced iron products | 337,866,144 | 4.695% |
| 27101939 | Aviation turbine fuel | 125,289,946 | 1.741% |
| 10061090 | Other rice in husk | 124,938,514 | 1.736% |
| 87112029 | Motorcycles, >75cc to <=250cc | 101,656,576 | 1.413% |
| 87112019 | Scooters, >75cc to <=250cc | 80,466,246 | 1.118% |
| 27132000 | Petroleum bitumen | 79,844,465 | 1.109% |
| 10059090 | Other maize/corn | 79,560,523 | 1.105% |

Petroleum fuels/gases (diesel, gasoline, other petroleum gases, ATF and bitumen) represent a major India→Nepal channel. DRI/iron products, rice/maize and two-wheeler vehicles are additional channels. HS8 row presence alone does not establish company market share.

## 5. Listed-sector / issuer transmission evidence
- **IndianOil (NSE: IOC):** official IndianOil FY2024-25 Integrated Annual Report records two B2B framework agreements with Nepal Oil Corporation (Oct-2024) to extend the Motihari–Amlekhgunj pipeline to Chitwan and develop the Siliguri–Jhapa pipeline, with greenfield terminals at Chitwan and Jhapa. IndianOil's official pipeline page identifies the existing Motihari–Amlekhgunj transnational pipeline as part of its network and says it delivers products to Amlekhgunj, Nepal. Official projects page specifies Siliguri–Jhapa as 50km / 1 MMTPA and Amlekhgunj–Chitwan as 62km / 2 MMTPA under implementation. This is direct strategic infrastructure/supply-chain exposure, not proof that every petroleum HS8 export line is an IOC shipment or that the projects are already commissioned.
- **NTPC / NVVN:** official NTPC FY2024-25 annual report states NVVN is the Government-designated nodal agency for cross-border electricity trade with Nepal, Bangladesh and Bhutan; the report also documents the trilateral 40MW Nepal-to-Bangladesh supply through India's grid. This confirms an operational regional electricity-trading channel, but the Library HS8 electricity import value cannot be assigned to NTPC/NVVN without contract/settlement counterparties and period-matched dispatch data.
- **Edible-oil sector:** HS8 imports show a large processed-edible-oil flow from Nepal (soybean oil, sunflower oil, palmolein). The official DGCI&S country profile notes Nepal's export gains are concentrated in edible oils and are sensitive to tariff preferences/trade-policy treatment. This supports a conditional edible-oil processor/refiner channel, but no listed issuer is assigned because company-level importer identity, refining spread, tariff benefit and shipment-level evidence are absent.
- **Other conditional channels:** DRI/iron products → steel and downstream metal users; rice/maize/fruit drinks → food/agri-processing; motorcycles/scooters → auto OEMs and components; jute/hessian/plywood/polyester yarn → textiles, packaging and wood products. No company-specific HS8 attribution.

Official company/sector references:
- IndianOil FY2024-25 annual report: https://iocl.com/download/spreadAnnualReport202425.pdf
- IndianOil pipeline network: https://iocl.com/petroleum-product-pipelines
- IndianOil projects under implementation: https://iocl.com/Projects%20under%20Implementation
- NTPC FY2024-25 annual report: https://ntpc.co.in/sites/default/files/compliances-reports/NTPC%20AR%202024-25_31.03.26%20%281%29.pdf

## 6. GCR 40/25/20/10/5 research priority
Applied qualitatively; no numeric composite is manufactured:
- 40% trade scale: FY2025-26 DGCI&S baseline USD9.38899bn; Library arithmetic USD9.38922bn, with +USD0.22988m unresolved source difference.
- 25% strategic inputs: Nepal→India edible-oil imports heavily concentrated; soybean oil 51.735% of strict-HS8 import value and three edible-oil lines ~57.17%. India→Nepal export basket has a substantial petroleum channel.
- 20% issuer/sector transmission: IndianOil pipeline and fuel-supply links are directly documented; NTPC/NVVN regional power-trading role is official; edible-oil processing exposure remains sector-level only. Revenue/materiality coefficients are not captured.
- 10% shock/policy: Nepal's edible-oil export concentration is sensitive to tariff preference/trade-remedy conditions; bilateral trade-treaty, SPS/TBT and market-access discussions are policy risks/opportunities, not implemented changes. Petroleum price/supply and cross-border power/transport infrastructure are additional shock channels.
- 5% timeliness/source quality: new FY2025-26 item-wise paired files and raw hashes are present; 7-digit codes, blank fields, mixed units, missing extraction receipt/filter/mapping hash and unresolved DGCI&S value differences keep full source quality PARTIAL.
No normalized composite score because 63-country comparable inputs and issuer materiality coefficients are incomplete.

## 7. India stock-market response and acceptance boundary
- No synchronized NSE price/volume, NIFTY/sector relative strength, India VIX, USD/INR, petroleum/edible-oil benchmark, tariff or freight series, or timestamped final FPI/DII response was captured in this bounded addendum.
- No event-study abnormal return, 1–5 trading-session edge, H+3 matured observation or cost-adjusted trade replay is claimed.
- Fundamental country-to-sector map is now better evidenced but remains PARTIAL; issuer materiality and stock-specific response are NOT_ESTABLISHED; short-horizon predictive edge UNKNOWN. No BUY/SELL, target, stock shortlist or production ranking change.
- NPL national Q2-2026 BOP remains BLOCKED / NOT PASS from the prior closed NRB route; no attempt was made to reopen it. Fixed 63-country cohort and aggregate authorization unchanged (NOT_AUTHORIZED).

## 8. Acceptance and next actions
| Gate | Status |
|---|---|
| C332 reopen trigger: new FY2025-26 item-wise HS8 files | PASS |
| Library IMPORT/EXPORT files located and materialized | PASS |
| Value/Quantity pairing | PASS (537/537 import; 7,891/7,891 export) |
| Duplicate HS codes | PASS (none) |
| Exact 8-digit structure | PARTIAL (21 import / 292 export non-8-digit rows) |
| Description / unit completeness | PARTIAL (one export blank description, blank/whitespace units) |
| FY2025-26 workbook arithmetic | PASS |
| DGCI&S aggregate reconciliation | REVIEW (small non-zero import/total difference retained) |
| Original source URL/filter/extraction/mapping vintage | PARTIAL / NOT_CAPTURED |
| IndianOil Nepal pipeline/supply exposure | PASS (strategic infrastructure/supply evidence) |
| NTPC/NVVN cross-border power-trading role | PASS (role evidence; no HS8 attribution) |
| HS8 row-to-issuer attribution | NOT_ESTABLISHED |
| Synchronized NSE/sector/FX/commodity/FPI/DII event study | NOT_CAPTURED |
| NPL 1–5 session stock edge | UNKNOWN |
| NPL national Q2-2026 BOP | BLOCKED / NOT PASS (unchanged) |
| 63-country aggregate authorization | NOT_AUTHORIZED |

Next:
1. Recover the original TIA/DGCIS source URL, selected period, country/direction filter receipt, export timestamp and mapping-workbook bytes/hash; resolve the USD0.22988m total difference before replacing C332 baseline.
2. Verify shipment-level exporter/importer counterparties for petroleum, electricity and edible-oil HS8 lines; do not infer IOC/NTPC/edible-oil issuer share from aggregate codes.
3. Capture official petroleum product export/price and edible-oil tariff/preference/trade-remedy updates with publication and effective dates; separate policy discussion from implemented change.
4. Join only after capture: NSE price-volume, sector RS, India VIX, USD/INR, crude/refined product and edible-oil benchmarks, freight and final FPI/DII with consistent timestamps.
5. Keep the prior NPL Q2 BOP NRB XLSX route closed; resume only on a new accessible official Q2 portfolio A/L payload and revision/vintage evidence.

## 9. Invariants
₹0 spend; free official sources only; no paid APIs, fabricated timestamps, synthetic data, guessed unit conversions, inferred company shipment identity, or silent reconciliation. UNKNOWN is neither PASS nor FAIL. Fixed 63-country cohort unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, weights or trading-rule changes.
