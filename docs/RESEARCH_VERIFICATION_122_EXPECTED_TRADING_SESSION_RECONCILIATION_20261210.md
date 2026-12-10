# Research Verification 122 — Expected NSE Trading Session Reconciliation

Date: 10-Dec-2026
Scope: Reconcile the retained 200-file NSE Full Bhavcopy archive against internal DATE1 values, acquisition manifest hashes, official NSE CM holiday/special-session notices, and the existing NIFTY50 calendar-observation reconciliation. No production logic was changed.

## Controlling raw artifact
- GitHub Actions run ID: `45027842316` (Run #398).
- Artifact ID: `14757294944`; artifact name in prior recovery receipt: `prospective-watchlist-audit`.
- Downloaded ZIP size: 31,126,264 bytes.
- ZIP SHA-256 independently recomputed: `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`.
- Contains 200 `data/raw/sec_bhavdata_full_DDMMYYYY.csv` files and `data/raw/acquisition_manifest.json`.
- Manifest entries: 200; requested date range: 2026-02-16 through 2026-11-20.
- Manifest SHA-256: `0c501b483c9bcb7de0e079bf15171bb59ad91edee966d036475423c8c9a4d5be`.
- Independent byte-count and SHA-256 recomputation: 200/200 files match manifest retained bytes and retained SHA-256; all retained hashes also match source SHA-256 fields.

## Requested-date vs actual internal DATE1
- Requested date labels: 200.
- DATE1 exact label matches: 188.
- Distinct internal DATE1 values: 188.
- Requested holiday labels that returned prior-session payloads: 12.
- All 12 duplicate payloads are byte-identical to the payload for their actual prior trading date; this was independently checked using SHA-256.

| Requested NSE holiday label | Actual embedded DATE1 | Prior-session payload SHA-256 |
|---|---|---|
| 2026-03-03 | 2026-03-02 | f292057e9e2b3817ce72918664e5ec59f51e066ee98607dbc9122e48ebdbc524 |
| 2026-03-26 | 2026-03-25 | a52faa47b27a038f59a786a0b1461b2086724193c492a156271c9fa0c63f6481 |
| 2026-03-31 | 2026-03-30 | 7051e4d86e58d12ea8203139c5b82fbb1c76edac4b02710d1464620182449d79 |
| 2026-04-03 | 2026-04-02 | 96351b146199ff099131aacbcaa0f87706aac601c59f20ff095a281c0c69b404 |
| 2026-04-14 | 2026-04-13 | 1c5de04734ae3b13e099aee20765134312bcd8606401e73ec51dd0e1b8c8cdd2 |
| 2026-05-01 | 2026-04-30 | 215b10ba246b88b61630900a18ce011fce694e29453d0e0fd7c322da7b15c5be |
| 2026-05-28 | 2026-05-27 | 3908795d4cf2e806bea987c92ea0273b398079b8e85b57671ce7dc50e07e221b |
| 2026-06-26 | 2026-06-25 | 79184636d7a73093a3bbeb6114b894641687bc814c75da27e9077c79f526c426 |
| 2026-09-14 | 2026-09-11 | b87ff28f3b73d59eb3f29cdd3d5b8c42236865317cc5f9dc4772d0f8f23236b0 |
| 2026-10-02 | 2026-10-01 | a59ef1a612abd664c4d002b2819c8e4e6764ad6bb8923764b3070bed2d10e336 |
| 2026-10-20 | 2026-10-19 | c9be4a9270c402f4b1296440d523fad34940a42a2b150ac3201b39dd54e93f44 |
| 2026-11-10 | 2026-11-09 | ed3c764b5a58368d95543146fec96d8534cc29cba6862cebf357a4f7d86c0093 |

## Official calendar reconciliation
Official sources used:
- NSE CM Circular NSE/CMTR/71775 dated 12-Dec-2025: 2026 Capital Market trading holiday schedule. Official PDF: https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf
- NSE CM Circular NSE/CMTR/76941 dated 19-Oct-2026: Diwali Muhurat live trading on Sunday 08-Nov-2026. Official PDF: https://archives.nseindia.com/content/circulars/CMTR76941.pdf
- NSE CM Circular NSE/CMTR/72349 dated 16-Jan-2026: Union Budget live trading session on Sunday 01-Feb-2026. Public copy reviewed: https://www.steelcitynettrade.com/Circulars/Live%20Trading%20Session%20on%20February%2001%2C%202026%20%E2%80%93%20Presentation%20of%20Union%20Budget.pdf

The existing Library file `NIFTY50_calendar_reconciliation_2026-01-21_to_2026-12-09(2).csv` was used only as a secondary index-observation cross-check (SHA-256 `ad08b0791fae7169b6210844351ccb3913a3ec4778d6e10fc5ffb4c381998f7e`). Within 2026-02-16 to 2026-11-20 it marks 189 expected index-observation dates. The 188 distinct raw DATE1 dates match 188 of those 189 dates exactly; the one expected special session absent from the raw archive is 2026-11-08 (Diwali Muhurat). Thus:
- 12 weekday holiday request labels are invalid session slots and duplicate prior-day payloads.
- 2026-11-08 is a valid special live session but is absent from the 200-file archive.
- Expected valid sessions in the archive's requested date window: 189.
- Distinct valid sessions actually present: 188.
- Coverage in requested window: 188/189; one special-session file missing.

## Corrected 200-session target
To form 200 distinct expected sessions ending 2026-11-20, the raw source set must include:
1. Missing 2026-11-08 Diwali Muhurat session within the current date window.
2. Eleven preceding expected sessions before 2026-02-16: 2026-02-01 (Union Budget special live session), 2026-02-02, 2026-02-03, 2026-02-04, 2026-02-05, 2026-02-06, 2026-02-09, 2026-02-10, 2026-02-11, 2026-02-12, 2026-02-13.

This is 12 additional expected-session dates in total (one within-window special session plus eleven earlier sessions). 2026-01-30 is not part of the minimum 200-session backfill after including the 2026-02-01 special session.

## Decision
- Expected Trading Session Reconciliation for the existing archive: PASS — all 200 raw files are byte/hash verified; 12 holiday duplicates are precisely adjudicated; 188 actual dates reconcile to the 189-date official/index calendar, with the single missing 08-Nov Muhurat session identified.
- 200-distinct-session canonical panel: NOT PASS / BLOCKED — only 188 distinct dates exist in the current archive; 12 additional session files are required.
- Do not treat 200 requested labels as 200 sessions. Do not forward-fill, fabricate or synthesize missing rows.
- Existing 20-Nov PIT Security Master correction remains separate and does not remove this session coverage blocker.
- No selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, engines, production workflow or GCR state changed.

## Next bounded action
Retrieve only the 12 identified official NSE raw Full Bhavcopy files (including the two special Sunday sessions) through the existing free official-source acquisition route; verify exact DATE1, bytes, SHA-256, schema and per-file source/retrieval metadata. Then append them to a separate research-only 200-session panel candidate and run uniqueness/continuity tests. Do not mutate the existing accepted archive or production data. If any official file cannot be retrieved, leave that date UNKNOWN and keep the 200-session gate blocked.

Constraints: ₹0, official/free sources only, no synthetic rows, no guessed mapping, no forward-fill, no fabricated timestamps, no look-ahead, and no repeated PASS work.
