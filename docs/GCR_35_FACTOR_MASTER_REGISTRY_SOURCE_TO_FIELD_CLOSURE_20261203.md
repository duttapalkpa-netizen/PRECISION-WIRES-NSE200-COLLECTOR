# GCR F01-F35 Master Registry — Initial Source-to-Field Closure
Date: 2026-12-03 (Asia/Kolkata)
Source basis: Library PDF "Global Capital Rotation Overlay — 35-Factor Registry ও H+1 H+3 H+5 Backtest Design.pdf", v0.1, 03-Dec-2026.
Registry file: `data/gcr/GCR_35_FACTOR_MASTER_REGISTRY_20261203.csv`

## Result
- 35/35 factor IDs instantiated, preserving the PDF's F01-F35 numbering and A-G grouping.
- Mandatory registry columns populated for all 35 rows: unit/scale, primary/secondary source, endpoint verification state, native frequency, observation timezone, release lag, available_at rule, append-only vintage, transform, sign hypothesis, missing policy, quality checks, license note, status.
- This is a **design registry / source-to-field worklist**, not 35 verified feeds. No raw source observations were downloaded or admitted and no backtest was run in this bounded task.
- Initial status distribution: TO_VERIFY 24; BLOCKED 11; VERIFIED 0.
- BLOCKED rows: F05, F06, F08, F11, F12, F17, F18, F29, F31, F34, F35. These are derived factors with unresolved parent/definition/data gates or known source retrieval gaps; they must not be treated as zero or PASS.
- Derived factor dependencies are explicit: F05←F01,F03; F06←F01,F02; F08←F07; F11←F10,F01; F12 requires a formally defined India real-yield input and F03; F17←F16; F29 requires sector and Nifty index series.
- F16 and F18 retain distinct FPI categories/vintages; F26 exchange provisional flow is not a substitute for depository/custodian FPI. F21 is gross SIP contribution; net subscriptions/redemptions remain separate.
- F07 has an RBI→FBIL splice boundary of 2018-07-10 per the PDF's verified note; continuity and publication timing remain to be checked on raw values. F14 RBI weekly reserves remains a source gate. F31 official delivery endpoint remains unresolved. F34-F35 require historical vintage archives and are slow regime filters only.
- The PDF's 1-session US holiday fill limit applies to F01-F06 only; other factors retain source-specific missing rules. No global forward-fill is allowed.

## External official-source cross-check performed in this task
- RBI's official Data Releases page lists daily reference-rate releases and weekly statistical supplements. RBI WSS pages explicitly state FBIL took over USD/INR reference-rate dissemination from 10-Jul-2018 and show FBIL forward-premium series from 13-Oct-2023. This corroborates source identity/splice context, not a verified raw daily archive or exact intraday release timestamp.
- The PDF's own page 10-11 source caveats are preserved: Treasury feed format/start-date check; FBIL publication-time check; NSDL provisional/custodian separation and publication-time check; NSE legacy/UDiFF parser and delivery URL; AMFI listing-date/gross-vs-net; EIA WPSR schedule; World Bank vintage archives; RBI weekly reserves.
- No unverified URL or endpoint has been fabricated in the CSV. Exact dataset IDs/URLs remain TO_VERIFY where not independently evidenced.

## Next gates (bounded, no production changes)
1. Close official endpoint, dataset ID, licence/terms and historical coverage for F01-F04, F07, F09-F10, F13-F16, F19-F28, F30, F32-F33.
2. Resolve/validate F14 RBI WSS weekly reserve series and F31 official NSE delivery file route before ingestion.
3. Obtain permitted official historical FPI data with source-specific vintage and publication timestamps; do not substitute provisional exchange values.
4. Define India real-yield formula and vintage inputs for F12; confirm World Bank historical vintage archive access for F34-F35.
5. Only after each row's source contract passes, admit raw immutable bytes + manifest and mark that row VERIFIED. Until then no factor is admitted to a composite score.

## Acceptance
- Registry schema and all 35 IDs: COMPLETE (design-level).
- Source/endpoint verification: PARTIAL / 0 VERIFIED.
- Raw archive and PIT observation panel: NOT STARTED / NOT ACCEPTED.
- H+1/H+3/H+5 backtest: NOT RUN / UNKNOWN.
- GCR: NOT COMPLETE / NOT CERTIFIED.
- Project invariants unchanged: ₹0; free official sources only; no external contact; UNKNOWN neither PASS nor FAIL; no production selector/ranking/threshold/CORE-672/Engines A-E/IPO-PLX changes.


## Bounded verification tranche 1 — U.S. Treasury F01-F04 (2026-12-03)
Official Treasury XML feed documentation was inspected directly.
- Common XML endpoint: `https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml`.
- Nominal dataset key: `daily_treasury_yield_curve`; year parameter: `field_tdr_date_value={yyyy}`; available history begins in 1990.
- Real dataset key: `daily_treasury_real_yield_curve`; same year parameter; available history begins in 2003.
- F01 = nominal 10Y column; F02 = nominal 2Y column. F03 = real 10Y TIPS column; F04 = real 5Y TIPS column.
- Treasury documents NY market inputs at/near 15:30 local time. The current-year pages exposed different publication timestamps in inspected examples (e.g. 16:10 UTC and 20:46 UTC); therefore a fixed D+1 morning release rule is not supported. Capture the actual per-vintage published/retrieved timestamp and do not backdate availability.
- The XML documentation specifies GET/XML, standard HTTP response codes, year/month/all-time parameters and zero-based pagination; page 0 is first and 300 rows are returned by default. The documented historical start dates are 1990 nominal and 2003 real.
- 2021-12-06 nominal/real yield-curve methodology transition to monotone-convex spline is documented; retain methodology-regime metadata in raw manifest.
- This closes the **official endpoint identity, dataset key, tenor field, native daily frequency, and published history-start-date** sub-gates for F01-F04. It does NOT close publication-time PIT proof, terms/licence review, raw-byte manifest, checksum, or historical vintage reconstruction. Accordingly all four factor statuses remain TO_VERIFY; none is promoted to VERIFIED.

Evidence:
- Treasury XML feed specification: https://home.treasury.gov/treasury-daily-interest-rate-xml-feed
- Treasury interest-rate definitions/methodology: https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics
- Nominal current-year table and displayed publication timestamp: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve
- Real current-year table and displayed publication timestamp: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve

Updated tranche result: F01-F04 endpoint/field/history sub-gates = 4/4; fully VERIFIED factors = 0/4. No raw series ingestion or backtest performed.