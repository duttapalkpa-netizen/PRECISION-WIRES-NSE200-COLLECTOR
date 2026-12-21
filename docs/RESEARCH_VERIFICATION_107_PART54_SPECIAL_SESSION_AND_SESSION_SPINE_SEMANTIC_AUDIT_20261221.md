# Research Verification 107 — Part-54 Special-session and session-spine semantic audit
Date: 2026-12-21 (Asia/Kolkata)
Priority: 100/100
Scope: read-only evidence reconciliation; no raw acquisition, code/test changes, workflows, backtests, production changes, or external contact.

## 1. Mandatory continuity preflight
- Re-read Part-53 ledger/report/QA on branch `research-only/part53-hard-gate-evidence-register`; Part-53 final commit: `f612b5b0bb5f0cf6fdb7af3c6d72130eafdc3982`.
- Reused Library Part-93 raw-byte/DATE1 reconciliation, Part-94 raw-session recovery report/QA/manifest, and the canonical 200-session manifest. No raw archive work or accepted PASS was rebuilt.
- Part-94 is the latest consolidated raw evidence: 198/200 verified, not 188/200. The earlier Part-93 archive-only count (188) is superseded by Part-94's cross-archive union; the two remaining UNKNOWN files are unchanged.

## 2. Special-session verification (official exchange evidence)
| Date | Calendar day | Exchange evidence | Session classification |
|---|---|---|---|
| 2026-02-01 | Sunday | NSE Capital Market Circular NSE/CMTR/72349 dated 16-Jan-2026, Circular 11/2026, says live trading session for Union Budget; normal market 09:15–15:30. NSE Clearing circular NCL/CMPT/72389 dated 19-Jan-2026 independently refers to the NSE live trading session on that date. | Valid special live equity trading session; include in an exchange-session spine if the dataset covers this segment. T0 settlement was not scheduled; this does not cancel the live session. |
| 2026-11-08 | Sunday | NSE Capital Market Circular NSE/CMTR/76941 dated 19-Oct-2026, Circular 149/2026, specifies Diwali Muhurat live session; normal market CTS 14:20–15:40. NSE official holiday page separately notes Muhurat Trading on this Sunday. | Valid special live equity trading session; include in an exchange-session spine if the dataset covers this segment. |

Sources:
- NSE Budget-session circular text and schedule: https://www.steelcitynettrade.com/Circulars/Live%20Trading%20Session%20on%20February%2001%2C%202026%20%E2%80%93%20Presentation%20of%20Union%20Budget.pdf
- NSE Clearing corroboration of 01-Feb live trading: https://www.archive.nseclearing.in/content/circulars/CMPT72389.pdf
- NSE Capital Market Muhurat circular: https://archives.nseindia.com/content/circulars/CMTR76941.pdf
- NSE 2026 Equity holidays / Muhurat note: https://www.nseindia.in/resources/exchange-communication-holidays

## 3. Correction to prior interpretation
- The two missing raw filenames are dated on Sundays, but neither date can be rejected as a non-session: both had officially announced live equity trading sessions.
- Therefore, the canonical manifest's inclusion of 01-Feb and 08-Nov is semantically plausible and supported by official session notices. This is not evidence that the missing raw CSV payloads exist or that their expected hashes are correct.
- Part-94's 198/200 exact raw-byte, SHA-256 and embedded DATE1 checks remain the current evidence boundary. The two files remain UNKNOWN_RAW_BYTES_NOT_RETRIEVED:
  - `sec_bhavdata_full_01022026.csv` — expected 349,303 bytes; expected hash is reference-only.
  - `sec_bhavdata_full_08112026.csv` — expected 387,893 bytes; expected hash is reference-only.
- Part-53's “188 unique observed DATE1” note is stale in light of Part-94's verified union of 198 exact files. Corrected state: 198/200 verified; 2/200 missing. Full 200-session raw spine remains NOT ACCEPTED until original raw bytes and exact DATE1 are independently verified.
- This audit does not establish that the other 198 dates are a complete consecutive official session spine; it only reuses Part-94's verified raw-file results and confirms the special-session classification for the two Sunday dates.

## 4. Gate status after Part-54
| Gate | Part-54 result |
|---|---|
| 01-Feb-2026 official session classification | PASS — special live equity session confirmed |
| 08-Nov-2026 official session classification | PASS — Muhurat live equity session confirmed |
| Raw bytes for those two dates | UNKNOWN / NOT RETRIEVED |
| Canonical raw archive | 198/200 verified; 2 UNKNOWN |
| Full 200-session raw spine acceptance | BLOCKED |
| PIT active/eligible membership | 0 accepted / BLOCKED |
| Historical session-level ISIN continuity | NOT ESTABLISHED |
| NSE retention/downstream simulation-use permission | UNRESOLVED / HARD GATE |
| Matured labels / row disposition | NOT ACCEPTED |
| Same-population metrics | NOT ACCEPTED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

## 5. Next dependency-ordered work
1. Reconcile all 200 manifest dates against the NSE capital-market live-session calendar, including ordinary sessions, special live sessions, exchange holidays, and mock/contingency drills; do not infer session status from weekday alone.
2. Recover only the two original raw payloads through an already permitted, provenance-preserving route; no new NSE request/download/processing while use permission remains unresolved.
3. Reconcile dated PIT active/eligible membership and per-session ISIN continuity from official sources; retain unmatched/unknown rows.
4. Only after separate Part-14/26 test-only authorization, validate matured-label disposition and same-population metrics in isolated research scope.
5. Fixed Rolling Backtest remains last and requires every upstream acceptance gate plus separate explicit backtest authorization.

## 6. Non-actions and invariants
Read-only audit only. Research code edits 0; test edits 0; tests executed 0; workflow dispatches 0; backtests 0; NSE requests/downloads/processing 0; external contact 0; spend ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. No synthetic rows, date relabelling, guessed mappings, forward-fill, or performance claims. UNKNOWN remains neither PASS nor FAIL.

## 7. Decision
`PART54_SPECIAL_SESSION_DATES_CONFIRMED__RAW_ARCHIVE_198_OF_200__FULL_SESSION_SPINE_AND_DOWNSTREAM_GATES_BLOCKED__READ_ONLY`

Documentation closeout by 31-Dec remains feasible; full research acceptance/backtest is not guaranteed unless all external evidence and permission gates close in time.
