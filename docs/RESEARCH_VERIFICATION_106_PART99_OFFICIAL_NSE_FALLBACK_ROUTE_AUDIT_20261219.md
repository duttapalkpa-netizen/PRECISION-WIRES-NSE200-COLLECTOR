# PRECISION-WIRES V11.3 — Research Verification 106, Part-99
**Date:** 19-Dec-2026 | **Priority:** 100/100  
**Decision:** `PART99_OFFICIAL_NSE_ROUTE_CATALOGUE_CONFIRMED__ALTERNATE_RAW_PORTAL_IDENTIFIED__18DEC_MII_UDIFF_BYTES_NOT_ACQUIRED__IDENTITY_GATE_BLOCKED`

## 1. Mandatory continuity preflight
- Re-read branch Master Continuity Ledger through Part-98 and Part-98 report/QA.
- Reused Part-98 exact 18-Dec EQ-to-Part-34 join and existing 18-Dec Full Bhavcopy; no duplicate join, archive rebuild, 200-session rebuild, Engine A–E/CORE-672 rebuild or workflow dispatch.
- Library search for exact 18-Dec CM-MII and UDiFF filenames / date-aligned identity artifacts returned no corresponding raw payload. The existing Full Bhavcopy was found, not treated as MII/UDiFF substitute.

## 2. Official NSE route audit (web catalogue evidence)
- NSE All Reports catalogue explicitly lists the 18-Dec-2026 report cards:
  - Full Bhavcopy and Security Deliverable: `sec_bhavdata_full_18122026.csv` (395.53 KB).
  - CM-UDiFF Common Bhavcopy Final: `BhavCopy_NSE_CM_0_0_0_20261218_F_0000.csv.zip` (204.86 KB).
  - CM-MII Security File — **NSE Listed securities** (1.24 MB).
  - CM-MII Security File — **NSE Listed and BSE Exclusive securities** (1.51 MB).
- For NSE-only PIT membership, the 1.24 MB “NSE Listed securities” card is the correct target. The expanded NSE+BSE-exclusive variant must not be silently substituted, despite the same filename pattern.
- Official NSE circular NSE/MSD/60315 confirms daily website dissemination of `NSE_CM_security_ddmmyyyy.csv.gz` through All Reports.
- New fallback route identified: NSE’s official “Raw Data For Research” portal describes end-of-day raw datasets, selectable by dataset and year, prepared as CSV downloads. The indexed page does not expose the specific dataset menu/download API or prove that the requested 18-Dec CM-MII payload is available there.
- NSE’s official “Securities Available for Trading” page lists current equity/ETF/security files and a “Changes in Symbols” file, but the indexed page reports last update 08-Dec-2026. It is not date-aligned evidence for 18-Dec membership and cannot close the PIT gate.

## 3. Retrieval attempts and boundary
- Direct retrieval of the official NSE All Reports page and raw-data portal from the current container failed at DNS resolution (`NameResolutionError`; zero response bytes). This is an environment/network failure, not evidence of HTTP 404 or source non-existence.
- Web catalogue/index confirms the cards and filenames, but does not return the downloadable payload bytes.
- No MII, UDiFF or MTO raw bytes were acquired in Part-99; no payload SHA-256, schema, row count, embedded trade date or identity-field result is claimed.
- No additional repeated archive URL guesses were made. The next acquisition attempt should use an NSE-hosted downloadable file route that returns the exact report payload or a working official portal export; only then hash and parse it.

## 4. Identity and backtest status carried forward
- Part-98 exact `SYMBOL+SERIES` join remains 2,767/2,803 matched; 36 unmatched.
- Three ISIN conflicts (INTERARCH, SPAL, VGL), ten neither-source rows, and 26 Run-614-only symbols remain unresolved pending date-aligned official source bytes.
- PIT active/eligible membership and historical ISIN continuity remain NOT ACCEPTED / NOT ESTABLISHED.
- Fixed Rolling Backtest remains NOT_READY; same-universe missed-winner audit remains BLOCKED. No strategy performance percentage is newly validated.

## 5. Acceptance
| Gate | Result |
|---|---|
| Continuity preflight / prior PASS reuse | PASS |
| Official 18-Dec NSE report-card existence and file identity | PASS |
| NSE-listed vs NSE+BSE-exclusive MII scope separation | PASS |
| Official raw-data portal alternative identified | PASS (route existence only) |
| Exact 18-Dec MII/UDiFF/MTO payload bytes acquired | NOT_ACQUIRED |
| Payload hash/schema/date/row-level QA | NOT_RUN |
| PIT ISIN conflicts / 36 unmatched / eligibility | UNKNOWN / BLOCKED |
| Fixed Rolling Backtest | NOT_READY |

## 6. Invariants
₹0; official/free sources only. No paid API, external contact, synthetic row, guessed mapping, fabricated timestamp, forward-fill, date relabelling, workflow dispatch, merge or production integration. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
