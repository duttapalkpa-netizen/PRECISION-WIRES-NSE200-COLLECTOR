# Research Verification 107 — Part-55 Canonical manifest × calendar cross-check
Date: 2026-12-21 (Asia/Kolkata)
Priority: 100/100
Scope: read-only reconciliation of retained canonical manifest and retained NIFTY50 calendar cross-check, with official NSE circulars used to validate exception classifications. No raw acquisition, code/test changes, workflows, backtests, production changes, or external contact.

## 1. Continuity preflight
- Re-read Part-54 branch ledger/report/QA and based this part on Part-54 final ledger commit `53b54621d1635c455a8ea35a1c43939e1c346cfd`.
- Reused Library canonical manifest `PRECISION_WIRES_RESEARCH_ONLY_CANONICAL_200_SESSION_SHA256_MANIFEST_20261216.json`, NIFTY50 calendar reconciliation `NIFTY50_calendar_reconciliation_2026-01-21_to_2026-12-09(2).csv`, Part-93/94 raw evidence, and prior Part-54 special-session audit. No PASS work or raw archive rebuilt.

## 2. Exact manifest/calendar comparison
- Canonical manifest: 200 entries; 200 unique dates; first 2026-02-01; last 2026-11-20.
- Retained NIFTY50 calendar file: 323 daily rows covering 2026-01-21 through 2026-12-09.
- All 200 manifest dates are present in the calendar file: 200/200 covered; 0 unmatched.
- For all 200 manifest dates, calendar classification is either REGULAR_WEEKDAY_SESSION or SPECIAL_WEEKEND_SESSION; expected_index_observation=True, observation_present=True, reconciliation=MATCH.
- 0 manifest dates classified WEEKEND_NO_REGULAR_SESSION or OFFICIAL_WEEKDAY_HOLIDAY.
- Exactly two manifest dates are SPECIAL_WEEKEND_SESSION: 2026-02-01 (Union Budget live trading) and 2026-11-08 (Diwali Muhurat live trading).
- 0 duplicate dates in the manifest.
- This proves consistency between the two retained artifacts. It is not an independent official NSE source-calendar acceptance because the NIFTY50 reconciliation file is a retained project artifact, not an NSE-issued calendar extract.

## 3. Official NSE calendar exception checks
- NSE/CMTR/71775, dated 12-Dec-2025, lists 15 Capital Market trading holidays for 2026.
- NSE/CMTR/72260, dated 12-Jan-2026, adds 15-Jan-2026 as a Capital Market trading holiday.
- NSE/CMTR/72349 confirms a special live Capital Market trading session on Sunday 01-Feb-2026 for Union Budget.
- NSE/CMTR/76941, dated 19-Oct-2026, confirms a special live Muhurat session on Sunday 08-Nov-2026.
- NSE/CMTR/77645 describes 28-Nov-2026 as a mock trading session. It is not treated as an ordinary live-market session and is not present in the 200-session manifest.
- These official circulars validate the important holiday/special-session exception rules. The manifest/calendar cross-check contains no dates falling on the listed weekday holidays or unannounced weekend sessions.

## 4. Reconciliation with raw-file evidence
- Part-94 remains the latest byte-level evidence: 198/200 original per-session files match expected byte size, SHA-256 and embedded DATE1; 0 mismatches among files actually recovered; 2 original payloads remain UNKNOWN.
- The 200/200 manifest/calendar date match does not recover or authenticate the missing raw bytes.
- Remaining UNKNOWN:
  - `sec_bhavdata_full_01022026.csv` — expected bytes/hash are manifest references only.
  - `sec_bhavdata_full_08112026.csv` — expected bytes/hash are manifest references only.
- Therefore date-spine consistency is PASS_WITH_SCOPE_LIMITATION; complete raw archive integrity remains BLOCKED at 198/200.

## 5. Gate status
| Gate | Part-55 state |
|---|---|
| Manifest uniqueness | PASS — 200/200 unique |
| Manifest/calendar coverage | PASS — 200/200 covered |
| Calendar expected/observed status | PASS_WITH_SCOPE_LIMITATION — 200/200 MATCH in retained project calendar |
| Official 2026 holiday/special-session exceptions | PASS for checked circulars |
| Independent official complete 200-date source calendar | NOT ESTABLISHED |
| Raw-byte archive | BLOCKED — 198/200 |
| PIT active/eligible membership | 0 accepted / BLOCKED |
| Historical session-level ISIN continuity | NOT ESTABLISHED |
| NSE retention/downstream simulation-use permission | UNRESOLVED / HARD GATE |
| Matured labels / row disposition | NOT ACCEPTED |
| Same-population metrics | NOT ACCEPTED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

## 6. Next priority
1. Preserve the 200-date calendar consistency result and avoid repeating this comparison.
2. Search only retained Library/GitHub artifacts for original payloads and original retrieval receipts for the two UNKNOWN files; do not make new NSE requests/downloads/processing under unresolved permission.
3. Resolve PIT membership and per-session ISIN continuity from dated official evidence.
4. Test-only validation and backtest remain gated by separate authorization and accepted upstream evidence.

## 7. Non-actions and invariants
Read-only audit only. Research code edits 0; test edits 0; tests executed 0; workflow dispatches 0; backtests 0; NSE requests/downloads/processing 0; external contact 0; spend ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. No synthetic rows, date relabelling, guessed mappings, forward-fill, or performance claims. UNKNOWN remains neither PASS nor FAIL.

## 8. Decision
`PART55_MANIFEST_CALENDAR_200_OF_200_MATCH__OFFICIAL_EXCEPTION_RULES_CHECKED__RAW_BYTES_198_OF_200__DOWNSTREAM_GATES_BLOCKED__READ_ONLY`
