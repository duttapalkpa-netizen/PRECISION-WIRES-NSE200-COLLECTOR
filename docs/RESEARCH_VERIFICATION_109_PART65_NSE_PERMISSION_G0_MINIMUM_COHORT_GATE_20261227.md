# Research Verification 109 — Part-65 (27-Dec-2026): NSE permission G0 and minimum-cohort release gate

## Objective
Continue the smallest evidence-backed NSE cash-market cohort without repeating PASS work. Resolve the highest-impact blocker before any raw NSE retrieval: establish whether the project has valid, documented permission for the contemplated research use, retrieval mode, storage and processing.

## Preflight / continuity
- Read the Master Continuity Ledger first at Part-64 branch HEAD `768fd477660635e07d2f34208daa3249f0d59acf`; Part-64 report, QA and ledger read-back were available.
- Reused Part-63 retained UDiFF workbook/schema PASS, four MII file byte/SHA/gzip anchors, and Part-64 bounded payload-availability/validator review. No PASS work repeated.
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; new branch: `research/part109-65-permission-g0-cohort-gate-20261227`.

## New high-impact evidence
1. Current repository permission record `config/permissions/nse_research_permission.json` explicitly says:
   - permission_record_id: `NSE-RESEARCH-PERMISSION-UNESTABLISHED`
   - decision: `BLOCKED`
   - issuer/title/reference/document SHA/provenance: null
   - authorized entity, effective/expiry dates, datasets, purposes, retrieval modes, workflow refs, storage/retention/deletion and outputs: unset
   - approval_provenance.status: `UNVERIFIED`
   - record-integrity SHA-256 recorded in config: `cae7454b476f482f601e044074fb4a600985deedecc4a8607e1dc0742d3f9807`
2. Library MII permission-gate decision (2026-12-25) independently records 145/145 expected dates as `BLOCKED_PERMISSION_NOT_ESTABLISHED`; no raw download, receipt, byte count, SHA or gzip test; it cites NSE terms and states the next gate is written NSE/NSE Data permission covering speculative research/backtesting purpose, date-wise retrieval, local retention, processing, hashing and intended sharing.
3. The same Library search surfaced the retained 30-Jun-2026 UDiFF format workbook, but no dated 2026-11-19/20 CM UDiFF Bhavcopy payload or contemporaneous receipt. The workbook's nomenclature describes BhavCopy CM compressed CSV.GZ naming; nomenclature is not proof of a particular dated file or permission to retrieve/store it.

## Smallest cohort disposition
- Candidate continuity: SHUKRAPHAR → SHUKRAMED; ISIN `INE551C01044`; series `EQ`; symbol-change effective date 2026-11-20 (prior evidence retained from Parts 63–64).
- Schema-level CM Bhavcopy ISIN field: PASS (Part-63 retained workbook).
- Actual dated Bhavcopy raw row, per-session source receipt, raw bytes and SHA-256: UNKNOWN.
- Dated MII cutoff/active-eligible semantics and PIT membership: BLOCKED/UNKNOWN.
- Accepted date-aligned PIT rows: 0. Same-session activity: UNKNOWN. Historical per-session ISIN continuity: BLOCKED. G0: BLOCKED.
- No symbol-only or legacy-file substitution; no inference from file naming convention; no backfill or synthetic row.

## Decision / safe boundary
- G0 remains BLOCKED because there is no verified permission instrument or approval provenance in the repository record. This is a release gate, not a claim that NSE data is universally unavailable or that NSE did not publish the files.
- Do not download, scrape, probe endpoints, dispatch workflows, copy/store additional NSE data, or use data for simulation/backtesting until a written permission instrument is verified against exact entity, dataset, purpose, retrieval mode, retention, processing and output/sharing scope.
- After valid permission is recorded, next bounded step is manual/authorized acquisition of only the two minimum-cohort session payloads (2026-11-19 and 2026-11-20) with contemporaneous receipt, raw byte count, SHA-256, gzip integrity, header/date fields and SHUKRAMED/INE551C01044/EQ row checks. No cohort expansion before that gate.
- Backtest: `NOT_RUN_NO_AUTHORIZATION`; no simulation.
- Spend: ₹0. No NSE/BSE download, scraping, endpoint probing, subscription, institutional contact/application, workflow dispatch, production edit, merge or spend performed in this part.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.

## Part-65 status
- NEW PASS: permission-record audit; independent Library 145-date permission-gate evidence found; bounded minimum-cohort source inventory completed.
- BLOCKED: G0 permission approval; date-aligned PIT; historical per-session ISIN continuity.
- UNKNOWN: actual dated UDiFF Bhavcopy payload/row/receipt/SHA; MII snapshot cutoff; same-session activity.
- NOT_DONE: raw data acquisition, cohort acceptance, backtest.
