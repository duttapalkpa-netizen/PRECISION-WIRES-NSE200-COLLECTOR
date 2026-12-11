# RV129 — Manual NSE UDiFF Missing-Session Intake Manifest (11-Dec-2026)

## Purpose and boundaries
This manifest defines the 12 previously identified missing DATE1 sessions. It does not initiate or authorize automated collection. Use only the NSE All Reports public interface and only where the specific report is offered for download under the applicable terms. No scripts, bulk automation, undocumented endpoints, third-party mirrors, or broad workflow dispatch.

## Source selection
On the official NSE All Reports page, select the report labelled **CM-UDiFF Common Bhavcopy Final (zip)** for each target date. The same page states that the old CM Bhavcopy CSV reports were discontinued effective 08-Jul-2024 and points users to the UDiFF ZIP report. Official page: https://www.nseindia.com/all-reports

## Target-date manifest
| DATE1 | Required report | Session basis | Intake status |
|---|---|---|---|
| 2026-11-08 | CM-UDiFF Common Bhavcopy Final (zip) | Muhurat live session — official NSE circular | MANUAL DOWNLOAD PENDING |
| 2026-02-01 | CM-UDiFF Common Bhavcopy Final (zip) | Union Budget live session — official NSE/clearing circular reference | MANUAL DOWNLOAD PENDING |
| 2026-02-02 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-03 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-04 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-05 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-06 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-09 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-10 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-11 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-12 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |
| 2026-02-13 | CM-UDiFF Common Bhavcopy Final (zip) | Weekday; no holiday listed for this date in 2026 CM holiday notice | MANUAL DOWNLOAD PENDING |

## Session-calendar correction
- 2026-11-08 is not a non-trading holiday for this purpose: NSE announced a Sunday Diwali Muhurat live trading session. See NSE Circular 149/2026 (Download Ref NSE/CMTR/76941, 19-Oct-2026): https://archives.nseindia.com/content/circulars/CMTR76941.pdf
- 2026-02-01 is not a non-trading holiday for this purpose: NSE issued a live trading session notice for the Union Budget Sunday. NSE Clearing's official circular references NSE CMTR Circular 11/2026 (Download Ref NSE/CMTR/72349, 16-Jan-2026): https://nsearchives.nseindia.com/content/circulars/CMPT72384.pdf
- The other ten listed dates are weekdays and are not in the 2026 CM holiday list (NSE Circular 172/2025): https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf

## Intake requirements after user-provided manual downloads
For each received original file:
1. Preserve the received bytes unchanged; do not rename the source object before hashing.
2. Record original filename, byte count, SHA-256, download date/time supplied by the user, and source report/date.
3. Confirm ZIP CRC/member integrity and actual member schema.
4. Require parsed TradDt/DATE1 exactly equal to the requested session date; reject missing/unparseable/mismatched dates.
5. Apply the UDiFF-specific validator only after checking its supported container/member format. The existing RV127 validator is scoped to the observed ZIP/CSV sample; do not assume .csv.gz or alternate layouts are compatible without a separate test.
6. Retain each raw file in Library under a descriptive date-specific name after validation; keep exact duplicates as duplicate evidence, not independent sessions.
7. No missing date is marked PASS until the original bytes and all QA evidence are present.

## Policy gate
NSE's current disclaimer says the free research-oriented-data facility excludes commercial/speculative/investigative use and is restricted to people from accredited academic institutions, recognized research organizations and think tanks, subject to NSE conditions/NDA/reporting. This project's trading-selection purpose must not be represented as eligible for that research facility without NSE confirmation. NSE Website Terms prohibit systematic/automated collection; the Terms' downloadable-content exception does not waive that separate automated-collection prohibition. This manifest therefore makes no automated request and does not claim a blanket manual-use license. User should download only through the public UI where the specific file is offered and under the displayed terms, then upload the original file here.

## Current decision
- Date list and special-session status: PASS (official circular evidence recorded).
- Exact NSE report selector label: PASS (official All Reports page).
- Any of the 12 raw files acquired by this manifest: NO.
- 12/12 session QA: NOT_STARTED.
- Canonical 200-distinct-session panel: BLOCKED until raw files are received and pass date/schema/hash checks.
- ₹0; no external contact, automated collection, or production changes.
