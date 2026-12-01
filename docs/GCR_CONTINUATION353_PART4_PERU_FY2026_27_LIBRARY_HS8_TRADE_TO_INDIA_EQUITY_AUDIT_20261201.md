# GCR Continuation 353 Part-4 — Peru FY2026-27 Library HS8 trade-to-India-equity audit

Date: 2026-12-01 (Asia/Kolkata)
Project: PRECISION-WIRES V11.3 / GCR
Status: PREFLIGHT PASS; NEW PERU FY2026-27 APR-SEP LIBRARY DATA VERIFIED; TWO-WAY TRADE PAIRS PASS; FULL-YEAR / MAPPING / ISSUER-MARKET TRANSMISSION REMAIN PARTIAL OR UNKNOWN

## 1. Mandatory preflight and skip-PASS control
- Re-fetched GitHub Master Continuity Ledger, GCR Master Priority Queue, and C352 exact Peru handoff before work. Ledger/queue previously end at C352; no C352 PASS work reopened.
- Searched Library for Peru FY2026-27 IMPORT/EXPORT Value and Quantity, C352/Mother File continuity and issuer/NSE panel. Four new country-specific workbooks were found, all created 2026-12-01 15:35:53 UTC. No distinct original FY25-26 DGCIS mapping workbook or new issuer/NSE synchronized event panel surfaced.
- Peru remains the active in-cohort work item. New FY26-27 files are a new period, not a reason to repeat FY25-26 annual pair QA.

## 2. Four new Library raw files and SHA-256
1. PERU_IMPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx — 136 rows; SHA-256 cf8f3d87131eaf8cd1f2b233d7701d936c34483278fc04ceeecf1202bfcfd0c8
2. PERU_IMPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx — 136 rows; SHA-256 b10306f9d1fa0d2d0ce4007e963d55fefa147d8dcd54c0e217144520f4a1df37
3. PERU_EXPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx — 2,240 rows; SHA-256 7a982757d7ee7e9ac1d3f5a2f32290c97850e12b8aab0350ada527dcf0efa0cb
4. PERU_EXPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx — 2,240 rows; SHA-256 3e49031a278eee116d8dbc4a7c3fd12b0a39c99984e91888d2b05fefafb963f2

Raw workbooks were materialized and read as Excel data; checks below are on full workbook contents, not search snippets.

## 3. Country, key and pair QA
- All 4 files have Country Name=PERU on every row.
- IMPORT Value/Quantity: 136/136 rows; HS Code, HS Description, Country Name and Sr. No. sequence match exactly; 0 duplicate HS codes; 126 strict 8-digit codes; 10 codes are not strict 8-digit.
- EXPORT Value/Quantity: 2,240/2,240 rows; same four key/sequence fields match exactly; 0 duplicate HS codes; 2,225 strict 8-digit codes; 15 codes are not strict 8-digit.
- Descriptions are blank in 5 import rows and 9 export rows, consistently across each Value/Quantity pair.
- Quantity units are mixed and must remain unaggregated: Import KGS 108, NOS 25, CBM 1, LTR 1, blank/whitespace 1; Export KGS 1,444, NOS 642, SQM 79, PRS 29, MTR 15, CTM 11, KG 6, LTR 6, TON 5, CRT 1, blank/whitespace 2. Preserve original units. Do not silently pad non-8-digit codes or impute blank units/descriptions.
- Pair status: IMPORT PAIR PASS; EXPORT PAIR PASS. HS8-only classification remains PARTIAL pending correct DGCIS mapping review.

## 4. FY2026-27 April–September trade-value snapshot
These DGCIS/TIA country-wise files are India trade with partner PERU: IMPORT means India's imports from Peru; EXPORT means India's exports to Peru. Period is six months only, April–September 2026, not a full fiscal year.

- India imports from Peru: USD 4,132.991 million; INR 39,228.213 crore.
- India exports to Peru: USD 739.397 million; INR 7,035.734 crore.
- Derived six-month merchandise trade deficit: USD 3,393.594 million. This is a simple difference of the two matching-period Library extracts, not a full-year or audited national balance.
- Monthly USD million:
  - Import: Apr 1,261.656; May 781.519; Jun 483.944; Jul 775.133; Aug 304.970; Sep 525.769.
  - Export: Apr 122.633; May 139.544; Jun 117.368; Jul 124.355; Aug 125.748; Sep 109.749.
- Import top concentration: HS 71081290 unwrought gold USD 3,416.070m (82.654%); HS 26030000 copper ores/concentrates USD 604.273m (14.621%); combined 97.274%; top-10 99.399%.
- Export top lines: HS 87032291 passenger motor cars USD 71.022m (9.605%); HS 87112029 motorcycles 75–250cc USD 57.230m (7.740%); HS 87032120 three-wheelers USD 46.491m (6.288%); HS 53050040 coir pith USD 42.625m (5.765%); HS 76149000 stranded wire/cables USD 36.371m (4.919%); top-10 51.485%.
- No quantity totals are calculated because multiple incompatible units occur in both directions. A nonblank quantity cell count is not treated as shipment volume or completeness.

## 5. GCR priority interpretation — research-only, not an equity call
- 40% bilateral trade scale: strong two-way trade scale is visible in the six-month extracts, but import concentration is extreme and period is incomplete.
- 25% strategic commodity/input: gold and copper ores dominate imports; vehicle/three-wheeler, textiles/coir, wire/cable and pharmaceutical goods appear among exports. These are commodity/sector transmission hypotheses only.
- 20% Indian listed issuer earnings transmission: India Embassy Lima page lists Indian companies operating in Peru including Sun Pharma, Bajaj Auto, TVS, Hero Motors and Indian IT companies. This establishes presence/market channels, not company-specific HS8 shipment attribution, revenue materiality or current quarter earnings transmission.
- CAG Hindustan Copper audit notes historical India copper-concentrate imports relied on external sources and Peru accounted for 12% in 2019-20; this is historical sector context only, not current company procurement attribution.
- 10% geopolitical/tariff/policy/logistics shock and 5% source timeliness/provenance: official TIA states data coverage through Sep-2026 and current data classified using latest 2026-27 DGCIS mapping. Exact user-side filter receipt, retrieval receipt and mapping workbook bytes/hash were not included with these Library uploads; mapping vintage/source receipt QA remains PARTIAL.
- No synchronized NSE issuer price/volume, sector relative strength, INR/USD, gold/copper, VIX, dated policy/catalyst and final FPI/DII event panel was captured. Issuer-level transmission and 1–5 session equity edge remain UNKNOWN / NOT_RANKED. No stock selection, trade recommendation or composite score.

## 6. Exact remaining gates
1. Obtain October-2026 onward monthly IMPORT/EXPORT HS8 Value and Quantity as each month becomes available; FY26-27 currently only Apr-Sep (6/12 months).
2. Obtain/retain official TIA extraction filter receipt and original applicable DGCIS 2026-27 mapping workbook bytes/hash; resolve the 10 import and 15 export non-8-digit codes without padding guesses.
3. Build issuer-specific exposure only from audited filing, named counterparty, shipment/order or subsidiary financial evidence; do not infer company identity from HS8 alone.
4. Only then build synchronized dated NSE/sector/FX/commodity/VIX/final FPI-DII event panel and test the 1–5 session hypothesis.

## 7. Project invariants and acceptance
- Fixed 63-country cohort unchanged. Country-specific IMPORT_HS8 Value+Quantity and EXPORT_HS8 Value+Quantity remain mandatory before any country-to-India-equity comparison.
- Research-only GCR weights remain 40/25/20/10/5; no normalized cohort score until comparable evidence exists.
- ₹0; free official sources only; no paid APIs, CAPTCHA bypass, or external contact.
- UNKNOWN neither PASS nor FAIL. Missing full-year/mapping/issuer/market gates remain PARTIAL/UNKNOWN.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, cohort rebuild or trade-rule change.
