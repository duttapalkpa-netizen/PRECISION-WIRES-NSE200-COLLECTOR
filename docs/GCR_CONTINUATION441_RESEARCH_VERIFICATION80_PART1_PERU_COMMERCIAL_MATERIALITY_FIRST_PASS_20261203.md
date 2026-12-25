# GCR Continuation 441 — Research Verification 80 Part 1: Peru Commercial Materiality First Pass
Date: 2026-12-03 (Asia/Kolkata)

## 1. User instruction and continuity controls
Continue the fixed 63-country comparison using the same country × product × India-listed-issuer structure. Before work, re-fetch the Master Continuity & Acceptance Ledger, GCR Master Priority Queue, fixed-63 inventory, and inspect Library Import/Export source files and prior country reports. Reuse accepted PASS work; do not repeat it. Preserve all findings and open gates in GitHub.

## 2. Mandatory preflight / policy reconciliation
- Current Master Continuity & Acceptance Ledger re-fetched: blob SHA `c7ba7d7269643558a49001494ba30804ee6140dd`.
- Current GCR Master Priority Queue re-fetched: blob SHA `3917cfa920276b4f7e685f523632a0ad0569c5fd`.
- Fixed 63-country inventory re-fetched: exactly 63 rows; blob SHA `8800e958386fde5d655e691fbf8f9c3ddb8270c3`.
- Reused C435–C439 Peru work, C363 FY2025-26 Peru HS8 mapped V3 / issuer bridge, Peru impact matrix and C440 Commercial Materiality First policy. No accepted pair-QA, cohort membership, or mapping work was rerun or promoted.
- Reconciled queue stop rule with later C440 user-fixed policy: confidential/private invoice or mapping evidence must not block the country-level first-pass. Peru remains blocked only for affected code classification / FY2026-27 mapping-vintage and source-receipt gates; the supported FY2025-26 country-level trade and product-channel analysis may proceed. Do not switch or redistribute Peru exceptions to another country.
- Fixed 63-country cohort and denominator remain unchanged.

## 3. FY2025-26 Library source inspection
Four original Library workbooks were materialized for byte-level spreadsheet inspection:
1. `Peru_IMPORT_HS8_2025-26_Value_INR_USD.xlsx` — SHA-256 `654464db06cb15e366232402cb51fe389780b20d4ad6b00d62317b2b45992ba6`
2. `Peru_IMPORT_HS8_2025-26_Quantity.xlsx` — SHA-256 `09c04e3fbc2b1534a1edb081fb8a2704f418b0a38d59cacfaafdc2c36bd5be26`
3. `Peru_EXPORT_HS8_2025-26_Value_INR_USD.xlsx` — SHA-256 `2e2c5498af24690cf2e69bcf72acda2561a0207d5392e3681f34e60fc96807f4`
4. `Peru_EXPORT_HS8_2025-26_Quantity.xlsx` — SHA-256 `22eb0bbbc5e36a6f7bdfc8eb16caef55774ee8d5ca36c185dcb5f48f07be7661`

Independent raw-file checks:
- Import Value 154 rows; Import Quantity 154 rows.
- Export Value 2,646 rows; Export Quantity 2,646 rows.
- Exact HS-string key sets match in each direction; zero duplicate keys; zero description mismatches; country label PERU in both files.
- Import USD sum = 8,870,464,667.
- Export USD sum = 1,149,132,060.
- Combined = USD 10,019,596,727; net India trade deficit = USD 7,721,332,607.
- These are India-reported bilateral trade values, not Peru-reporter customs declarations. Quantities are kept in source-native units; KGS and NOS are not combined.
- Raw Excel numeric code cells contain non-eight-digit representations where leading zeroes were suppressed or source strings were shorter. Do not pad or fuzzy-match. Reuse the existing C363 V3 mapping and its exceptions; no fresh code mapping is certified by this report.

## 4. Import commercial materiality — India imports from Peru
| Product | HS8 | USD | Share of Peru-origin import basket |
|---|---:|---:|---:|
| Gold, unwrought | 71081290 | 7,920,945,963 | 89.30% |
| Copper ores and concentrates | 26030000 | 720,592,696 | 8.12% |
| Tin, primary forms | 80011090 | 64,784,327 | 0.73% |
| Silver, semi-manufactured | 71069229 | 37,617,773 | 0.42% |
| Silver, 99.9%+ | 71069221 | 34,127,715 | 0.38% |
| Fresh Vaccinium berries | 08104000* | 14,633,292 | 0.16% |
| Aluminium scrap | 76020010 | 12,548,586 | 0.14% |
| Copper scrap | 74040012 | 8,406,696 | 0.09% |

*The raw source displays code 8104000; C363's verified leading-zero restoration / mapped workbook identifies HS8 08104000. This is inherited from the earlier mapping audit, not a new mapping decision in C441.

Chapter-level concentration:
- HS71 precious metals: USD 7,993.215m, 90.11%.
- HS26 ores: USD 729.250m, 8.22%.
- Top five lines account for 98.96% of the source import basket.

Issuer transmission:
- Hindalco Industries: its official Copper Business Supply Chain Due Diligence Report (1-Aug-2024 to 30-Sep-2025) lists Peru among copper sourcing countries. This is direct country-origin sourcing evidence, but the report does not allocate Peru tonnage, supplier, customs HS8, value, or Hindalco revenue share. Grade: DIRECT COUNTRY-ORIGIN / MEDIUM; issuer financial materiality UNKNOWN.
- Adani Enterprises / Kutch Copper and Hindustan Copper: copper-sector capacity / benchmark context only; Peru-specific sourcing not verified. No issuer attribution.
- Gold: large bilateral flow is verified, but no named Indian listed importer or Peru-specific sourcing allocation has been identified. Titan, Kalyan Jewellers and Senco Gold remain sector watch only, not attributed beneficiaries.
- Tin and silver: importer and listed-issuer dependency UNKNOWN.

## 5. Export commercial materiality — India exports to Peru
Largest HS8 source lines:
| Product | HS8 | USD | Native quantity |
|---|---:|---:|---:|
| Passenger motor cars, 1000–1500cc | 87032291 | 125,395,675 | 13,030 NOS |
| Motorcycles, >75–250cc | 87112029 | 69,730,502 | 64,551 NOS |
| Cotton yarn, grey | 52052310 | 66,859,199 | 24,748,688 KGS |
| Three-wheelers, <=1000cc | 87032120 | 59,761,418 | 30,068 NOS |
| Cotton yarn, grey | 52052210 | 51,657,126 | 20,328,591 KGS |
| Coir pith | 53050040 | 48,191,507 | 91,795,851 KGS |
| Other retail medicaments | 30049099 | 43,041,082 | 1,519,077 KGS |
| Passenger motor cars, <=1000cc | 87032191 | 43,308,843 | 6,348 NOS |

HS chapter composition:
- HS87 vehicles and parts: USD 374.382m, 32.58%.
- HS52 cotton: USD 163.794m, 14.25%.
- HS30 pharmaceuticals: USD 95.841m, 8.34%.
- HS84 machinery: USD 78.139m, 6.80%.
- HS53 vegetable textile fibres: USD 48.842m, 4.25%.
- HS55 man-made staple fibres: USD 35.430m, 3.08%.
- HS40 rubber: USD 29.554m, 2.57%.

Issuer / channel transmission:
- TVS Motor: official Peru market site identifies Indian Motos S.A.C. as TVS's official representative and describes motorcycles and motocarros, with national sales/service/dealer network. This verifies a product-country market channel, not a shipment-by-HS8 or revenue allocation.
- Bajaj Auto: FY2025-26 annual report MD&A names Peru among countries contributing to export growth. This verifies company-reported country contribution at a broad level, not an exact HS8 customs line, unit count, or Peru revenue.
- Vehicle HS87 flow is material and the two company links make TVS Motor / Bajaj Auto relevant issuer-watch candidates; exact customs-to-issuer allocation remains NOT_ESTABLISHED.
- Cotton yarn, pharmaceuticals, machinery, coir, rubber and steel: product/sector relevance is supported by trade lines, but no issuer-specific Peru shipment or revenue link was verified in this pass. Keep issuers unassigned / UNKNOWN rather than guessing.

## 6. Independent official-source cross-checks
- Embassy of India, Lima, FY2025-26 commercial relations page reports total trade USD 10.02bn, exports USD 1.15bn, imports USD 8.87bn and lists automobiles, motorcycles, three-wheelers, yarns and pharmaceuticals among exports; gold and copper among imports.
- DGCI&S Country Profile report provides FY2024-25 context and confirms the historical importance of motor vehicles/cars, cotton yarn and drug formulations in exports, and gold in imports. Periods are not mixed with FY2025-26.
- Hindalco official Copper Business due-diligence report names Peru as a copper sourcing country during its reporting period.
- Bajaj Auto FY2025-26 annual report names Peru among export-growth contributor countries.
- TVS Peru official market website identifies Indian Motos S.A.C. as official TVS representative.
URLs:
  - https://eoilima.gov.in/page/india-peru/
  - https://www.itj.dgciskol.gov.in/vpGx15PUrQZxxsdK7MSxIDA53XIGVOOPQv179T99.pdf
  - https://www.hindalco.com/Upload/PDF/supply-due-diligence-report-hindalco-copper-operations-2025.pdf
  - https://investors.bajajauto.com/ar26/management-discussion-analysis/
  - https://tvsperu.com/

## 7. Peru country-level first-pass acceptance
- FY2025-26 raw Import/Export value-quantity exact pair QA: PASS.
- FY2025-26 country trade totals / leading products: COMPUTED from the four saved India-side bilateral workbooks.
- Product-country issuer channels: PARTIAL; Hindalco copper origin, Bajaj export-growth country mention and TVS Peru representative verified.
- Exact HS8-to-listed-issuer shipment / revenue allocation: UNKNOWN / NOT_ESTABLISHED.
- Gold importer allocation: UNKNOWN.
- FY2026-27 14 exception rows: remain unresolved; 0/14 certified India ITC(HS)↔Peru NANDINA one-to-one mappings. Source HS descriptions 0/14 populated. Do not infer product identity or redistribute values.
- FY2026-27 DGCIS mapping version/effective date and Peru TIA extraction receipt: NOT_VERIFIED.
- Synchronized issuer market-response panel: UNKNOWN_NOT_CAPTURED.
- Peru first-pass commercial materiality: PARTIAL / NOT_FULLY_ACCEPTED. Peru mapping blocker remains separate and open; it no longer blocks other country first-pass work under C440.

## 8. Next work selection
- Keep Peru FY2026-27 mapping exception in the deferred-evidence register; only revisit when lawful official mapping/version evidence or actual product descriptions appear.
- Proceed to the next unfinished fixed-63 country with available Import/Export data and an unfinished product-to-listed-issuer materiality bridge. Reuse its accepted pair QA and prior reports; do not rerun PASS.
- Build one comparable matrix schema for all 63: country, period, trade direction, HS8/product, USD value, basket share, native quantity/unit, source/vintage, issuer channel, evidence tier, confidence, limitations, and acceptance status.
- Do not compute composite scores, country ranks, synchronized market response or stock signals until comparable coverage and all relevant gates pass.

## 9. Protected controls
₹0 research spend; free official/public sources only; no paid services, no private-record access, no external contact, no CAPTCHA/login bypass; fixed 63-country cohort unchanged; CORE-672 (56×12), V11.3 engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged; no production integration or trading signal; UNKNOWN neither PASS nor FAIL.
