# PRECISION-WIRES V11.3 — Research Verification 109, Part-3
Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Explicit exchange-session spine correction

Decision: PART109_3_EXPLICIT_SESSION_SPINE_IMPLEMENTED__TARGETED_REGRESSION_PASS__REAL_MARKET_CALENDAR_NOT_YET_BOUND

## 1. Continuity preflight
- Read the Part-109/2 report, QA and latest branch ledger. Reused the exact defect findings; no repeated MII receipt audit, source acquisition or old metric calculation.
- Created isolated branch `research/part109-3-explicit-session-spine-fix-20261226` from Part-109/2.
- Scope is research-only label logic. No production selector, ranking, Engine, CORE-672 or data-collection code was changed.

## 2. Correction implemented
New builder: `research/part109_3_exact_session_forward_labels.py`.
- Requires an explicit, independently supplied, ordered exchange-session list; it never derives the calendar from panel dates.
- Rejects an empty, duplicate, unsorted or malformed session spine.
- Rejects panel dates outside the supplied spine.
- Keeps a whole-date omission in the expected session sequence; if the security row is absent for any required date, the horizon is censored instead of compressing later dates.
- Preserves Decimal arithmetic, cutoff-day exclusion, future-only maximum, duplicate-key guards and SERIES isolation.
- Renames/splits the count fields into EXPECTED_FUTURE_SESSIONS, OBSERVED_SECURITY_ROWS and NON_NULL_FUTURE_HIGH_COUNT.
- Rejects non-finite and non-positive HIGH_PRICE and CLOSE_PRICE values.

## 3. Regression suite added
New tests: `qa/test_part109_3_exact_session_forward_labels.py`.
Thirteen cases cover exact forward maxima, whole-date omission across every symbol, single-security missing date, no-lookahead, insufficient tail, duplicate keys, SERIES isolation, explicit SERIES requirement, missing cutoff, panel date outside calendar, calendar ordering/uniqueness, non-positive future high and non-positive cutoff close.

## 4. Executed verification
A local targeted Python harness executed the critical forward-only, whole-date omission, single-security omission and non-positive price paths. All targeted assertions passed. The repository's full 13-case unittest file was added and read-back verification is pending; therefore this report does not claim a full-suite run or GitHub Actions CI PASS.

## 5. Acceptance boundary
- Corrected research-only builder and regression suite: IMPLEMENTED.
- Targeted critical behaviour checks: PASS.
- Full repository unittest suite / CI: NOT_YET_RUN.
- Real official exchange-calendar artifact bound to the builder: NOT_YET_ESTABLISHED. A fixture calendar tests code behaviour only; it does not certify real-market sessions.
- Official NSE raw MII population binding, PIT accepted rows, historical session-wise ISIN: remain under prior evidence states; no new PASS.
- Fixed Rolling Backtest, matured H+1/H+3/H+5, 2%-20% capture and Final Acceptance: not promoted by this code-only correction.

## 6. Artifacts
- Builder commit: `8fa7e21fd8c8dbb26a17e70fcaa0ee3632a27f2a`.
- Regression test commit: `61b6528473108773cff0778e43d63b74c76c3cd2`.
- This report and QA are separately committed below; final ledger read-back follows.

## 7. Controls
₹0. No NSE access/download, institutional application, external contact, raw MII reprocessing, PIT join, rolling backtest, workflow dispatch, merge or production change. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 × 12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.
