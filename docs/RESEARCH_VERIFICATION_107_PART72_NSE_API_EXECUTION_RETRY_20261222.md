# PRECISION-WIRES Research Verification 107 — Part-72
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — execute the pinned NSE All Reports date-specific request for the only two unresolved canonical sessions
Decision: PART72_BOTH_EXACT_NSE_DATE_REQUESTS_RETRIED__ACCESS_UNAVAILABLE__NO_ORIGINAL_PAYLOAD_RECOVERED__198_OF_200_BLOCKED

## 1. Mandatory continuity and duplicate-work preflight
- Re-read Master Continuity Ledger through Part-71; pre-Part-72 ledger blob SHA: 9696c06abf39091c3fe147fb3a160b60b670389e.
- Re-read Part-71 exact API route report and Part-70 payload recovery report.
- Searched Library for the canonical 200-session manifest, Part-93 and Part-94 reconciliation/recovery records and archive-5 references. Part-94 confirms the retained archive-5 contributes 10 additional files; the only two remaining canonical UNKNOWN sessions are still 2026-02-01 and 2026-11-08.
- PASS union of 198 raw files was not rebuilt or rehashed. No Engine A–E, CORE-672 or Production Selector work repeated.

## 2. Exact API execution (both canonical dates)
Used the exact Part-71 request contract:
GET https://www.nseindia.com/api/reports?archives=<URL-encoded [{"name":"Full Bhavcopy and Security Deliverable data","type":"daily-reports","category":"capital-market","section":"equities"}]>&date=<DD-MMM-YYYY>&type=equities&mode=single

Requests executed:
1. date=01-Feb-2026
2. date=08-Nov-2026

Result for both: NSE endpoint inaccessible through the available retrieval/browser execution path (tool returned internal/access error; no response body). No download URL, redirect target, HTTP status, response headers, file bytes, receipt, actual byte count, SHA-256 or embedded DATE1 was returned. This is an execution-access limitation and is not proof the source files do not exist.

## 3. Canonical targets and acceptance
| Date | Expected bytes | Expected SHA-256 | Actual bytes/hash/DATE1 | Result |
|---|---:|---|---|---|
| 2026-02-01 | 349303 | 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247 | unavailable | UNKNOWN |
| 2026-11-08 | 387893 | 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8 | unavailable | UNKNOWN |

No substitute or filtered mirror accepted. The Part-70 08-Nov mirror remains rejected because it is selected-series filtered and mismatches both canonical byte size and SHA-256.

## 4. Integrity gate
- Canonical sessions: 200
- Existing original raw byte + SHA-256 + DATE1 verified union: 198
- New original payloads recovered in Part-72: 0
- Remaining UNKNOWN: 2
- Accepted mismatches: 0
- Full raw integrity: NOT PASS / BLOCKED at 198/200.
- Historical PIT membership, per-session ISIN continuity and MII semantics remain open independently. V11.4 historical selector remains NOT VALIDATED.

## 5. Invariants
No synthetic rows, substitution, date relabelling, guessed mapping, forward-fill, mirror acceptance, backtest, workflow dispatch, production/selector/ranking/threshold change, Engine A–E or CORE-672 rebuild, external contact, paid source or spend. ₹0. UNKNOWN remains neither PASS nor FAIL.

## 6. Next admissible action
The exact API contract is now exhausted from this environment. The next required evidence is a user-accessible normal NSE browser/network session or a directly supplied original downloaded response for each date. Preserve the downloaded file unmodified and its receipt/response metadata; verify exact byte count, SHA-256 and DATE1 against the canonical manifest. If that access is not available, retain 198/200 BLOCKED; do not cycle the same inaccessible URL again or accept third-party substitutions.
