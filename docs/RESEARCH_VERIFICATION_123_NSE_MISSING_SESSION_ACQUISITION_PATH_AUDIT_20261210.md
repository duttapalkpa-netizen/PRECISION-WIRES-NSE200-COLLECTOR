# Research Verification 123 — NSE Missing-Session Acquisition Path Audit

Date: 10-Dec-2026
Mode: observation-only; ₹0; no production or workflow changes.
Scope: inspect the current NSE collector implementation and existing official free-source route before attempting the 12 missing session files identified by RV122.

## 1. Continuity and accepted evidence reused
- Re-read `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md` (pre-task blob SHA-1 `741160f1f51d4bcd67ba548a9d0c6b38cd5eff31`) and RV122.
- Reused RV122 archive evidence without replay: Run `45027842316`, artifact `14757294944`, ZIP SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`; 188 distinct DATE1 sessions; 12 holiday duplicates.
- Exact 12 expected missing session dates remain: 2026-11-08, 2026-02-01, 2026-02-02, 2026-02-03, 2026-02-04, 2026-02-05, 2026-02-06, 2026-02-09, 2026-02-10, 2026-02-11, 2026-02-12, 2026-02-13.

## 2. Current collector code inspection
- File: `collector/nse_download.py`; current blob SHA-1 `1450b0ad5f577187c426f4be42cf9e65fce1d816`.
- Existing route order: Full Bhavcopy + Security Deliverable CSV; CM-UDiFF ZIP; legacy CSV.
- Confirmed fail-open defects:
  1. UDiFF schema guard uses `any(required_group intersects headers)`, so a single matching header group can pass the guard; all required groups are not required.
  2. UDiFF date check rejects a mismatch only when at least one source date parsed. An empty/unparseable date set does not fail closed.
  3. Full-delivery validator accepts `expected_stamp` but does not compare source DATE1/TradDt to that requested date.
  4. Cached-file path calls `validate_legacy`, which checks basic shape/series/positive close but does not validate internal DATE1 against the filename/requested session.
  5. UDiFF ZIP bytes are read in memory and normalized CSV is written; original ZIP payload is not retained.
- These defects can allow wrong-date or weak-schema files to enter the raw session list and can undermine exact session identity. This is a code inspection finding, not proof that any particular retained file is corrupt.

## 3. Official-source route and workflow boundary
- NSE official All Reports page lists “Full Bhavcopy and Security Deliverable data” and current CM-UDiFF Common Bhavcopy Final ZIP; it states the old CM Bhavcopy/common-bhavcopy CSV formats were discontinued from 08-Jul-2024 (NSE Circular 62424). Official page: https://www.nseindia.in/all-reports/
- NSE historical reports archive landing page: https://www.nseindia.in/static/resources/historical-reports-capital-market-daily-monthly-archives
- Current collector workflow `.github/workflows/nse_collector.yml` has `timeout-minutes: 60`, collects 200 sessions, then builds dataset, runs QA, backtest, engines and selection. It is not a bounded 12-file recovery job and violates the user's ≤10-minute execution limit. It was not dispatched.
- Direct dated CSV URL attempts through the available web retrieval surface were inaccessible; this does not establish that NSE itself is down. No raw file was downloaded or hashed in this audit.
- No exact NSE report-selector request contract or permitted automated archive-export route was verified for the 12 historic dates. Therefore do not silently substitute undocumented endpoints or third-party mirrors.

## 4. Decision
| Gate | Result |
|---|---|
| RV122 archive byte/hash and duplicate adjudication | PASS — reused |
| Existing collector code path inspected | PASS |
| Collector exact-date/schema fail-closed safety | FAIL — defects identified |
| Official All Reports page existence of full bhavcopy reports | PASS |
| 12 dated missing files acquired | NOT_DONE |
| 12 files' DATE1/schema/bytes/SHA-256 verified | NOT_DONE |
| Canonical 200-distinct-session panel | BLOCKED |

## 5. Next bounded action
Create a separate research-only 12-date acquisition helper and fixture-based regression tests, with strict all-required-header validation, mandatory parsed source date equal to requested date, raw-payload byte/hash manifest, and no cached-file acceptance without date identity. Keep it isolated from production. Execute only through a dedicated ≤10-minute job after the exact official NSE download request contract and applicable use/retention permission are verified. Then acquire the 12 files and independently verify each one. Until then, missing dates remain UNKNOWN and the 200-session panel remains BLOCKED.

## 6. Protected invariants
No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX, or GCR state changed. No workflow dispatch, no synthetic data, no forward-fill, no guessed mapping, no fabricated timestamps, no look-ahead, and no paid source used.
