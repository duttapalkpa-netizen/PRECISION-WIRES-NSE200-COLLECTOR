# Research Verification 125 — NSE UDiFF Format, Access and Retention Permission Gate

Date: 10-Dec-2026 (Asia/Kolkata)
Scope: One bounded official-source policy and report-format verification after RV124. Research-only; ₹0; no data acquisition; no production changes.

## 1. Continuity and reuse
- Re-read the current Master Continuity / Acceptance Ledger (pre-task blob `b693a004877b3b9f0ac8fbe77558d90319d64bec`) and RV124 (blob `58cc9ae17360bbc2927e772d4a99bf39eb18de6c`).
- Reused RV122/RV123/RV124 evidence; no archive replay, code changes, workflow dispatch or market-data download.

## 2. Official NSE report format
- NSE All Reports lists `CM-UDiFF Common Bhavcopy Final (zip)` and separately lists `Full Bhavcopy and Security Deliverable data`.
- The same page explicitly says legacy `CM - Bhavcopy(csv)` and `CM - Common Bhavcopy(csv)` were discontinued effective 08-Jul-2024; users are directed to the UDiFF ZIP.
- NSE Forms & Formats page says UDiFF CM Bhavcopy file format and sample test report are available; it identifies `dl-eod-ops@nse.co.in` for CM Bhavcopy file-format clarifications.
- The public page extraction confirms report names and format family, but does not expose a documented, date-specific download API/request contract, payload URL pattern, or retention permission for this research use.
- Crucial compatibility finding: RV124 validator currently expects legacy six-column CSV headers (`SYMBOL`, `SERIES`, `DATE1`, `CLOSE_PRICE`, `DELIV_QTY`, `DELIV_PER`). It is NOT yet validated against the current UDiFF ZIP schema. Therefore it must not be used to validate UDiFF payloads until a format-specific adapter and official sample-file tests exist.

## 3. Access, automated collection and retention rules found
- NSE Website Terms of Use state that content/data may not be copied, reproduced, uploaded, transmitted, stored in an electronic retrieval system, disseminated or distributed without prior written NSE permission, except where the information/content is available for download. The same terms prohibit systematic or automated data collection (including scraping/data mining/data extraction/data harvesting) without express written consent.
- NSE website disclaimer states research-oriented data access without cost is subject to an aggregate 2GB SEBI threshold and NSE terms, and is restricted to individuals from accredited academic institutions, recognized research organizations and think tanks. It also says an NDA may be required and periodic research usage/progress reports may be required.
- NSE's Data for Research page describes an application process for academic/non-commercial research via a Data Seeking Request Form sent to NSE EPR. This is not proof that this user/project is eligible or approved.
- These sources do not establish that this project/user has the required institutional status, approval, written consent, NDA (if required), or permission to retain downloaded raw payloads in a GitHub repository/artifact.
- No external contact was made. No terms were accepted on the user's behalf. No files were downloaded, copied, stored or redistributed.

## 4. Source references
1. NSE All Reports: https://www.nseindia.com/all-reports
2. NSE Forms & Formats (UDiFF file formats and sample test files): https://www.nseindia.com/resources/forms-formats-members
3. NSE Website Terms of Use: https://www.nseindia.com/static/nse-terms-of-use
4. NSE Disclaimer (updated 06-Nov-2026): https://www.nseindia.com/static/nse-disclaimer
5. NSE Data for Research: https://www.nseindia.com/static/research/initiatives-data-for-research
6. NSE Data Sharing & Usage Policy: https://www.nseindia.com/static/market-data/nse-data-policy

## 5. Gate decision
| Gate | Result |
|---|---|
| Current CM report name / UDiFF ZIP format identified | PASS |
| Legacy CM CSV discontinued notice verified | PASS |
| Official UDiFF format/sample files publicly referenced | PASS |
| Exact dated selector/download request contract | UNKNOWN / NOT_DOCUMENTED |
| RV124 legacy validator compatible with UDiFF ZIP | NOT_COMPATIBLE / NOT_TESTED |
| Automated collection permission | NOT_GRANTED / UNKNOWN |
| Raw-file retention permission for this project/repository | UNKNOWN / NOT_ESTABLISHED |
| Institutional eligibility / NSE research approval | UNKNOWN |
| 12 missing source payloads acquired | NOT_DONE |
| 200-distinct-session canonical panel | BLOCKED |

## 6. Required next action
STOP automated NSE acquisition and do not dispatch any collector. The next bounded task is a user-authorized permission/format handoff:
- Confirm whether the research is being conducted under an accredited academic institution, recognized research organization or think tank and whether NSE approval/data terms are already in place; do not infer this.
- If approval exists, use only the approved route and preserve the approval/terms receipt. If not, the user may decide whether to pursue NSE's official research application; no contact or submission will be made without explicit permission.
- Separately inspect the official UDiFF CM Bhavcopy format/sample files and build a dedicated UDiFF ZIP validator with exact source-date, row, byte/hash and provenance checks. Keep RV124 legacy validator as a distinct format validator.
- Only after both data-access/retention permission and UDiFF schema tests are accepted may a ≤10-minute acquisition task be considered for the 12 missing dates. Never automate/scrape the public website absent express written consent.

## 7. Progress Log
Completed:
- Official current report type and legacy-format discontinuation verified.
- NSE terms/disclaimer and research-access eligibility requirements reviewed.
- RV124 format-compatibility gap identified; no unsafe reuse proposed.

Rejected / not performed:
- No scraping, automated download, direct undocumented endpoint probing, third-party mirror, external contact, raw-file storage, workflow dispatch or production change.
- No claims of 12-file acquisition or 200-session acceptance.

Next:
- Resolve institutional eligibility / written permission / raw-retention boundary.
- Build and test a separate UDiFF ZIP schema validator from official sample files.
- Keep 12 missing dates UNKNOWN and canonical panel BLOCKED until both gates close.

## 8. Protected invariants
₹0; free official sources only; no synthetic market rows, forward-fill, guessed mappings, fabricated timestamps or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX and GCR pause state unchanged.
