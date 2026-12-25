# PRECISION-WIRES V11.3 — Research Verification 107, Part-66
Date: 21-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — validate date eligibility and official raw-source recovery path for the two missing canonical session files
Decision: PART66_BOTH_SUNDAY_DATES_CONFIRMED_AS_NSE_SPECIAL_TRADING_SESSIONS__OFFICIAL_REPORT_ROUTE_LISTED__RAW_PAYLOAD_DOWNLOAD_UNAVAILABLE__198_OF_200_GATE_STILL_BLOCKED

## 1. Mandatory continuity preflight / PASS reuse
- Re-read GitHub Master Continuity Ledger through Part-65; current pre-task ledger blob SHA-1: 4ff87d201ec3f46d85acf273809454954d7064ce.
- Re-read Part-65 report and reused its 198/200 consolidated raw-file status, exact two missing filenames, expected byte counts and manifest-reference SHA-256 values. No repeated Library/GitHub inventory sweep.
- Reused Part-64 Run #553 shadow-metrics report and its explicit prohibition on V11.4 promotion while session-spine/PIT/source-permission gates remain open.
- Library search reused Part-34 identity crosswalk, Part-35 rename audit, Part-39 unresolved reconciliation and Part-41 official identity route triage. Prior PASS items were not recomputed. No Engine A–E, CORE-672, selector, ranking or production work was rebuilt.

## 2. High-impact date-semantic finding
The two missing file dates are Sundays, but neither is an invalid market date:
- 2026-02-01: NSE Capital Market circular NSE/CMTR/72349 (Circular 11/2026, 16-Jan-2026) explicitly announced a live trading session on Sunday 01-Feb-2026, with normal market 09:15–15:30. The circular copy inspected is hosted by a trading-member site and reproduces the NSE circular; its primary NSE-hosted PDF bytes were not retrieved in this part.
- 2026-11-08: NSE Capital Market circular NSE/CMTR/76941 (Circular 149/2026, 19-Oct-2026) explicitly announced Muhurat trading on Sunday 08-Nov-2026. The NSE-hosted circular search result confirms the special session. NSE's 2026 holiday page independently notes Muhurat trading on that Sunday.
- Therefore the Sunday weekday alone is not grounds to reject either manifest date. Do not remove either date from the canonical expected-session set on weekday logic.

## 3. Official-source route assessment and bounded retrieval attempts
- NSE's public All Reports page lists “Full Bhavcopy and Security Deliverable data” and “CM - MII - Security File” as date-driven report types. This confirms a public website report-discovery route, but the page view does not expose the exact date-selected response payload or a retrieval receipt.
- A third-party NSE dataset catalog documents the official-host full-bhavdata URL pattern: https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{DDMMYYYY}.csv. Exact candidate URLs:
  - https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_01022026.csv
  - https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_08112026.csv
  The URL pattern is secondary-source documentation of a file path on the NSE archive host; it is not proof that either exact file is present or downloadable.
- Web open attempts for both exact candidate URLs returned inaccessible/internal-error responses. Container retrieval attempts also failed; direct runtime DNS resolution for nsearchives.nseindia.com returned temporary name-resolution failure. No HTTP status, response body, CSV bytes, content length, ETag, retrieval timestamp or SHA-256 was obtained.
- No GitHub Actions workflow was dispatched. No automated NSE acquisition was attempted through the repository. The route remains a candidate public route, not a successful retrieval.

## 4. Raw-file status — unchanged
| Expected original file | Manifest reference size | Manifest reference SHA-256 | Part-66 actual-byte status |
|---|---:|---|---|
| sec_bhavdata_full_01022026.csv | 349,303 | 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247 | NOT RETRIEVED / UNKNOWN |
| sec_bhavdata_full_08112026.csv | 387,893 | 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8 | NOT RETRIEVED / UNKNOWN |

- Expected sizes/hashes above remain manifest reference values only; they are not measured against actual bytes.
- Consolidated verified raw files remain 198/200. Raw source integrity remains NOT PASS.
- No archive CRC, actual byte count, SHA-256, embedded DATE1, source receipt or publication provenance was verified for either missing file.

## 5. Hard-gate disposition / next admissible action
- Part-66 closes only the date-semantic question: both dates are valid NSE special trading-session dates.
- Part-66 does not recover either payload and does not close raw-session integrity, PIT membership/ISIN or source-permission gates.
- Next exact action: retrieve the exact two date-selected Full Bhavcopy CSVs through the NSE All Reports public UI or an available network path, preserving original response bytes and receipt metadata. Then verify archive/file integrity as applicable, exact expected byte count, SHA-256 and exactly one embedded DATE1 matching the canonical manifest. Keep source provenance/publication evidence as a separate check.
- If direct public retrieval remains unavailable, user-provided original CSVs or the exact named source bundles are required. No substitute dates, current snapshots, guessed mappings or synthetic rows.

## 6. Invariants
₹0 spend; free official sources only; no paid API, licence, external contact, workflow dispatch, fresh backtest, 200-session rebuild, Engine A–E/CORE-672 rebuild, selector/ranking/threshold change, production integration or synthetic data. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 remain unchanged.

## 7. Evidence references
- NSE All Reports: https://www.nseindia.in/all-reports
- NSE 2026 equity holidays / Muhurat note: https://www.nseindia.in/resources/exchange-communication-holidays?apiversion=v2
- NSE Muhurat circular NSE/CMTR/76941: https://archives.nseindia.com/content/circulars/CMTR76941.pdf
- NSE Budget Sunday session circular reference NSE/CMTR/72349, reproduced in the inspected circular copy: https://www.steelcitynettrade.com/Circulars/Live%20Trading%20Session%20on%20February%2001%2C%202026%20%E2%80%93%20Presentation%20of%20Union%20Budget.pdf
- Secondary URL-pattern reference: https://github.com/Praglitch/market-data-feed/blob/main/docs/data-catalog.md

