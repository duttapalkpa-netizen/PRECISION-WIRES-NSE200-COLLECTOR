# PRECISION-WIRES Research Verification 106 — Part-35
Date: 17-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight / PASS reuse
- Read the GitHub Master Continuity Ledger (current file states last reconciled 05-Dec-2026), Part-34 GitHub report/QA/manifest, and Part-34 Library report, crosswalk and 43-row gap file.
- Reused Part-34's accepted 20-Nov-2026 PIT master QA (48,153×120; corrected decompressed CSV SHA-256 `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`) and Part-33 canonical EQ panel (502,866 rows / 200 distinct DATE1 dates, SHA-256 `3346bda8a9cd8c937a6ebc94c16419a018fa4615fc1dfdbde411c0d04bfa641d`). No duplicate archive replay or panel rebuild.
- Reused the Library's 05-Nov `nse_identity_reconciliation.csv` (SHA-256 `77942f3d80428a9b0f19bb3603e6dee1c3dfbe34bb295058d418316aff00ff8a`), not a fresh rename search.
- Reused the 22-Nov official NSE legacy EQUITY_L source receipt from the accepted raw archive: URL `https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv`, retrieved `2026-11-22T14:03:04.487072+00:00`, source SHA-256 `9a583c3c9e5be66d21a29af998714504d9b684a5a64b6da63daded5372a13016`, normalized SHA-256 `1236532d492820667ca7bee89b8d76008b98c9c6909d5899aabd1e2a948fb25e`.
- No workflow dispatch, NSE acquisition, production code, selector, ranking, CORE-672 or engine change.

## 2. Bounded 43-symbol recovery
- Prior 05-Nov reconciliation contains 37 rows marked `MATCHED_RENAMED_SYMBOL`; every one records `SYMBOL_MATCH_ISIN_UNAVAILABLE`. Its source receipt/methodology/official symbol-change circular was not recovered in this search.
- All 37 proposed new/current symbols are present as EQ in the accepted 20-Nov PIT MII master.
- Of those, 20 current symbols have the same ISIN in both the 20-Nov MII EQ master and 22-Nov official legacy EQUITY_L snapshot.
- A further 17 are present in 20-Nov MII EQ but absent from the 22-Nov legacy EQUITY_L snapshot. These are not called mismatches or delistings; most are ETF candidates outside the equity-list source scope.
- Four prior rows remain `UNKNOWN_NOT_IN_PROVIDED_SNAPSHOTS`: SETFGOLD, SETFNIF50, SETFNIFBK, SETFNN50.
- Two Part-34 unmatched symbols have no row in the prior reconciliation: SHUKRAPHAR and VIRAT.
- Historical old-symbol-to-new-symbol continuity accepted: **0/43**. Candidate mappings are retained as candidates only; no ISIN is copied onto old-symbol historical rows.

## 3. Part-34 date-span defect found and corrected
- Part-34 gap CSV's `first_seen_DATE1` / `last_seen_DATE1` were computed using lexical min/max on `DD-Mon-YYYY` strings. This created impossible spans such as first seen 01-Apr-2026 and last seen 30-Mar-2026.
- Part-35 recomputed each symbol-series first/last observation from the actual Part-33 canonical EQ panel using parsed dates.
- All 43 corrected spans now satisfy first_seen <= last_seen; zero chronology violations. This is a correction to the Part-34 diagnostic date fields only; the panel itself is unchanged.

## 4. Decision / QA
- Prior rename candidates: 37; same-ISIN current-symbol anchor cross-check: 20; MII-only/not in legacy Equity_L: 17.
- Prior unknowns: 4; no prior reconciliation row: 2.
- Historical rename mapping acceptance: UNKNOWN / NOT ACCEPTED.
- 20-Nov active/eligible membership gate: UNKNOWN / BLOCKED.
- Full-universe PIT decision ledger: NOT BUILT / BLOCKED.
- Part-33 200 distinct DATE1 panel evidence reused; no new session acceptance claim or retest.

## 5. Output hashes
- Candidate audit CSV SHA-256: `1c2eedf00397b24d8ed7700b9df63ad6546910ea326bb58df436b4dbb843434a`
- QA JSON SHA-256: `53e8e42c02db83ef2224b0549bda2721a32425d2f4d29d2b26f6ffd067288e84`

## Decision
`PART35_CANDIDATE_RENAME_MAPPINGS_ONLY__0_HISTORICAL_RENAMES_ACCEPTED__6_UNRESOLVED__DATE_SPANS_CORRECTED__ACTIVE_MEMBERSHIP_BLOCKED`

₹0 spend. Free official sources only. No synthetic rows, fabricated timestamps, guessed mapping or unsupported promotion. Prior PASS artifacts preserved. Production invariants unchanged.