# GCR Continuation 345 — Kazakhstan FY2025-26 Library HS8 trade-pair gap audit

Date: 2026-12-01 (Asia/Kolkata)
Project: PRECISION-WIRES V11.3 / Global Capital Rotation & Relative-Attraction Overlay
Status: EXPORT VALUE/QUANTITY PAIR QA PASS; IMPORT QUANTITY FOUND; IMPORT VALUE NOT LOCATED; BILATERAL TRADE OVERLAY BLOCKED/PARTIAL

## 1. Preflight and duplicate prevention
Fetched the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, India Market Transmission Country Priority Layer and Israel C344 report. Registry confirms Kazakhstan Q2-2026 IMF dual-leg numeric work C144/C145 is CLOSED/PASS; C293 only concerns the later NBK vintage trigger and must not be repeated. No Q2 extraction, IMF request, rounding arithmetic, or cohort rebuild was performed. The present work is a separate India bilateral HS8 trade-to-equity data-completeness audit.

## 2. Library files inspected
1. IMPORT_HS8_QUANTITY_2025-26_2026-12-01_051505.xlsx — 16,541 bytes; SHA-256 92f673ca1c5bc72e44465cd8840c81b6ff4a6fca155c1f5d76d45b82773b81ee.
2. EXPORT_HS8_VALUE_INR_USD_2025-26_2026-12-01_051428.xlsx — 200,640 bytes; SHA-256 b7c183b423b9c6cca0afa4fdfd7cd9589d7d3fcbafa9a925c9f7ce449e262e49.
3. EXPORT_HS8_QUANTITY_2025-26_2026-12-01_051554.xlsx — 132,512 bytes; SHA-256 c78d72b51335fcfe5cbd5ae612545a2fd1fcbb2804df4ebd764ed406e745f667.
Searches for Kazakhstan FY25-26 IMPORT Value workbook did not locate a matching file. Therefore no bilateral import-value total or two-way trade total can be calculated from the currently surfaced Library evidence.

## 3. QA findings
IMPORT Quantity:
- 112 rows; country field 112/112 KAZAKHSTAN.
- 0 null HS codes; 0 duplicate HS keys; 109 exact eight-digit, 3 non-eight-digit.
- Unit Name: KGS 68, NOS 37, MTR 6, one whitespace-only unit.
- Import Value partner file: NOT_LOCATED. Import pair alignment cannot be tested.

EXPORT Value:
- 1,509 rows; country 1,509/1,509 KAZAKHSTAN.
- 0 null/duplicate HS codes; 1,453 exact eight-digit, 56 non-eight-digit.
- Annual sum of 12 monthly USD columns: USD185,233,690; strict eight-digit rows: USD173,402,182.

EXPORT Quantity:
- 1,509 rows; country 1,509/1,509 KAZAKHSTAN.
- HS-code key set exactly equals export Value; 0 unmatched rows; 0 duplicate/null keys; description mismatch 0.
- Strict eight-digit count 1,453; 56 non-eight-digit.
- Units heterogeneous: KGS 1,076; NOS 365; SQM 35; MTR 11; CTM 8; PRS 6; TON 3; LTR 2; one KG; two whitespace-only. Do not sum quantity across unlike units.

Export top HS8 value lines (all-source value denominator USD185.234m):
- HS30049099 other retail medicaments USD30.309m.
- HS87041010 off-highway dumpers USD16.962m.
- HS30049039 gastrointestinal medicines USD8.154m.
- HS30049011 Ayurvedic medicines USD7.862m.
- HS09024020 black tea, leaf in bulk USD6.966m.
- HS30042019 cephalosporins USD4.315m.
These are commodity-category observations only, not issuer revenue attribution.

## 4. GCR 40/25/20/10/5 handling
A bilateral country priority score is NOT calculated because the import Value leg is missing and comparable normalized trade scale cannot be established. The visible export leg suggests possible India sector channels in pharma/medicines, heavy vehicles/mining equipment, tea/food, drilling tools and electrical parts, but the missing import-value leg prevents a balanced country transmission assessment. No issuer attribution, synchronized NSE/sector/INR/VIX/final FPI-DII panel, event study or matured H+3 observations were captured.

## 5. Acceptance
- Export Value/Quantity HS-code pairing: PASS.
- Export HS8-only coverage: PARTIAL (56 non8 codes retained, strict HS8 subset identified).
- Import Quantity file presence and internal QA: PARTIAL/PASS as described.
- Import Value file and Import Value/Quantity pairing: NOT_LOCATED / NOT_TESTABLE.
- Bilateral total, balance and top-level trade-scale score: NOT_CALCULABLE.
- Kazakhstan India-market transmission: PARTIAL / NOT_RANKED.
- 1–5 session India equity edge: UNKNOWN.
- Kazakhstan Q2-2026 IMF BOP status remains DATA_CAPTURED / ASSET_PASS / LIABILITY_PASS / VINTAGE_PENDING / FULL_PASS=NO under prior C293; this trade audit does not change it.
- Macro-Geo P0 remains 6/8; strict hard gate BLOCKED; candidate_release_allowed=false.

## 6. Next action
Locate or upload the Kazakhstan FY2025-26 IMPORT HS8 Value workbook with matching HS8 codes, monthly INR/USD fields, and source/filter/vintage metadata. Then pair it with the existing import quantity file, perform duplicate/HS8/unit QA, and only then calculate bilateral totals and commodity concentration. Do not repeat export pair QA unless new source bytes/revision appear. Preserve fixed 63-country cohort; no BOP/IMF retry, workflow dispatch, production integration, selector/ranking/weight change or trade-rule change. ₹0 spend; free official sources only.
