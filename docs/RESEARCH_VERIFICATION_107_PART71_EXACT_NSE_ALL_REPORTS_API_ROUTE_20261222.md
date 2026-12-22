# PRECISION-WIRES Research Verification 107 — Part-71
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — exact NSE All Reports archive route specification for the two missing raw sessions
Decision: PART71_EXACT_ALL_REPORTS_API_CONTRACT_IDENTIFIED__DATE_SPECIFIC_PAYLOADS_STILL_UNAVAILABLE__198_OF_200_BLOCKED

## 1. Mandatory continuity / duplicate-work audit
- Re-read current Master Continuity Ledger (pre-Part-71 blob SHA bcc4582e5887602c99dbcf3e13da36d2078bf2e3) and Part-70 report + QA.
- Library search reused Part-94 canonical 200-session recovery report/QA and its unresolved-file inventory. Reused Part-69 public daily research-data eligibility findings and Part-70 exact archive URL failures.
- Do not re-run the 198 accepted sessions, the 200-session panel, Engine A–E, CORE-672, or the earlier archive inventory.
- Canonical unresolved targets remain exactly: 2026-02-01 (349303 bytes; SHA-256 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247) and 2026-11-08 (387893 bytes; SHA-256 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8).

## 2. New high-impact finding: exact date-specific NSE All Reports API contract
The official NSE All Reports page explicitly lists “Full Bhavcopy and Security Deliverable data” in the Equities > Daily Reports section and exposes a Date input for report selection (official page: https://www.nseindia.com/all-reports).
A reproducible request contract for this named report is:
GET https://www.nseindia.com/api/reports?archives=<URL-ENCODED-JSON>&date=<DD-MMM-YYYY>&type=equities&mode=single
archives JSON (before URL encoding):
[{"name":"Full Bhavcopy and Security Deliverable data","type":"daily-reports","category":"capital-market","section":"equities"}]
Exact target request dates:
- 01-Feb-2026
- 08-Nov-2026
This corrects the prior Part-70 shorthand that described only a generic /api/reports route concept. The archive object name and all routing fields are now explicitly pinned. The parameter contract is independently corroborated by publicly indexed client request examples; it is not an official NSE API specification. Treat the API as undocumented/unstable and do not claim NSE guarantees it.

## 3. Execution attempt and limitation
- Attempted both exact date-specific GET request URLs through the available browser retrieval path; both were inaccessible and returned no readable response body.
- Direct runtime HTTPS tests to nsearchives.nseindia.com and archives.nseindia.com failed at DNS/network resolution before HTTP response. No NSE HTTP status, body, file bytes, response headers, receipt, actual size, SHA-256, or DATE1 can be asserted.
- This is an execution-environment limitation, not evidence that NSE does not hold the files or that the files are unavailable through a normal browser session.
- No authenticated user browser/session, NSE account, or portal access was assumed or used.

## 4. Route acceptance matrix
| Target | Exact date parameter | Correct archive name/schema | Response body | Raw acceptance |
|---|---|---|---|---|
| 2026-02-01 | 01-Feb-2026 | identified | unavailable | UNKNOWN |
| 2026-11-08 | 08-Nov-2026 | identified | unavailable | UNKNOWN |

The filtered third-party 08-Nov mirror remains rejected from Part-70; it is not used as a substitute. No substitute format accepted.

## 5. Integrity / research gate
- Canonical raw sessions: 200
- Accepted original raw bytes + SHA-256 + DATE1: 198
- Original payloads newly recovered in Part-71: 0
- Remaining UNKNOWN: 2
- Accepted mismatches: 0
- 200/200 raw integrity: NOT PASS / BLOCKED
- Historical PIT membership, per-session ISIN continuity and MII semantics remain separate open gates; this API-route clarification does not close them.
- V11.4 selector remains NOT VALIDATED; B remains UNKNOWN/NOT_AUTHORIZED; GCR remains paused.

## 6. Invariants
No synthetic rows, date relabelling, guessed mapping, forward-fill, mirror substitution, backtest, workflow dispatch, production/selector/ranking/threshold changes, Engine A–E / CORE-672 rebuild, external contact, paid API or spend. ₹0. UNKNOWN is not PASS or FAIL.

## 7. Next admissible action
Use the exact date-specific All Reports API request above in a normal NSE-enabled browser/network session for each date. Download the returned original file bytes without rewriting; record final response URL/status, response headers, retrieval timestamp, byte count, SHA-256 and embedded DATE1. Accept each target only if every canonical field matches its manifest. If inaccessible, preserve UNKNOWN and 198/200 BLOCKED. No third-party filtered copy or alternate-format substitution.

Sources reviewed:
- Official NSE All Reports page: https://www.nseindia.com/all-reports
- Publicly indexed request example showing the named report's archives JSON and date/type/mode parameters: https://stackoverflow.com/questions/788... (example indexed in search results; non-official and not a guarantee).
- Official NSE circular NSE/MSD/74764 confirms Bhavcopy dissemination on All Reports and Extranet path; it does not specify the Full Bhavcopy API.
