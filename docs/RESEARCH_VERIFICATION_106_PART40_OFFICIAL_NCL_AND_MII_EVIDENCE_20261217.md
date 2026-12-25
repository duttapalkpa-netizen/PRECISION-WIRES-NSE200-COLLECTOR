# PRECISION-WIRES Research Verification 106 — Part-40
Date: 17-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight and PASS reuse
- Re-read current GitHub Master Continuity Ledger (pre-Part-40 blob SHA `fdd30e927dc5823de1d5684363805d4af9cfbf39`), Part-39 report, QA, seven-record reconciliation CSV and manifest.
- Reused Part-39 seven-record union and Part-36 direct-source evidence; no repeat of the 200-session panel, 2,958-pair crosswalk, 37/37 history cross-check, 43-row audit or seven-record count reconciliation.
- Part-39 accepted facts remain: seven-record scope reconciled; three 2026 history hits review-only; four unresolved = SETFGOLD, SETFNIF50, SETFNIFBK, SPELS.

## 2. New official NSE Clearing evidence: ETF identity/name confirmed for two unresolved records
Two official NSE Clearing circulars independently list the following symbols and scheme names:
- `SETFNIF50` — `SBI-ETF NIFTY 50`
- `SETFNIFBK` — `SBI-ETF NIFTY BANK`

Evidence:
- NCL/CMPT/72952, Circular 0081/2026, dated 23-Feb-2026; revised cross-margin eligible ETF list effective 25-Feb-2026.
- NCL/CMPT/73923, Circular 0148/2026, dated 27-Apr-2026; revised cross-margin eligible ETF list effective 29-Apr-2026.
- Both circulars list the above symbols with the same SBI ETF scheme names. These are official Clearing Corporation records and establish scheme-name identity/cross-margin eligibility in the stated periods only.
- They do NOT establish the symbols' status on 29-Oct-2026, a symbol-change effective date, a replacement ticker, an ISIN, or active/eligible membership in the MII security master on the candidate date. Therefore these two remain unresolved for historical rename/ISIN acceptance, but the scheme-name identity evidence is now attached.

Additional context:
- NCL/CMPT/73923 also lists `SETFNN50` — `SBI-ETF NIFTY NEXT 50`; that is one of Part-39's three review-only 2026 history-hit records, not one of the four unresolved rows.
- The Library history file's 24-Nov-2015 rows (SBIGETS→SETFGOLD, SETFNIFTY→SETFNIF50, SETFBANK→SETFNIFBK) are predecessor history and do not independently prove 2026 changes.

## 3. Official MII file specification clarified; date-aligned payloads still unavailable
- NSE circular NSE/MSD/60315 dated 19-Jan-2024 establishes daily website dissemination of `NSE_CM_security_ddmmyyyy.csv.gz` on the NSE All Reports page, effective 05-Feb-2024.
- NSE circular NSE/MSD/67344 page 3 distinguishes two different CM MII security files: (a) NSE Listed securities and (b) NSE Listed and BSE Exclusive securities. Both use the same filename pattern but are different payload categories; therefore basename alone is not enough to identify the variant.
- The existing Library evidence located in the bounded Part-40 search includes 08-Nov and 09-Nov 2026 payloads and the 05-Nov files recorded in the earlier discovery checkpoint. No exact 28/29/30-Oct 2026 dual-variant MII payloads, or 01/02-Nov 2026 dual-variant payloads, were found in the bounded search.
- Direct archive URL attempts for the symbol-change CSV and dated MII files failed at the network/download layer. No original source bytes, retrieval receipt, byte count or SHA-256 are claimed.

## 4. Four unresolved records — Part-40 disposition
| Symbol | New Part-40 evidence | Disposition |
|---|---|---|
| SETFGOLD | Only older Library predecessor row SBIGETS→SETFGOLD (24-Nov-2015); no new official 2026 evidence | UNRESOLVED |
| SETFNIF50 | Official NCL circulars identify SBI-ETF NIFTY 50 on 25-Feb and 29-Apr 2026; no 29-Oct/30-Oct MII snapshot or replacement-symbol proof | UNRESOLVED for 2026 rename/ISIN |
| SETFNIFBK | Official NCL circulars identify SBI-ETF NIFTY BANK on 25-Feb and 29-Apr 2026; no 29-Oct/30-Oct MII snapshot or replacement-symbol proof | UNRESOLVED for 2026 rename/ISIN |
| SPELS | Prior Part-55 historical EQ observation; no official rename/MII identity evidence recovered in Part-40 | UNRESOLVED |

## 5. Acceptance / invariants
- Official Clearing scheme-name identity evidence for SETFNIF50 and SETFNIFBK: PASS (bounded to circular effective periods).
- Official NSE symbol-change CSV bytes / receipt / SHA-256: BLOCKED.
- Date-aligned daily MII master snapshots at relevant boundaries: NOT FOUND in bounded Library search; direct archive retrieval BLOCKED.
- Historical per-session ISIN continuity accepted: 0.
- Historical rename mapping promoted: 0.
- Active/eligible membership accepted: 0.
- Production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0, workflows and acquisition configuration unchanged.
- Spend: ₹0. No synthetic rows, fabricated timestamps, guessed mappings, unsupported source promotion or external contact.

## Decision
`PART40_OFFICIAL_NCL_SCHEME_IDENTITY_EVIDENCE_ADDED_FOR_SETFNIF50_AND_SETFNIFBK__SYMBOLCHANGE_CSV_AND_DATE_ALIGNED_MII_PAYLOADS_BLOCKED__FOUR_RENAME_ISIN_CASES_REMAIN_UNRESOLVED__NO_PRODUCTION_PROMOTION`

## Primary official source URLs
- NSE Clearing NCL/CMPT/72952: https://nsearchives.nseindia.com/content/circulars/CMPT72952.pdf
- NSE Clearing NCL/CMPT/73923: https://nsearchives.nseindia.com/content/circulars/CMPT73923.pdf
- NSE MII daily dissemination NSE/MSD/60315: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- NSE MII two-variant clarification NSE/MSD/67344: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- NSE All Reports: https://www.nseindia.com/all-reports
- NSE Securities Available for Trading: https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading
- NSE symbol-change CSV endpoint: https://nsearchives.nseindia.com/content/equities/symbolchange.csv