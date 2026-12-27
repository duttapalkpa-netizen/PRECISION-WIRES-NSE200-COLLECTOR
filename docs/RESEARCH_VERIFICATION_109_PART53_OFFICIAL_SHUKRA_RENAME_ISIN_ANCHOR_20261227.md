# PRECISION-WIRES V11.3 — Research Verification 109 / Part-53
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — official minimum-cohort identity / ISIN anchor
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | official public NSE evidence | no backtest

## 1. Mandatory ledger preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch main; public; write permission confirmed.
- Master Continuity Ledger fetched first. Pre-Part-53 blob: 83c2a9669b2430b12b8c5c0e18606ef640697d39.
- Latest prior ledger commit: da88769ceb6f2ef655a56782236a4f4dce02f35f (Part-52).
- Part-52 Report read-back blob: a2c05f7adc4839a27a39008eda5ed0611376849e.
- Part-52 QA read-back blob: 775df3505a4972a5da088a42254dfa511ee6e14f.
- Part-52 report/QA and existing accepted data integrity checks were reused; no duplicate panel rebuild, archive rehash, or schema rerun.

## 2. New official NSE evidence — SHUKRA rename event
Three public official NSE-hosted source documents were retrieved and inspected:

A. NSE Listing Circular NSE/CML/77446, Circular Ref. 2061/2026, dated 16-Nov-2026:
- Explicitly states SHUKRAPHAR changes to SHUKRAMED effective 20-Nov-2026.
- Official source: https://nsearchives.nseindia.com/content/circulars/CML77446.pdf
- Web evidence lines: circular/date at lines 10–19; effective date and mapping at lines 21–43.

B. NSE-hosted issuer disclosure dated 16-Nov-2026:
- States ISIN INE551C01044; old symbol SHUKRAPHAR; new symbol SHUKRAMED; NSE approval reference NSE/LIST/418 dated 16-Nov-2026; effective in NSE master records 20-Nov-2026.
- Official source: https://nsearchives.nseindia.com/corporate/SHUKRA_16112026190531_Reg_30_change_of_name_shukra_sw.pdf
- Web evidence lines: ISIN and disclosure at lines 27–32; symbol transition at lines 47–51.

C. NSE Press Release No. 1 dated 12-Aug-2026:
- Initial listing effective 14-Aug-2026; identifies SHUKRAPHAR / Shukra Pharmaceuticals Limited / ISIN INE551C01044 / EQ.
- Official source: https://nsearchives.nseindia.com/web/pressrelease/2026-08/PR_LIST_12082026_20260812181801.pdf
- Web evidence lines 8–17.

### New PASS — limited and explicit
Official event-level symbol/ISIN identity bridge:
SHUKRAPHAR → SHUKRAMED, ISIN INE551C01044, NSE effective date 20-Nov-2026.
This supersedes the earlier candidate-only/unverified Library symbol-history mapping for this one rename event. It does not promote other symbol mappings.

### SHA-256 boundary
The official PDF URLs and content were inspected through the web reader. Direct binary download attempts failed; original PDF bytes were not obtained in this run. Therefore SHA-256, byte count, and local file integrity for these three PDFs are NOT_COMPUTED / NOT_AVAILABLE. No digest has been invented. The previously retained MII archive hashes remain reused prior QA only and are not hashes of these circulars.

## 3. Minimum cohort — exact boundary
Candidate: SHUKRAMED / INE551C01044 / EQ.

| Gate | Result |
|---|---|
| NSE official old→new symbol mapping and effective date | PASS |
| NSE-listed initial old-symbol identity + ISIN + EQ | PASS |
| Same ISIN carried in issuer's NSE-hosted rename disclosure | PASS |
| Event-level identity bridge across 20-Nov rename | PASS |
| Dated active/eligible PIT membership for each session | BLOCKED |
| 19/20-Nov MII payload-specific official variant/population/cutoff receipts | UNKNOWN 4/4 |
| Historical per-session ISIN continuity across full 200-session panel | UNKNOWN |
| Accepted PIT membership rows | 0 |
| G0 | BLOCKED |

Important reconciliation:
- Prior retained MII content audit recorded SHUKRAMED/EQ in both 19-Nov and 20-Nov MII variants. The official NSE circular says the new symbol becomes effective 20-Nov. The 19-Nov content/date appearance therefore requires original file receipt, variant and cutoff verification; it is not used to shift the official effective date or infer 19-Nov PIT membership.
- 20-Nov Security Master remains an identity/master snapshot, not a dated active/eligible membership snapshot.
- 19-Nov CM daily trading-file absence is not evidence of delisting.
- This PASS validates the rename-event identity bridge only. It does not prove tradability, active membership, or all-session ISIN continuity.

## 4. No backtest / invariants
- Backtest NOT RUN — no authorization.
- No NSE/BSE raw data acquisition, scraping, endpoint probing, workflow dispatch, simulation, or production changes.
- ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## Decision
PART53_OFFICIAL_NSE_RENAME_EVENT_PASS__SHUKRAPHAR_TO_SHUKRAMED__ISIN_INE551C01044__EFFECTIVE_2026_11_20__PDF_SHA256_NOT_COMPUTED_NO_BINARY_BYTES__DATED_ACTIVE_PIT_BLOCKED__MII_RECEIPTS_UNKNOWN_4_OF_4__FULL_SESSION_ISIN_CONTINUITY_UNKNOWN__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST.
