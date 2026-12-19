# PRECISION-WIRES V11.3 — Research Verification 106, Part-97
**Date:** 19-Dec-2026  
**Priority:** 95/100 — recover official 18-Dec-2026 CM identity and delivery source route  
**Decision:** `PART97_OFFICIAL_CATALOGUE_ROUTE_CONFIRMED__RAW_PAYLOADS_NOT_ACQUIRED__365_EQ_ISIN_GAPS_REMAIN_UNKNOWN`

## 1. Continuity preflight and reuse
- Re-read current audit-branch Master Continuity Ledger through Part-96 and the Part-95 raw-session report/QA.
- Reused Part-74 source manifest, Part-75 parity QA, Part-79 source-triage QA, Part-80 PIT readiness manifest, and the existing 18-Dec Full Bhavcopy Library file.
- No repeat of 2,803-row parity calculation, no 200-session rebuild, no Engine A–E / CORE-672 rebuild, no workflow dispatch.

## 2. Existing 18-Dec file — preserved status
- Library file: `2026-12-18_Full_Bhavcopy.csv`; 405,026 bytes; SHA-256 `f483a67f0bff49c691be457e2910642993dd1d942a0584563191ac7b1f146ed2`.
- Structural QA: 3,582 rows, 15 columns; 2,803 EQ rows.
- Part-75 exact internal panel parity: 2,803/2,803 matched; zero library-only, panel-only, duplicate keys, or numeric field mismatches — PASS for internal parity only.
- Identity coverage: 2,438/2,803 EQ rows have ISIN (86.9782%); 365/2,803 have missing ISIN. These 365 remain UNKNOWN; do not infer they are all operating-company equities or invent an ISIN crosswalk.
- Original NSE raw-byte identity / original retrieval receipt remains UNKNOWN.

## 3. New official NSE catalogue discovery
Official NSE All Reports catalogue now exposes the 18-Dec-2026 report cards:
- Full Bhavcopy and Security Deliverable data: `sec_bhavdata_full_18122026.csv` (395.53 KB).
- CM-UDiFF Common Bhavcopy Final: `BhavCopy_NSE_CM_0_0_0_20261218_F_0000.csv.zip` (204.86 KB).
- CM-MII Security File, NSE Listed securities: `NSE_CM_security_18122026.csv.gz` (1.24 MB).
- CM-MII Security File, NSE Listed and BSE Exclusive securities: same displayed filename, 1.51 MB. These are two distinct report scopes; preserve them separately. For NSE-listed PIT identity resolution, use the report card explicitly labelled “NSE Listed securities”, not the expanded BSE-exclusive version.
Official source: https://www.nseindia.in/all-reports

Official NSE circular NSE/MSD/60315 states the daily CM MII filename nomenclature `NSE_CM_security_ddmmyyyy.csv.gz`, portal path https://www.nseindia.com/all-reports, effective 05-Feb-2024.
Official source: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf

Official NSE derivatives report catalogue separately lists `MTO_18122026.DAT` (129.21 KB) as “Security-wise Delivery Positions (DAT)”.
Official source: https://www.nseindia.in/all-reports-derivatives

## 4. Retrieval and acceptance boundary
- Direct web-reader open attempts for the three archive candidates (CM MII, MTO, CM-UDiFF) returned inaccessible/internal errors.
- No raw bytes were received by the available downloader in this task; no SHA-256, byte count, schema, DATE1, or archive-member claim is made for those files.
- The official catalogue listing is a source-route discovery PASS, not raw acquisition PASS.
- Part-74's earlier “MTO not found” result is superseded only as a catalogue-discovery status: the official derivatives catalogue confirms the report card exists. MTO raw bytes and reconciliation remain NOT ACQUIRED / NOT RUN.
- No attempt was made to substitute the 1.51 MB expanded MII file for the 1.24 MB NSE-listed file, or to treat a filename-only match as byte identity.

## 5. High-impact next joins and blockers
1. Acquire the exact 18-Dec NSE-listed MII report-card payload and independently record original bytes, SHA-256, decompressed CSV schema, row count, instrument/security IDs, symbol, series, ISIN, status and listing/eligibility flags.
2. Acquire the exact 18-Dec MTO report-card payload and independently record bytes/hash/schema; reconcile delivery values only after exact symbol/series/date keys are proven.
3. Acquire the 18-Dec UDiFF final ZIP and verify archive integrity/member hash/schema/date; compare its ISIN and instrument IDs to the Full Bhavcopy and NSE-listed MII snapshot.
4. Classify the 365 missing-ISIN EQ rows using official MII/UDiFF fields. Until then, PIT active/eligible population and same-universe missed-winner audit remain BLOCKED.
5. Do not infer that all 2,803 EQ series rows are ordinary shares: NSE's catalogue defines Equity instruments to include fully paid equity shares/ETFs, REIT/INVIT units and partly paid equity shares.

## 6. Acceptance
| Gate | Result |
|---|---|
| Official 18-Dec report-card existence | PASS |
| Official MII naming/portal route | PASS |
| Correct MII scope distinction | PASS |
| Raw MII payload acquired and hashed | NOT ACQUIRED |
| Raw MTO payload acquired and hashed | NOT ACQUIRED |
| Raw UDiFF payload acquired and hashed | NOT ACQUIRED |
| 2,803-row internal parity | PASS (reused Part-75) |
| 365 missing-ISIN resolution | UNKNOWN / BLOCKED |
| PIT eligible-universe acceptance | NOT PASS |
| Fixed rolling backtest | NOT READY |

## 7. Invariants
₹0; free official sources only. No paid APIs, external contact, synthetic rows, guessed mappings, fabricated timestamps, forward-fill, date relabelling, workflow dispatch, merge or production integration. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
