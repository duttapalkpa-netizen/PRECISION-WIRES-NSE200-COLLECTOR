# GCR Continuation 494 — RBI FX Archive Access & Methodology Audit
Date: 2026-12-08 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Scope: existing event anchors only — HPCL 2026-06-11, IOC 2026-07-29, HPCL 2026-08-13. Research-only.

## Preflight and reuse
- Reopened Master Continuity Ledger through C493 and C493 report.
- Reused C485 event study, C490 H0 timestamp reconciliation, C491 confounder audit, C492 UAE workbook audit and C493 FX/TIA audit unchanged.
- No workflow dispatch, NSE raw recollection, paid source, PR merge, or production integration.

## New official source-route finding
- RBI's official Reference Rate Archive page is live and identifies a USD selection, From Date / To Date filters, and an Excel download control: https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx
- This confirms an official date-filtered retrieval route exists. The browser-accessible page exposes form controls but the Excel control resolves to an image asset in this retrieval environment; the form could not be submitted and no workbook/response bytes were retrieved. Therefore this is SOURCE_ROUTE_CONFIRMED / PAYLOAD_NOT_RETRIEVED, not daily-rate acceptance.
- Direct public retrieval of the previously identified FBIL JSON endpoint for 2026-07-29 again returned inaccessible/internal-error in this environment. No raw JSON bytes, response headers, retrieval timestamp or target-day hash were acquired.

## New official methodology evidence
- IMF SDDS metadata for India states the USD/INR Reference Rate is computed from actual spot USD/INR transactions on electronic platforms during 11:30–12:30 IST on Mumbai business days; a 15-minute random window is selected, and FBIL publishes daily rates at around 13:30 IST. It identifies CCIL and Refinitiv as normal source platforms.
- This defines the benchmark's observation window and release semantics. It is methodology evidence only; it supplies none of the three target-date observations and is not a substitute for the daily payload.
- Source: https://dsbb.imf.org/sdds/dqaf-base/country/IND/category/EXR00

## Event-date acceptance matrix
| Event | Existing accepted evidence | C494 result | Daily raw payload |
|---|---|---|---|
| HPCL 2026-06-11 | RBI Table 223 published daily observation 95.7205 INR/USD (C493) | Unchanged; published page observation only | NOT_CAPTURED |
| IOC 2026-07-29 | No accepted daily FBIL observation | RBI archive route confirmed; no value retrieved | NOT_CAPTURED |
| HPCL 2026-08-13 | No accepted daily FBIL observation | RBI archive route confirmed; no value retrieved | NOT_CAPTURED |

Do not substitute FBIL monthly averages, Mumbai Port's separate USD-rate series, mirrors, or inferred rates. No FX-adjusted return was computed. IOC event-time timezone uncertainty remains unresolved.

## TIA receipt boundary
- The C493 Library/GitHub receipt search was reviewed; no UAE-specific submitted-filter summary, CAPTCHA completion/download receipt, extraction timestamp, request payload, export manifest or original response bytes were surfaced.
- UAE workbook contents remain workbook-level evidence only. TIA receipt remains NOT_CAPTURED / NOT_ACCEPTED. No CAPTCHA bypass or protected-session automation.

## Acceptance
- RBI official Reference Rate Archive date-filter route identity: PASS (route only).
- IMF official SDDS methodology / daily publication timing: PASS (methodology only).
- Target-date daily FX values/raw payloads: NOT_CAPTURED for all three events; 11-Jun RBI page observation remains the limited C493 evidence.
- UAE-specific TIA extraction receipt: NOT_CAPTURED.
- FX-adjusted matched-control event study: NOT_TESTED.
- GCR overall: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## Next action
Use the RBI archive's normal date-filter and Excel download in a permitted interactive session, then preserve the original workbook bytes, exact selected currency/date range, retrieval timestamp, response metadata and SHA-256. If the archive download cannot be completed, leave all missing daily values UNKNOWN. For TIA, use only a user-provided normal-session receipt/original export and manifest.

₹0; official/free sources only; no fabricated rows/timestamps, proxy substitution, source promotion or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN neither PASS nor FAIL.
