# GCR Continuation 363 — Peru FY2025-26 mapping V3 normalization fix and issuer bridge
Date: 2026-12-02 (Asia/Kolkata)
Scope: New Peru Library evidence delta after C359; FY2025-26 annual Value–Quantity pair, same-vintage DGCIS mapping, mapped commodity bridge, issuer-origin evidence. Research-only; fixed 63-country cohort unchanged.
Decision: FY2025-26 pair alignment PASS; V3 mapping output corrected and stored; both directions PARTIAL_PASS due to description/unit exceptions and one unresolved export code. Hindalco Peru copper-origin link verified at country level; issuer materiality and market edge remain UNKNOWN.

## 1. Mandatory continuity preflight and active-task selection
- Re-fetched current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, immutable fixed-63 cohort CSV, and C359/C356/C355/C353/C358 reports before selecting work.
- Peru remains the active in-cohort blocker; no switch to another country. Reused accepted C353 FY2026-27 Apr-Sep pair QA and C355 FY2025-26 mapping raw-hash/code-presence work; did not repeat those PASS calculations.
- Fixed cohort CSV remains 63 data rows / 63 unique codes; SHA-1 31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8. No membership, denominator or BOP changes.
- Fresh /Peru Library listing showed new evidence uploaded after C359: two FY2025-26 mapped V2 workbooks, two V2 QA workbooks and a Peru India Stock Market Impact Matrix (02-Dec-2026). These are treated as new inputs, not assumed correct.

## 2. Raw input identity and FY2025-26 Value–Quantity pair QA
Mapping workbook:
- /Peru/HS8_MAPPING/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
- SHA-256 0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8; tabs EXPORT and IMPORT; both are FY2025-26.

Original raw pairs (SHA-256):
- Import Value Peru_IMPORT_HS8_2025-26_Value_INR_USD.xlsx: 654464db06cb15e366232402cb51fe389780b20d4ad6b00d62317b2b45992ba6
- Import Quantity Peru_IMPORT_HS8_2025-26_Quantity.xlsx: 09c04e3fbc2b1534a1edb081fb8a2704f418b0a38d59cacfaafdc2c36bd5be26
- Export Value Peru_EXPORT_HS8_2025-26_Value_INR_USD.xlsx: 2e2c5498af24690cf2e69bcf72acda2561a0207d5392e3681f34e60fc96807f4
- Export Quantity Peru_EXPORT_HS8_2025-26_Quantity.xlsx: 22eb0bbbc5e36a6f7bdfc8eb16caef55774ee8d5ca36c185dcb5f48f07be7661

Pair QA on full workbook contents:
- IMPORT: 154 Value rows / 154 Quantity rows; exact row sequence and Sr.No, HS Code, Description, Country keys; all country PERU; zero duplicate HS codes; pair PASS.
- EXPORT: 2,646 Value rows / 2,646 Quantity rows; exact row sequence and Sr.No, HS Code, Description, Country keys; all country PERU; zero duplicate HS codes; pair PASS.
- Raw totals: India imports from Peru USD 8,870,464,667 / INR 790,622,741,238; India exports to Peru USD 1,149,132,060 / INR 101,597,214,429.
- Value totals exactly match the prior uploaded Market Impact Matrix Executive Summary; no synthetic data or recalculation of the accepted FY2026-27 C353 pair.

## 3. V2 audit — a real mapping-join defect was found
- V2 QA sheets report 14 Import and 22 Export leading-zero restorations, but the V2 Mapped Data sheets retain the original 7-digit HS Code_VALUE and do not carry a separate normalized HS8 join key.
- In V2, all 14 restored Import rows and 23 Export rows (22 restorable + 1 unresolved) have blank Major/Principal Commodity Group fields. The mapping workbook itself contains the normalized 8-digit codes and corresponding groups for all 14 Import and 22 verified Export restorations.
- Thus V2's code-normalization audit was not propagated into its commodity-group join. The V2 mapped outputs are not accepted as final mapped products. Original V2 files were not overwritten or deleted.

## 4. Corrected V3 mapping construction and QA
New V3 workbook uses source-preserving fields: Original HS Code, Normalized HS8, Normalization Status, source description/country/value/unit/quantity, mapped commodity groups, mapping description/unit, separate description-match and unit-match flags, mapping-join status and overall row status.
- A 7-digit code is restored only when prefixing one zero yields an exact FY2025-26 mapping code AND exact source description AND exact unit. Original source code is retained in its own field. No fuzzy mapping, guessed padding or unit conversion.
- Mapping join is now performed using Normalized HS8, not the original numeric code.

IMPORT:
- 154/154 normalized mapping joins; 14 verified leading-zero restorations; zero unresolved code rows.
- 17 description mismatches, 1 unit mismatch and 1 mapping-unit-missing row remain separately flagged.
- Final: PARTIAL_PASS; source pair alignment PASS; mapped groups available for all 154 rows, but exception rows are not clean PASS.

EXPORT:
- 2,645/2,646 normalized mapping joins; 22 verified leading-zero restorations; one unresolved 7-digit code 3049900 remains unassigned because mapping description/unit evidence is insufficient.
- 265 description mismatches, 28 unit mismatches and 3 mapping-unit-missing rows remain separately flagged.
- Final: PARTIAL_PASS; source pair alignment PASS; 2,645 rows mapped; one unresolved row remains excluded from strict HS8 product ranking.

V3 workbook SHA-256: c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d
Library destination: /Peru/QA/PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx
Library file id: file_000000007b088211967ca21795cb59ac
The workbook contains IMPORT_MAPPED, IMPORT_QA, IMPORT_EXCEPTIONS, IMPORT_TOP50_HS8, EXPORT_MAPPED, EXPORT_QA, EXPORT_EXCEPTIONS, EXPORT_TOP50_HS8, ISSUER_BRIDGE and SOURCES_CAVEATS sheets.

## 5. Product priorities — FY2025-26 India trade with Peru
### India's imports from Peru (USD 8.870465bn)
| HS8 | Product | USD m | Share |
|---|---|---:|---:|
| 71081290 | Unwrought gold | 7,920.946 | 89.30% |
| 26030000 | Copper ores and concentrates | 720.593 | 8.12% |
| 80011090 | Primary tin forms | 64.784 | 0.73% |
| 71069229 | Semi-manufactured silver | 37.618 | 0.42% |
| 71069221 | Silver >=99.9% | 34.128 | 0.38% |
- Gold + copper ore/concentrate account for 97.42% of Peru-origin import Value in this FY2025-26 dataset. Gold dominates by value; copper has stronger industrial input and supply-chain transmission potential.

### India's exports to Peru (USD 1.149132bn)
| HS8 | Product | USD m | Share |
|---|---|---:|---:|
| 87032291 | Passenger cars 1000–1500cc | 125.396 | 10.91% |
| 87112029 | Motorcycles 75–250cc | 69.731 | 6.07% |
| 52052310 | Cotton yarn, grey | 66.859 | 5.82% |
| 87032120 | Three-wheelers <=1000cc | 59.761 | 5.20% |
| 52052210 | Cotton yarn, grey | 51.657 | 4.50% |
| 53050040 | Coir pith | 48.192 | 4.19% |
| 87032191 | Passenger cars <=1000cc | 43.309 | 3.77% |
| 30049099 | Medicaments, other | 43.041 | 3.75% |
- Export opportunity channels: Indian auto and two-/three-wheeler OEMs, cotton textile/yarn exporters, coir processors and pharmaceutical exporters. No specific listed exporter has been linked to Peru-specific sales or margin materiality by the DGCIS trade file alone.

## 6. Issuer transmission — new verified Hindalco country-origin link
- Hindalco's official Supply Chain Due Diligence Report: Copper Business covers 1-Aug-2024 to 30-Sep-2025 and explicitly lists Peru among the copper sourcing countries. Its scope covers Hindalco's Dahej Copper Unit and upstream suppliers for copper concentrate and cathode production. This is direct country-origin sourcing evidence for Hindalco's copper supply chain, not merely a sector hypothesis.
- The report does not disclose Peru-specific supplier identity, tonnage, purchase value, share of copper feed, customs HS8 shipment, revenue contribution or profit sensitivity. Hindalco issuer exposure is therefore COUNTRY-ORIGIN VERIFIED / MATERIALITY UNKNOWN, not a fully quantified issuer link.
- WITS / UN Comtrade CY2025 independently reports India's HS 260300 imports from Peru at USD 668.599m and 230.612m kg, equal to 12.70% of India's total import value and 16.06% of quantity for that HS6 product. This is a calendar-year HS6 benchmark; it is not directly additive to or reconcilable with the FY2025-26 HS8 total.
- Adani Enterprises' FY26 annual report confirms Kutch Copper's 0.5 MTPA facility at Mundra, but no Peru-specific sourcing disclosure was found in the reviewed evidence. Adani remains sector-capacity watch only.
- Hindustan Copper remains a sector benchmark, not a Peru-origin importer assignment. The reviewed company tender evidence relates to sale of its own copper concentrate, not a Peru import link.
- Gold watch names (Titan, Kalyan Jewellers, Senco Gold) remain indirect sector watch only; no Peru-specific sourcing or bullion procurement disclosure was verified. Tin, scrap and molybdenum issuer links remain UNKNOWN.

## 7. Official source and vintage controls
- DGCIS TIA Data Extraction page states that current data are classified using the latest DGCIS mapping of 2026-27; its public mapping list displayed 2021-22 through 2025-26. This confirms that the FY2025-26 mapping used for the FY2025-26 annual pair must not be presumed valid for FY2026-27.
- FY2025-26 original TIA extraction/filter receipt and retrieval timestamp remain absent from the Library. Source provenance is PARTIAL despite raw file hashes and exact pair QA.
- Peru FY2026-27 remains an Apr-Sep six-month snapshot only (C353); its accepted pair QA remains reused. The official FY2026-27 effective mapping bytes or explicit effective-vintage bridge are still NOT_CAPTURED / NOT_ACCEPTED.
- FY2025-26 March monthly Export and full 12-month monthly Import Value+Quantity with source/filter receipt remain NOT_CAPTURED. Annual totals do not replace these monthly inputs.

## 8. Current GCR gate and next actions
- Peru FY2025-26: PAIR_ALIGNMENT_PASS; V3_MAPPING_PARTIAL_PASS; IMPORT_NORMALIZED_JOIN 154/154; EXPORT_NORMALIZED_JOIN 2,645/2,646; issuer country-origin link for Hindalco copper = VERIFIED, materiality UNKNOWN; full provenance PARTIAL.
- Peru FY2026-27: PAIR_QA_PASS by C353 reuse; effective mapping applicability UNKNOWN; six-month coverage only.
- 63-country manifest and comparable Top-HS8 matrix remain NOT_COMPUTED / NOT_CERTIFIED. No normalized country score or 40/25/20/10/5 composite is authorized until all cohort members have comparable inputs.
- Next: obtain official FY2026-27 effective mapping bytes/statement; obtain official FY2025-26 March Export and full monthly Import Value+Quantity with filter receipts; quantify Hindalco Peru copper sourcing only if company filings or permitted source records disclose volumes/value; build synchronized NSE/sector/FX/copper/gold/VIX/final FPI-DII panel only after issuer materiality is established.
- No 1–5 session stock signal or recommendation generated.

## 9. Controls
₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic values, guessed HS8 padding, fuzzy mapping, unit conversion or unsupported counterparty attribution. Fixed 63-country cohort unchanged. BOP and national source validation status unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, factor admission or trade-rule change. UNKNOWN is neither PASS nor FAIL.
