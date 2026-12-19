# PRECISION-WIRES V11.3 — Research Verification 106, Part-100
**Date:** 19-Dec-2026 | **Priority:** 100/100
**Decision:** `PART100_OFFICIAL_RAW_PORTAL_RECONFIRMED__DATASET_SPECIFIC_EXPORT_UNVERIFIED__18DEC_IDENTITY_GATE_BLOCKED`

## 1. Continuity preflight
- Re-read Part-99 report and QA and the Master Continuity Acceptance Ledger.
- Reused Part-98 exact 18-Dec EQ identity reconciliation and Part-99 official NSE route audit. No duplicate identity join, no archive rebuild, no 200-session rebuild, no Engine A–E/CORE-672 rebuild.
- Library search returned no 18-Dec CM-MII or UDiFF raw payload; older MII files and schema evidence are not date-aligned substitutes.

## 2. Official route verification
- NSE Raw Data For Research portal: https://data.nseindia.com/raw-data. Official indexed page says users can select a dataset and year (2026) and prepare end-of-day raw datasets as CSV downloads. This confirms portal and stated function only; the page result does not expose a dataset-specific export endpoint, list the selected datasets, or prove that 18-Dec-2026 NSE-listed CM-MII / UDiFF payloads are available there.
- NSE All Reports catalogue: https://www.nseindia.in/all-reports. 18-Dec-2026 report cards continue to identify the exact CM-MII NSE Listed securities variant (1.24 MB), distinct NSE+BSE-exclusive variant (1.51 MB), and UDiFF final Bhavcopy (204.86 KB). For NSE-only PIT membership, only the 1.24 MB NSE Listed securities variant is acceptable.
- NSE Data for Research programme is a separate route describing access for approved academic/non-commercial research and an application form. It is not treated as a free instant download substitute or used to contact NSE; external contact remains prohibited without user approval.
- NSE Securities Available for Trading page last indexed update 08-Dec-2026; it is not date-aligned evidence for 18-Dec.

## 3. Payload acquisition result
- No exact 18-Dec CM-MII or UDiFF bytes were acquired in this bounded Part-100 check. No new SHA-256, compressed/uncompressed byte count, schema, row count, embedded date, or ISIN reconciliation is claimed.
- The portal catalogue's “download now” description is not equivalent to verified payload acquisition. Dataset-specific export route remains UNKNOWN.
- No guessed URL/API, third-party mirror, paid endpoint, or stale snapshot was promoted to accepted evidence.

## 4. Identity / backtest gate carried forward
- Part-98 exact SYMBOL+SERIES join: 2,767/2,803 matched; 36 unmatched.
- 3 ISIN conflicts (INTERARCH, SPAL, VGL), 10 neither-source rows, and 26 Run-614-only symbols remain unresolved.
- PIT active/eligible membership NOT_ACCEPTED; historical ISIN continuity NOT_ESTABLISHED; fixed rolling backtest NOT_READY; same-universe missed-winner audit BLOCKED.
- Canonical 200-session raw integrity remains 198/200; two files UNKNOWN. No backtest performance percentage is validated by Part-100.

## 5. Acceptance
| Gate | Result |
|---|---|
| Continuity preflight / PASS reuse | PASS |
| Official Raw Data For Research portal existence and stated CSV function | PASS (route only) |
| Exact 18-Dec dataset-specific MII/UDiFF export identified | UNKNOWN |
| Exact raw payload bytes acquired and hashed | NOT_ACQUIRED |
| Payload schema/date/row QA | NOT_RUN |
| PIT identity / eligibility | UNKNOWN / BLOCKED |
| Fixed Rolling Backtest | NOT_READY |

## 6. Invariants
₹0; official sources only. No paid APIs, external contact, synthetic rows, guessed mappings, fabricated timestamps, forward-fill, date relabelling, workflow dispatch, merge, or production integration. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
