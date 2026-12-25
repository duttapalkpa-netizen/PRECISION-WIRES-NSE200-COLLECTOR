# PRECISION-WIRES Research Verification 106 — Part-39
Date: 17-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight and PASS reuse
- Read the latest GitHub Master Continuity Ledger; pre-Part-39 blob SHA: `2a23695fbb75489365e530750de752d3d6696e65`; latest Part-38 ledger commit: `7301d40dfb9d1ac6b04a07f0aa87d0602ab9c0af`.
- Read Part-37 and Part-38 reports/QA and listed Library `/PRECISION-WIRES/Part-37/` and `/PRECISION-WIRES/Part-38/` artifacts.
- Reused Part-35 43-row candidate audit, Part-37 43-row crosswalk, Part-36 five-source evidence register, Part-55 55-symbol historical exception resolution, Part-34 crosswalk, and the 20-Nov PIT MII master. No 200-session rebuild, no Part-34 2,958-pair rerun, no Part-35/37 reconstruction, and no repeated Part-36 circular collection.

## 2. Seven-record reconciliation — discrepancy explained as a cross-artifact scope difference
The Part-35 candidate audit and Part-37 crosswalk contain 43 rows: 37 rename candidates + 6 unresolved rows. A separate older `research_only_55_historical_exception_resolution_v2.csv` contains the additional unresolved `SPELS` row (candidate date 09-Sep-2026; old-symbol EQ observations 17-Aug-2026 to 09-Sep-2026; no official symbol-change resolution in that audit). This reconciles the instruction's seven-record universe as a union of the six Part-37 unresolved records plus SPELS; it does not change the Part-35/37 row counts.

### Three rows with newly surfaced 2026 symbol-history information (not accepted mappings)
- `SETFNN50 → SBINEXT50`, effective 30-Oct-2026 in the Library history file.
- `SHUKRAPHAR → SHUKRAMED`, effective 20-Nov-2026 in the Library history file.
- `VIRAT → BRAHMVIRAT`, effective 19-Nov-2026 in the Library history file.
All remain review-only because the Part-35 audit had no verified expected-new-symbol mapping for these rows and the Library source copy's provenance is unverified.

### Four still unresolved records
- `SETFGOLD`: no old-symbol row in the 1,091-row Library history; the file does contain a 24-Nov-2015 row where SETFGOLD was the NEW_SYMBOL from SBIGETS. That older predecessor relationship does not resolve the 2026 candidate.
- `SETFNIF50`: no old-symbol row; the file contains a 24-Nov-2015 row where SETFNIF50 was the NEW_SYMBOL from SETFNIFTY. Not a 2026 resolution.
- `SETFNIFBK`: no old-symbol row; the file contains a 24-Nov-2015 row where SETFNIFBK was the NEW_SYMBOL from SETFBANK. Not a 2026 resolution.
- `SPELS`: present as an unresolved old-symbol EQ observation in the separate Part-55 55-symbol exception file; no official new-symbol resolution found in that file or a matching row in the 1,091-row Library history.

This yields the requested seven-record reconciliation: 3 records with new 2026 symbol-history information + 4 unresolved. `SPELS` is the additional seventh record omitted from the 43-row Part-35 audit. The result is a cross-artifact reconciliation, not official-source confirmation.

## 3. Historical ISIN continuity — still blocked
- Part-35's 20-Nov-2026 MII and 22-Nov legacy EQUITY_L checks are current-symbol anchors only; they do not supply ISIN on old-symbol daily rows.
- Part-34's 3,001-pair crosswalk joins the 20-Nov PIT MII master, not a date-by-date MII master series.
- Library search surfaced MII daily payloads for 08-Nov and 09-Nov-2026 and the accepted 20-Nov PIT master; no date-aligned MII master payloads for the four direct-source candidates' effective-date boundaries (09-Feb, 27-Feb, 15-Apr, 02-Nov 2026) were located in this bounded search.
- Therefore historical per-session ISIN continuity remains 0 accepted. No ISIN backfill or symbol identity promotion.

## 4. Official NSE symbol CSV retrieval — still blocked
- Official NSE page lists “Changes in Symbols (.csv)” (62 KB), updated 08-Dec-2026: https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading
- Direct endpoint attempted: https://nsearchives.nseindia.com/content/equities/symbolchange.csv
- Browser open and direct download/network attempts failed; no original CSV bytes, receipt, byte count or SHA-256 were obtained. No byte comparison with the Library reference file is claimed.

## 5. Part-38 GitHub artifact integrity correction
During Part-39 read-back, the Part-38 GitHub paths were found to contain misrouted contents: the report path held manifest-shaped JSON and the manifest path held QA-shaped JSON. The Library Part-38 report and QA remain readable. Part-39 corrects the GitHub report and manifest paths and records the correction; the original Part-38 QA file remains the source of the correct QA values.

## 6. Acceptance / invariants
- Seven-record cross-artifact reconciliation: PASS as a count/scope reconciliation (37 + 6 in Part-35/37; plus SPELS in Part-55 union); official identity proof: NOT PASS.
- 37 rename candidates: previous 37/37 exact matches to the unverified Library reference copy reused; no promotion.
- Official NSE symbol CSV bytes / receipt / SHA-256: BLOCKED.
- Historical ISIN continuity accepted: 0.
- Active/eligible membership accepted: 0.
- Production mapping promoted: 0.
- Production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX, workflows and acquisition configuration unchanged.

## Decision
`PART39_SEVEN_UNRESOLVED_SCOPE_RECONCILED__3_SYMBOL_HISTORY_HITS_REVIEW_ONLY__4_REMAIN_UNRESOLVED__OFFICIAL_CSV_AND_HISTORICAL_ISIN_CONTINUITY_BLOCKED__NO_PRODUCTION_PROMOTION`

₹0 spend; free official sources only; no synthetic rows, fabricated timestamps, guessed mappings or unsupported source promotion.