# Research Verification 126 — Official UDiFF Sample-Artifact Availability Check

Date: 10-Dec-2026 (Asia/Kolkata)
Scope: Bounded follow-up to RV125; inspect official NSE-published UDiFF format/sample artifact availability and determine whether a format-specific validator can be grounded without guessing. Research-only; ₹0.

## 1. Continuity and reuse
- Re-read current Master Continuity Ledger (pre-task blob `5302f2bcec88485f111fe32e4fd4b6a0ff44735c`) and RV125 (blob `1d151f930e8cd1169e3244c4bdff16399ac45e4f`).
- Reused RV122/RV123/RV124/RV125 findings. No production changes, no workflow dispatch, no bulk market-data collection.

## 2. Official NSE source inspection
- Opened NSE Forms & Formats page, last updated 30-Jun-2026.
- The page describes UDiFF as the standardized Unified Distilled File Formats and lists UDiFF guidance/catalogue versions 1.0–4.0.
- It explicitly lists:
  - CM Bhavcopy file format and sample test report.
  - Official XLSX: `https://nsearchives.nseindia.com/web/mediaattachment/2026-06/UDiFF_trade_and_Bhavcopy_file_formats_20260630115803.xlsx`
  - Official Bhavcopy sample ZIP: `https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Bhavcopy.zip`
- NSE page identifies `dl-eod-ops@nse.co.in` for Bhavcopy format clarifications. No contact was made.

## 3. Retrieval outcome
- Attempted to retrieve the official XLSX and official sample ZIP as individual published downloads (not a market-date archive and not bulk scraping).
- Both downloads failed in this execution environment. The web page links are visible, but their binary contents could not be inspected.
- Consequently, no workbook sheet names, field names, data types, mandatory fields, date semantics, sample rows, ZIP members, byte counts or SHA-256 hashes are claimed.
- No UDiFF validator was written because its schema cannot be responsibly inferred from link labels or legacy CSV headers.

## 4. Correct interpretation of the user's public-data position
- NSE's All Reports page exposes CM-UDiFF Common Bhavcopy Final (ZIP) as a public report and states the old CM Bhavcopy CSV reports are discontinued effective 08-Jul-2024.
- NSE Website Terms contain an exception for information/content "available for download" from the general copying/storing restriction, but separately prohibit systematic or automated data collection (including scraping, data mining, extraction and harvesting).
- NSE Disclaimer's free research-oriented data paragraph also imposes institutional-category eligibility and applicable NSE terms. This is distinct from ordinary access to a report displayed as publicly downloadable.
- Therefore: the user's view that public reports are useful and can be manually accessed is acknowledged. However, public visibility alone does not establish blanket permission for systematic automated harvesting, bulk archival, GitHub redistribution or use outside the applicable terms. No legal conclusion is made here.

## 5. Gate decision
| Gate | Result |
|---|---|
| Official UDiFF format/sample links identified | PASS |
| Official page provides current format references | PASS |
| Official XLSX binary retrieved and inspected | NOT_RETRIEVED |
| Official sample ZIP retrieved and inspected | NOT_RETRIEVED |
| UDiFF field/schema contract established | UNKNOWN |
| Dedicated UDiFF validator | NOT_STARTED — correctly withheld pending schema |
| 12 missing market-date payloads | NOT_ACQUIRED |
| 200-distinct-session panel | BLOCKED |

## 6. Progress Log
Completed:
- Verified official UDiFF format and sample-test links directly on NSE Forms & Formats.
- Confirmed that NSE publishes both a format workbook and a Bhavcopy sample ZIP.
- Clarified that public-download access and systematic automated collection are separate policy questions.

Rejected / not performed:
- No guessed schema; no legacy validator reuse against UDiFF.
- No automated date-range harvesting, scraping, undocumented endpoint probing, third-party mirror, external contact or production workflow.
- No claim that sample files were inspected or that the 12 missing sessions were acquired.

Next:
- Obtain the two exact official sample artifacts through the user's normal browser download if the runtime continues to block them, or retry a permitted single-file public download in a later bounded task.
- Inspect actual workbook and ZIP members; record SHA-256, schema, source date, and sample row QA.
- Build UDiFF-specific fail-closed validator and fixtures only after schema inspection.
- Separately keep the 12 missing market-date files blocked until a lawful, permitted access/retention route is established.

## 7. Protected invariants
₹0; free official sources only; no synthetic market rows, forward-fill, guessed mappings, fabricated timestamps or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX and GCR pause state unchanged.
