# GCR Continuation 351 — Mandatory Library trade-data gate for India equity comparison and Peru handoff

Date: 2026-12-01 (Asia/Kolkata)
Project: PRECISION-WIRES V11.3 / Global Capital Rotation & Relative-Attraction Overlay
Status: POLICY GATE RECORDED; PERU ANNUAL HS8 PAIRS RETAINED; MONTHLY/MAPPING BLOCKER OPEN

## 1. Preflight and duplicate prevention
Re-fetched the current Master Continuity Ledger and GCR Master Priority Queue; re-read C349 and C350 Peru reports and the C344 Israel / C345 Kazakhstan trade-to-equity audits. Searched Library for Peru annual/monthly HS8 Import and Export data and the country trade-data families. Existing PASS work is retained and not repeated. Peru remains the active queue item; no country switch or cohort change.

## 2. GCR research-only priority policy
Retain the previously approved qualitative weights:
- 40% bilateral India-country trade scale;
- 25% strategic commodity/input importance;
- 20% transmission to Indian listed-company earnings;
- 10% geopolitical, tariff, policy and logistics shock;
- 5% data timeliness, provenance and source quality.
Do not calculate a normalized composite rank when comparable cohort-wide inputs are missing. No research weight changes are made to the production selector, RANKING_SCORE or trading rules.

## 3. New mandatory Library rule for every country-to-India-equity comparison
For every fixed-cohort country evaluated against Indian equity/sector outcomes, first retrieve and use that country's detailed Library records for both directions:
- IMPORT_HS8 Value and Quantity;
- EXPORT_HS8 Value and Quantity.
Retain country, direction, HS8 code and description, month/period, currency, unit, vintage, source/filter receipt and raw-file hash. Validate row/key/description alignment, duplicate/null codes, eight-digit eligibility, month coverage, value/quantity pairing and unit consistency. Analyse Import and Export separately; never add unlike quantity units. Keep non-HS8 rows visible in source files but exclude them from strict-HS8 calculations with explicit counts.
Map HS8 commodity groups to potential Indian listed sectors only as hypotheses. A named issuer exposure requires issuer/counterparty or audited filing evidence; a stock-market effect requires synchronized dated NSE/sector/FX/VIX/flow and event evidence. HS8 trade data alone is not issuer proof or a trading signal.
If one direction or pair is missing, mark the trade-to-equity comparison PARTIAL/NOT_RANKED and identify the exact gap. Do not substitute annual totals, generic country headlines, or another country's files for missing detailed records. This rule applies across the fixed 63-country cohort; it does not expand the cohort.

## 4. Peru Library evidence reused — no repeat QA
C338/C350 accepted evidence remains:
- Annual India exports to Peru: 2,646 HS8 Value and Quantity records, exact code+description alignment; USD1,149.132m / INR10,159.721 crore.
- Annual India imports from Peru: 154 HS8 Value and Quantity records, exact code+description alignment; USD8,870.465m / INR79,062.274 crore.
- Import concentration: unwrought gold HS71081290 USD7,920.946m (89.296%); copper ores HS26030000 USD720.593m (8.124%); gold+copper together 97.419%.
- These are annual source totals and commodity concentration, not monthly event timing, issuer revenue attribution or equity impact. Do not repeat annual arithmetic or pair QA without new source bytes/revision.
- Monthly export remains 11/12 (Apr-2025–Feb-2026); March-2026 raw monthly HS8 payload NOT_CAPTURED; prior audit identified 60 annual HS8 keys absent in the known monthly export extract.
- Monthly import HS8 Value/Volume NOT_CAPTURED; FY2025-26 DGCIS mapping workbook raw bytes/hash and applicability bridge NOT_CAPTURED/UNKNOWN. C350 confirms March-2026 is within published MEIDB coverage but not captured as a Peru raw file.

## 5. Country comparison boundaries from recent Library audits
- Israel C344: four FY2025-26 import/export Value/Quantity workbooks and exact pair QA PASS; Library totals USD1.666238bn imports and USD2.235176bn exports; aggregate headline difference USD28.586m REVIEW; issuer and synchronized NSE transmission remain PARTIAL/UNKNOWN. Reuse C344; do not repeat its pair QA.
- Kazakhstan C345: export Value/Quantity pair PASS; import Quantity found; import Value NOT_LOCATED; bilateral two-way scale NOT_CALCULABLE. Reuse C345; do not repeat export pair QA.
These illustrate why each country's own direction-specific Library evidence must precede sector/issuer and market-impact claims.

## 6. Next executable task — Peru C351 handoff
Continue the active Peru gate, not a new country:
1. Obtain official user-side TRADESTAT/TIA FY2025-26 PERU monthly HS8 Value/Volume exports separately for Export and Import, all 12 months.
2. Obtain the original FY2025-26 DGCIS mapping workbook through the official route.
3. Preserve selected filters, Year Type, source URL, retrieval timestamp, currency/unit, untouched CSV/XLSX bytes and SHA-256.
4. After files arrive, perform monthly coverage, HS8-key, duplicate/null, direction/country, unit and Value–Quantity reconciliation; compare mapping applicability to portal's 2026-27 classification statement.
5. Only after those gates, continue Peru issuer transmission and synchronized NSE response analysis using both detailed Import and Export Library datasets.

## 7. Acceptance and invariants
- Mandatory Library Import+Export detail gate: RECORDED for future comparisons.
- Peru annual Import/Export Value–Quantity pair: prior PASS retained.
- Peru monthly Export: PARTIAL 11/12.
- Peru monthly Import and FY25-26 mapping raw bytes/hash: NOT_CAPTURED.
- Peru issuer/NSE transmission: NOT_STARTED; 1–5 session edge UNKNOWN.
- PER BOP: liability PASS; asset NOT_STARTED; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Macro-Geo P0 6/8; strict gate BLOCKED; candidate_release_allowed=false.
₹0; free official sources only; normal user-side CAPTCHA only; no paid services, CAPTCHA bypass, workflow dispatch, production integration, cohort rebuild, stock signal or change to CORE-672, Production Selector, RANKING_SCORE, Engines A–E, 63-country cohort or IPO-PLX V2.0.
