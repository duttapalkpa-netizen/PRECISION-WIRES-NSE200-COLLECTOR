# PRECISION-WIRES Research Verification 106 — Part-46
Date: 17-Dec-2026 (Asia/Kolkata)
Scope: correct prior NSE cash-EOD URL, source visibility and permission gate; research-only.

## 1. Mandatory continuity preflight
- Re-read current Master Continuity Ledger; pre-Part-46 blob SHA: `77c50ca3a266bd06e14d3f5d81b743af49639928`.
- Re-read Part-45 report and QA; Part-45 remains blocked for exact 17-Dec raw bytes and Security Deliverable.
- Re-read Part-30 official single-date route and permission-boundary report; re-read Part-42 shortlist source context.
- Reused Run #498 / artifact #17017842403 and the 3,027-row universe. No 200-session rebuild, no repeat of completed source-provenance or High-Impact rule setup.

## 2. High-Impact-First application
- 60–100: active for this part — correct source path, original source receipt, exact bytes/hash, publication/retrieval evidence, current data integrity and execution/risk gates.
- 41–59: deferred — secondary context and refinements that cannot unlock candidate validity before raw source evidence.
- 1–40: parked — cosmetic reporting, unrelated symbol archaeology, broad Macro-Geo/GCR expansion.
- Mandatory provenance, identity, integrity, corporate-action, liquidity and material downside checks are hard gates regardless of score.

## 3. Part-45 route correction
- Part-45 tested `https://nsearchives.nseindia.com/content/cm/sec_bhavdata_full_17122026.csv`. That was the wrong path for this report type.
- Correct established Full Bhavcopy + Security Deliverable URL pattern is `https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_DDMMYYYY.csv`; for 17-Dec-2026 the exact candidate URL is `https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_17122026.csv`.
- Project collector `collector/nse_download.py` contains this exact nsearchives URL as the first URL in `download_full_delivery()`; historical project evidence also records successful use of the same path for 20-Nov-2026 with raw SHA-256. The separate module constant `LEGACY` uses `archives.nseindia.com` as a fallback and is not the preferred source.
- Direct web retrieval of the corrected 17-Dec URL returned an internal retrieval error; no HTTP status/body, exact bytes, byte count or hash was returned. Therefore corrected route identified, file availability still NOT VERIFIED.
- The accessible NSE All Reports page capture showed 17-Dec F&O reports but did not expose a 17-Dec cash-equity Full Bhavcopy row; the separate cash-equity search capture remained at earlier dates. F&O reports are not substitutes for cash-market data.
- Security-wise delivery file `MTO_17122026.DAT` was not verified or retrieved.

## 4. Permission boundary — no automated collection
- NSE Terms of Use, updated 15-Dec-2026, expressly prohibit systematic or automated data collection (scraping, data mining, extraction and harvesting). They also say downloadable content may be accessed/downloaded, subject to the other terms.
- No automated download, repeated endpoint probing, batch collection, workflow dispatch, paid access, external contact or permission request was made.
- Safe next step is one-date manual download by the user from the official NSE All Reports UI, only if the report is offered as downloadable content under the current UI terms. If a licence, payment or permission is required, stop; do not bypass.
- This is a research process boundary, not legal advice.

## 5. Candidate decision
- Reused 3,027 rows from Run #498 / artifact #17017842403 and retained five Part-42 names strictly as 16-Dec historical observations: PATELRMART, KOLTEPATIL, BLS, MARATHON, CENTUM.
- No 17-Dec prices, volume, delivery, current breakout, resistance, invalidation, entry levels or target rankings were generated.
- Target windows remain pending: +2% H+1; +5% H+1/H+3; +10% H+3; +15%/+20% H+5.
- Actionable finalists = 0. No calibrated probability claim.

## 6. Next executable gate
1. User downloads the 17-Dec-2026 Full Bhavcopy and Security Deliverable report manually from the official NSE UI, if available for download.
2. User uploads original, unedited files with the original filename and any UI receipt/URL; do not open/resave in spreadsheet software.
3. Verify bytes, file size, SHA-256, schema, DATE1, duplicate keys, Symbol+Series, missing-value sentinels and source metadata.
4. Reuse the existing 3,027 candidates and history; do not rebuild 200 sessions.
5. Calculate target-specific ranks and executable room only after all provenance, identity, integrity, liquidity and downside gates pass.

## Invariants
₹0; free official downloadable sources only; no automated collection; no synthetic rows, fabricated timestamps, guessed mappings, paid APIs, external contact or workflow dispatch. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.

## Decision
`PART46_CORRECT_NSE_PRODUCTS_CONTENT_ROUTE_IDENTIFIED__PART45_PATH_CORRECTED__17DEC_CASH_RAW_BYTES_NOT_RETRIEVED__NSE_AUTOMATED_COLLECTION_PROHIBITED__MANUAL_DOWNLOAD_AND_UPLOAD_GATE__3027_UNIVERSE_RETAINED__ACTIONABLE_FINALISTS_ZERO`
