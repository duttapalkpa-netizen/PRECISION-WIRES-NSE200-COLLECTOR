# Research Verification 116 — NSE Holiday Calendar / Missing Session Reconciliation (10-Dec-2026)

## Scope
Offline reconciliation only. Reused RV115's retained Run #398 raw-file DATE1 audit and official NSE Capital Market holiday circulars. No NSE download, endpoint probing, workflow dispatch, production change, or repeat of prior accepted tests.

## Official calendar evidence
- NSE Capital Market annual holiday circular NSE/CMTR/71775 (12-Dec-2025): https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf
- NSE Capital Market addendum NSE/CMTR/72260 (12-Jan-2026), adding 15-Jan-2026 Municipal Corporation Election as a trading holiday: https://nsearchives.nseindia.com/content/circulars/CMTR72260.pdf
- NSE official live holiday page: https://www.nseindia.in/resources/exchange-communication-holidays/
- The official calendar confirms all 12 RV115 mismatched requested dates as Capital Market trading holidays.

## Twelve stale/holiday-labelled raw files confirmed
| Requested/filename date | Embedded DATE1 | Official holiday |
|---|---|---|
| 2026-03-03 | 2026-03-02 | Holi |
| 2026-03-26 | 2026-03-25 | Shri Ram Navami |
| 2026-03-31 | 2026-03-30 | Shri Mahavir Jayanti |
| 2026-04-03 | 2026-04-02 | Good Friday |
| 2026-04-14 | 2026-04-13 | Dr. B. R. Ambedkar Jayanti |
| 2026-05-01 | 2026-04-30 | Maharashtra Day |
| 2026-05-28 | 2026-05-27 | Bakri Id |
| 2026-06-26 | 2026-06-25 | Muharram |
| 2026-09-14 | 2026-09-11 | Ganesh Chaturthi |
| 2026-10-02 | 2026-10-01 | Mahatma Gandhi Jayanti |
| 2026-10-20 | 2026-10-19 | Dussehra |
| 2026-11-10 | 2026-11-09 | Diwali-Balipratipada |

Result: 12/12 date mismatches are explained by official CM trading holidays; these files do not add distinct trading sessions. This supports the 188 distinct embedded DATE1 finding, not 200 sessions.

## Twelve earlier calendar-eligible dates to complete a 200-session window
The latest verified embedded session is 2026-11-20 and the corrected retained panel starts 2026-02-16 with 188 distinct sessions. The 12 immediately preceding weekday dates, excluding weekends and the official 2026 CM holidays, are:
1. 2026-01-29
2. 2026-01-30
3. 2026-02-02
4. 2026-02-03
5. 2026-02-04
6. 2026-02-05
7. 2026-02-06
8. 2026-02-09
9. 2026-02-10
10. 2026-02-11
11. 2026-02-12
12. 2026-02-13

The NSE 2026 CM calendar identifies 15-Jan (addendum NSE/CMTR/72260) and 26-Jan (NSE/CMTR/71775) as holidays; it lists no CM holiday in the 29-Jan–13-Feb candidate interval. These 12 dates are therefore calendar-eligible candidates only. They are NOT raw-captured, DATE1-verified or accepted trading sessions yet. The count of 12 is the exact calendar gap needed to extend the 188-session retained panel to 200, provided each date's original official raw file is obtained and its embedded DATE1 and schema are validated.

## Decision
- Holiday explanation for all 12 duplicate labels: PASS (official NSE circular evidence).
- Corrected retained panel: remains 188 embedded sessions; strict 200-session QA remains FAIL.
- Earlier 12 candidate dates: identified; raw evidence NOT CAPTURED / NOT VERIFIED.
- NSE source-use permission: no project-specific written permission is recorded in the continuity evidence. Therefore no automated NSE acquisition or endpoint probing was attempted.
- Point-in-time security master / daily MII equivalence: remains BLOCKED per RV115.
- Full-universe extraction and selection metrics: NOT RUN / UNKNOWN. No stock-ranking, recall, missed-winner or performance claim is accepted.

## Next bounded action
Resolve an approved, free, official and auditable route for obtaining the 12 exact historical raw session files (or have the user provide those exact source files if that is the permitted route), then validate each embedded DATE1 and hash. In parallel, source a cutoff-valid point-in-time/daily MII-equivalent security master. Do not recollect the existing 188 sessions, do not rebuild the full archive, and do not run the full-universe extractor until both data gates pass.

## Invariants
Research branch only. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. GCR remains PAUSED. ₹0; no paid APIs, synthetic market rows, forward-fill, guessed timestamps, workflow dispatch or production integration.
