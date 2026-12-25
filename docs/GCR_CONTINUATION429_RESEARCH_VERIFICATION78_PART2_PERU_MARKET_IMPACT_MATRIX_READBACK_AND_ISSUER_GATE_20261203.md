# GCR Continuation 429 — Research Verification 78 Part 2: Peru market-impact matrix read-back and issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 country × HS8 product × Indian listed-issuer comparison; Peru bounded read-back audit; research-only; ₹0.
Decision: Existing FY2025-26 Peru mapped workbook and market-impact matrix are internally consistent on direction totals and leading import values. Existing Value–Quantity pair QA is reused, not rerun. Source receipt/effective mapping-vintage, issuer procurement allocation and synchronized NSE response remain NOT_ESTABLISHED. Peru main task remains BLOCKED / NOT_ACCEPTED; GCR remains NOT_COMPLETE.

## 1. Mandatory continuity / duplicate-prevention preflight
- Re-fetched repository default branch and the GCR C428 continuation report. C428 records that PER remains the active highest-priority task in the GCR queue; no country switch is authorized absent a newly updated queue explicitly ranking an independent task above PER.
- Reused C422 Stage-1 fixed-63 product/issuer bridge, C424 Malaysia/AWL bridge, C425 Chile/Kutch Copper bridge, and Peru C337/C338/C346-C353/C355/C356-C359/C363-C371 and C426-C428 reports as applicable. No completed Value–Quantity pair QA or prior country overlay was rerun.
- Fixed-63 cohort denominator remains 63. No rebuild, substitution or country promotion.

## 2. Peru Library inventory read-back
Current /Peru folder has IMPORT_HS8, EXPORT_HS8, HS8_MAPPING, MARKET_IMPACT and QA subfolders.
- FY2025-26 raw Import Value and Quantity files are present; mapped V2/V3 and QA artifacts are present.
- FY2025-26 raw Export Value and Quantity files are present; mapped V2/V3 and QA artifacts are present.
- FY2026-27 Apr-Sep Import Value/Quantity and Export Value/Quantity files are present.
- HS8 mapping file present: QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx (EXPORT and IMPORT tabs).
- Market-impact file present: Peru_India_Stock_Market_Impact_Matrix_FY2025-26.xlsx.
- V3 mapped/issuer bridge present: PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx.
- Library files' creation dates are 1-2 Dec 2026; no new raw trade upload or official TIA filter/export receipt later than the already audited set was identified in this preflight.
- Two V3 search index entries refer to the same workbook content family; they are not independent official source receipts.

## 3. Matrix read-back and arithmetic reconciliation
The V3 workbook IMPORT_QA records 154 Value rows and 154 Quantity rows, exact source sequence and pair identity PASS, zero duplicate HS codes, 154 normalized mapping joins, 14 verified leading-zero restorations, 17 description mismatches, one unit mismatch and one missing mapping unit. Its FY2025-26 Import Value total is USD 8,870,464,667.
The V3 workbook EXPORT_QA records 2,646 Value rows and 2,646 Quantity rows, exact source sequence and pair identity PASS, zero duplicate HS codes, 2,645 normalized mapping joins, one unresolved code, 22 verified leading-zero restorations, 265 description mismatches, 28 unit mismatches and three missing mapping units. Its FY2025-26 Export Value total is USD 1,149,132,060.
The Market Impact Matrix Executive Summary independently repeats those same direction totals. It also repeats:
- HS71081290 unwrought gold: USD 7,920,945,963; 89.2957% of the import basket.
- HS26030000 copper ores/concentrates: USD 720,592,696; 8.1235%.
- HS80011090 primary tin: USD 64,784,327; 0.7303%.
- CY2025 WITS/UN Comtrade copper partner shares: Peru 12.70% of India's HS260300 import value and 16.06% by quantity. This CY2025 denominator is not interchangeable with FY2025-26 HS8 totals.
The FY2025-26 import + export totals sum to USD 10,019,596,727. This is consistent in scale with the Embassy of India, Lima FY2025-26 aggregate statement (USD10.02bn), but this aggregate cross-check does not independently validate every HS8 line or mapping vintage.
The workbook totals and ratios were read back from the existing files; no raw pair QA was rerun. The report does not upgrade the prior PARTIAL_PASS status.

## 4. Evidence-backed product-to-issuer bridge
- Gold HS71081290: very large Peru-origin bilateral value in the user's Library dataset. Titan, Kalyan Jewellers and Senco Gold remain broad sector-watch names only. No Peru-specific supplier, purchase share, importer, refinery, shipment or issuer financial materiality is established.
- Copper HS26030000: Hindalco's copper supply-chain due-diligence report lists Peru among sourcing countries for 1-Aug-2024 to 30-Sep-2025. This is a country-origin sourcing channel, not Peru-specific tonnage, value, supplier or HS8 customs allocation to Hindalco. Adani Enterprises/Kutch Copper remains capacity/sector relevance only; Peru sourcing is not established. Hindustan Copper remains a sector benchmark, not a verified Peru importer.
- Tin HS80011090: bilateral product flow is present; importer and issuer dependency unknown.
- Copper scrap HS74040012 and molybdenum ores HS26139000: bilateral flows present; named listed importer/issuer attribution not established.
- Export leaders include passenger cars HS87032291 (USD125.396m), motorcycles HS87112029 (USD69.731m), cotton yarn HS52052310 (USD66.859m), three-wheelers HS87032120 (USD59.761m) and retail medicines HS30049099 (USD43.041m). These are product-country leads only; no exporter/brand/consignee fields allocate them to a named listed issuer.
- Company-country/product presence, historical sourcing or capability is not equivalent to national HS8 line allocation, current procurement materiality, earnings sensitivity or a dated catalyst.

## 5. Source-vintage and evidence gates still open
- The Library V3 sources/caveats tab records the 2025-26 QE/PC mapping workbook and raw file hashes, but no official user-side TIA filter receipt or authenticated extraction timestamp/timezone was included.
- FY2025-26 mapping is applicable only to its stated period. It does not certify FY2026-27 mapping applicability.
- FY2026-27 Apr-Sep files are not complete-year coverage; mapping/effective-vintage proof and official TIA query/export receipt remain NOT_CAPTURED.
- The previously recorded missing FY2025-26 March monthly Export payload and complete 12-month FY2025-26 monthly Import Value/Quantity payload remain missing. Annual data does not substitute for monthly data.
- Exact issuer customs counterparty, shipment, procurement share, supplier contract, unit-normalized physical volume and financial materiality remain UNKNOWN.
- Synchronized daily/weekly NSE stock and sector returns, FX, gold/copper/tin prices, freight, VIX, FPI/DII and matured H+1/H+3/H+5 response panel remain NOT_COMPUTED.
- No country score, 63-country rank, issuer materiality PASS, 1–5 session predictive edge or stock signal is authorized.

## 6. C429 decision and next executable action
C429 bounded matrix read-back is COMPLETED. The parent Peru task is still BLOCKED / NOT_ACCEPTED, not FULL_PASS. C428 queue stop remains in force; do not switch to another country without an explicitly updated queue authorization.
Reopen Peru only when one or more new accepted inputs arrive:
1. Official TRADESTAT/TIA query receipt with country, direction, FY, monthly/annual selection, HS level, Value/Quantity, currency/unit, URL, extraction timestamp/timezone and original bytes/hash;
2. missing FY2025-26 March Export and complete monthly Import Value/Quantity files;
3. official FY2026-27 QE/PC mapping bytes and effective-vintage evidence;
4. issuer shipment/counterparty/procurement evidence sufficient to allocate country-product exposure and quantify materiality.
Then proceed to a separate synchronized NSE/sector/FX/commodity/FPI-DII response gate. Do not infer or fabricate any missing field.

## 7. Invariants
₹0; free official sources only; no CAPTCHA bypass; no paid API; no external contact; fixed 63 cohort unchanged; UNKNOWN is neither PASS nor FAIL. CORE-672 (56×12), Engines A-E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, trading-rule or selector/weight changes.
