# GCR Continuation 342 Part-1 — Morocco FY2025-26 Library HS8 trade overlay and India listed-sector transmission
Date: 2026-12-01 (Asia/Kolkata)
Country: MAR — Morocco (fixed 63-country cohort)
Status: LIBRARY IMPORT/EXPORT PAIR QA PASS WITH HS8 EXCEPTIONS; TRADE-TO-SECTOR OVERLAY PARTIAL; MAR NATIONAL Q2-2026 BOP VALIDATION UNCHANGED / PARTIAL.

## 1. Continuity preflight and duplicate prevention
- Re-fetched the current GitHub Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and India Market Transmission Country Priority Layer.
- Re-read the Library Mother File PRECISION_WIRES_V11_3_MOTHER_FILE_CONTINUATION_1_53_20261122.md, the controlling MAR C87 source comparison, and GCR Continuation 341 Morocco FX conversion-method gate.
- C341 already confirmed the official BAM reference-rate methodology but did not establish the Office des Changes BPM6 portfolio transaction-flow conversion rule. Do not repeat the BAM methodology lookup, C87 national value extraction, IMF retrieval, or MAD/USD conversion. Preserve MAR national dual-leg comparison as PARTIAL / NOT PASS.
- Selected a separate, bounded India–Morocco trade-to-sector overlay because fresh country-specific Library IMPORT and EXPORT HS8 workbooks were present. This does not replace or promote the national BOP gate and does not rebuild the fixed 63-country cohort.

## 2. Library files and structural QA
Files materialized from the user's Library:
- /Morocco/IMPORT_HS8/MOROCCO_IMPORT_HS8.xlsx — 79,615 bytes; SHA-256 7d6a5f256edf03369e124c54f91affbc604048ae22c9e1d2babe569f717b68d1.
- /Morocco/EXPORT_HS8/MOROCCO_EXPORT_HS8.xlsx — 623,893 bytes; SHA-256 2dd1dfa494ce82b86da353c635a246cf67df4930d4ab2740c34a59fa5c5c3751.
- Both workbooks contain VALUE, QUANTITY and AUDIT sheets. FY2025-26 monthly values cover April 2025 through March 2026, in INR and USD; quantity sheets carry monthly quantities and unit names.
- IMPORT: 320 value rows and 320 quantity rows; exact row-by-row HS Code + HS Description sequence match; no duplicate codes; 308/320 codes are exactly 8 digits, 12 are exceptions.
- EXPORT: 2,566 value rows and 2,566 quantity rows; exact row-by-row HS Code + HS Description sequence match; no duplicate codes; 2,513/2,566 codes are exactly 8 digits, 53 are exceptions.
- Country labels in both directions are consistently MOROCCO.
- Quantity units are mixed (KGS/KG, NOS, MTR, SQM, TON, CBM, LTR, PRS, CTM, CRT, etc.); whitespace-only unit labels occur (one import row and two export rows). Do not sum quantity across unlike units. Preserve row-level unit and do not silently normalize KG/KGS without an approved mapping.
- The workbook audit tabs report exact Value/Quantity sequence matching and unique codes. This audit additionally checked code length and raw-byte hashes.
- Provenance limitation: the workbooks do not carry a verifiable source URL, exact extraction timestamp, user filter/receipt, or mapping-workbook hash. Filenames inside the AUDIT tabs identify source input exports but do not, by themselves, establish complete source provenance. Treat raw pair structure as PASS and source-vintage/provenance as PARTIAL.

## 3. FY2025-26 bilateral trade values from Library
Totals sum the 12 monthly USD value columns in each VALUE sheet:
- India imports from Morocco: USD 2,896,860,702 (INR 255,284,837,926).
- India exports to Morocco: USD 1,067,530,379 (INR 94,463,609,168).
- Two-way trade: USD 3,964,391,081.
- Derived India trade balance (exports minus imports): -USD 1,829,330,323.
- These totals include all HS rows, including non-eight-digit exceptions. Exactly-eight-digit subset totals are: imports USD 2,895,937,404; exports USD 972,035,385. The non-8-digit exception values are USD 923,298 on imports and USD 95,494,994 on exports. Keep the full reported total separate from the strict HS8-only analysis.
- The official PIB August-2026 India–Morocco Joint Commission release says bilateral trade reached around USD 4bn in 2025 and identifies phosphates/fertilisers as Morocco's major exports to India. This is a rounded broad-year context, not an exact FY2025-26 split reconciliation. Do not assert same-period validation.

## 4. HS8 commodity concentration — strict eight-digit rows only
### India imports from Morocco
Strict HS8 value denominator: USD 2,895,937,404.
Top 10 HS8 lines total USD 2,860,947,695, or 98.792% of strict-HS8 imports.
| HS8 | Description | USD | Share |
|---|---|---:|---:|
| 31053000 | Diammonium hydrogenorthophosphate (DAP) | 1,297,005,023 | 44.787% |
| 31031100 | Superphosphates, P2O5 >=35% | 551,327,893 | 19.038% |
| 28092010 | Phosphoric acid | 533,255,795 | 18.414% |
| 25102010 | Natural calcium phosphates, ground | 361,891,166 | 12.497% |
| 31031900 | Other superphosphates | 88,613,590 | 3.060% |
| 31054000 | MAP / ammonium dihydrogenorthophosphate mixtures | 8,631,387 | 0.298% |
| 28352610 | Calcium monobasic phosphate | 6,531,505 | 0.226% |
| 47071000 | Waste/scrap of unbleached kraft/corrugated paper | 4,909,389 | 0.170% |
| 85389000 | Other parts of heading 8538 | 4,593,556 | 0.159% |
| 25101010 | Natural calcium phosphates, unground | 4,188,391 | 0.145% |

The first four phosphate/fertiliser-related lines alone account for approximately 94.74% of strict-HS8 import value. This is a concentrated strategic-input channel, not a diversified import basket.

### India exports to Morocco
Strict HS8 value denominator: USD 972,035,385.
Top 10 HS8 lines total USD 263,118,889, or 27.069% of strict-HS8 exports.
| HS8 | Description | USD | Share |
|---|---|---:|---:|
| 87032291 | Petrol motor cars, 1,000–1,500 cc | 59,563,227 | 6.128% |
| 87032191 | Petrol motor cars, <=1,000 cc | 31,875,880 | 3.279% |
| 29214290 | Other amino-sulphonic aniline compounds | 29,221,962 | 3.006% |
| 30049099 | Other retail medicines | 26,563,079 | 2.733% |
| 52094200 | Denim | 22,680,313 | 2.333% |
| 68022390 | Worked granite/stone, other | 20,658,166 | 2.125% |
| 10063019 | Other parboiled rice | 19,127,583 | 1.968% |
| 54023300 | Textured polyester yarn | 18,618,651 | 1.915% |
| 87051000 | Crane lorries | 17,547,497 | 1.805% |
| 30049049 | Other anti-cancer medicines | 17,262,531 | 1.776% |

Export top-10 is more diversified than the import side. Auto, pharma/chemicals, textiles/yarn, stone/construction, rice/food and engineering are the visible channels.

## 5. India listed-issuer / sector transmission evidence
### Direct, official company or government evidence
- Paradeep Phosphates Ltd (NSE: PARADEEP): PIB's official fertiliser-supply annexure records PPL–OCP Morocco rock-phosphate supply of 1.6–1.8 million MT annually under a 10-year arrangement (31-Dec-2023 to 30-Nov-2033), and phosphoric acid supply of 0.30–0.35 million MT annually under quarterly-renewal arrangements. PPL's own sourcing page says Paradeep procures rock phosphate exclusively from OCP and Goa purchases phosphoric acid directly from OCP on a long-term basis. This is a direct, material input-security channel.
- Fertilizers and Chemicals Travancore Ltd (NSE: FACT): FACT's official FY2024-25 annual report identifies an MoU with OCP Nutricrops, Morocco for DAP/TSP. FACT's official nominated purchase-order disclosure records a November-2025 order against the 2025 supply arrangement for 85,000 MT +/-10% DAP and 50,000 MT +/-10% TSP (May–December 2025); the third-shipment purchase order was ₹142.154 crore. This confirms actual procurement activity, but the 2025 PO is historical and is not a fresh 1–5-session catalyst.
- Tata Chemicals Ltd (NSE: TATACHEM): Tata Chemicals' official Q2FY27 investor deck (half-year ended 30-Sep-2026) identifies IMACID in Morocco, phosphoric-acid installed capacity 500,000 MTPA and Tata Chemicals' one-third stake. Its FY2024-25 annual report records 33.33% ownership in IMACID. This is direct JV/asset exposure, not proof that all Morocco-origin HS8 imports are Tata Chemicals shipments.
- The PIB August-2026 Joint Commission release records agreement to work towards doubling bilateral trade over five years and to establish a Joint Working Group to explore a preferential trade agreement. This is a policy-direction catalyst only; no signed PTA or executed tariff change is established by this source.

### Conditional sector channels
- Morocco → India: DAP/MAP/superphosphate/phosphoric acid/rock phosphate → phosphatic fertiliser makers, phosphate processors and input-cost-sensitive agricultural supply chains. A supply interruption or higher OCP benchmark prices may pressure margins; stable/cheaper supply may support availability and production. The sign of equity impact is therefore conditional on realised procurement prices, inventory, subsidy/reimbursement timing, product realisations, freight and INR/USD.
- India → Morocco: passenger vehicles/commercial vehicles → auto OEMs and components; medicines → pharma; amino-sulphonic chemicals → specialty chemicals; denim/polyester yarn → textiles; rice → food exporters; stone/crane lorries → construction and capital goods.
- HS8 rows do not contain exporter/importer legal entity identifiers. Do not assign any individual HS8 line or its full value to PPL, FACT, Tata Chemicals, Maruti, Tata Motors or a pharma issuer solely from product descriptions. Corporate agreements establish exposure, not row-level customs attribution.

## 6. GCR 40/25/20/10/5 priority framework
Applied qualitatively, without inventing a normalized cross-country score:
- 40% trade scale: FY2025-26 Library two-way trade USD 3.964bn; import leg dominates and India has a derived USD 1.829bn deficit.
- 25% strategic-input importance: 98.792% of strict-HS8 imports are concentrated in top 10 lines; the first four phosphate/fertiliser-related lines represent ~94.74%.
- 20% issuer/sector transmission: direct OCP supply channels for PPL and FACT and IMACID JV exposure for Tata Chemicals are supported by official records; issuer-level shipment attribution and sensitivity coefficients remain unmeasured.
- 10% shock/policy relevance: August-2026 Joint Commission and proposed JWG/PTA exploration provide a medium-term policy context, not a verified near-term tariff or order catalyst.
- 5% timeliness/source quality: FY2025-26 monthly workbook values and raw hashes are preserved, but source URL/extraction receipt/filter/mapping vintage are absent and non-8-digit rows remain. Provenance is PARTIAL.
No numerical weighted composite was produced because the full 63-country cohort lacks comparable normalized inputs and issuer materiality coefficients.

## 7. India stock-market response and acceptance boundary
- This task did not capture a synchronized NSE price/volume series, NIFTY/sector relative strength, India VIX, USD/INR, phosphate/DAP/rock-phosphate benchmark prices, freight, or timestamped final FPI/DII flows for the relevant event windows.
- No event-study abnormal return, 1–5 trading-session edge, H+3 matured observation, or profitable trade replay is claimed.
- Morocco country-to-sector fundamental transmission is PARTIAL / evidence-supported. Morocco-to-specific-stock short-term signal remains UNKNOWN. No BUY/SELL, target, stock pick or production ranking change.
- Morocco national Q2-2026 BOP remains PARTIAL / NOT PASS under C341 because the Office des Changes portfolio-flow currency conversion rule and same-vintage comparison remain unestablished. The 63-country aggregate remains NOT_AUTHORIZED.

## 8. Acceptance and next actions
| Gate | Status |
|---|---|
| Fixed 63-country MAR membership | PASS (reused; no cohort rebuild) |
| Library IMPORT and EXPORT files located | PASS |
| Value/Quantity row sequence alignment | PASS |
| Duplicate HS codes | PASS (none) |
| Exact 8-digit HS8 structure | PARTIAL (12 import + 53 export exceptions) |
| Quantity-unit integrity | PARTIAL (mixed units and whitespace labels; no cross-unit sum) |
| FY2025-26 value totals / strict-HS8 subset | PASS as workbook arithmetic |
| Source URL, extraction receipt, filter and mapping vintage | PARTIAL / NOT_CAPTURED |
| Official PPL/FACT/Tata Chemicals exposure evidence | PASS for existence of stated supply/JV links |
| Customs-row-to-issuer attribution | NOT_ESTABLISHED |
| Synchronized NSE/sector/FX/commodity/FPI/DII event study | NOT_CAPTURED |
| Morocco 1–5 session stock edge | UNKNOWN |
| Morocco Q2-2026 national dual-leg BOP validation | PARTIAL / NOT PASS |
| 63-country aggregate authorization | NOT_AUTHORIZED |

Next:
1. Recover the original TIA export receipts, exact source URL/filter, extraction timestamp and mapping workbook bytes/hash for both Morocco directions; normalize only with a documented HS8 mapping.
2. Capture a matched official OCP/DAP/phosphoric-acid/rock-phosphate price series and INR/USD plus freight/stock data before estimating input-cost transmission.
3. Capture permitted, synchronized NSE daily price-volume/sector benchmarks, India VIX and final FPI/DII observations around dated Morocco policy/supply events; keep the 1–5 session edge UNKNOWN until matured and tested.
4. Resume C341 MAR national FX validation only if a new official Office des Changes/BAM BPM6 source note explicitly documents the transaction-flow conversion convention; do not repeat the already-completed generic BAM reference-rate methodology work.
5. Then select the next unfinished country from the fixed 63-country cohort by existing priority/accessibility and inspect that country's Library IMPORT and EXPORT files before any India market transmission mapping.

## 9. Invariants
₹0 spend; official/free sources only; no paid APIs, synthetic data, fabricated timestamps, inferred shipment identities, unsupported FX conversion, or cohort rebuild. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration or trading-rule change.
