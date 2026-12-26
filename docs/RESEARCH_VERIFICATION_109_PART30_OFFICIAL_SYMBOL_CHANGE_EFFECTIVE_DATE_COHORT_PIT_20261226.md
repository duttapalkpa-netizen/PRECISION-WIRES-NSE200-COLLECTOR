# PRECISION-WIRES V11.3 — Research Verification 109 / Part-30
Date: 2026-12-26 | Priority: 100/100 | Cost: ₹0

## Decision
PART30_OFFICIAL_NSE_SYMBOL_CHANGE_EFFECTIVE_DATES_PASS_2_OF_2__SHUKRAMED_19NOV_MII_EARLY_SYMBOL_OBSERVATION_EXPLAINED_BY_20NOV_EFFECTIVE_DATE__BRAHMVIRAT_SYMBOL_CHANGE_19NOV_CONFIRMED__BRAHMVIRAT_EQ_BE_SERIES_MISMATCH_UNKNOWN__MII_FIELD_0_1_AND_DELFLG_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST

## 1. GitHub preflight
- PUBLIC repository; main branch.
- Latest pre-Part-30 commit: e7e31d9a0fbf3918f0cfe21effcd0c419442c96a.
- Master Continuity Ledger blob SHA-1: 2b2b4c49d92785023ac3efde13d4df7d3ab8956d.
- Part-29 PASS population signature and four-payload comparison reused; no repetition.

## 2. Official NSE symbol-change evidence — new PASS
### SHUKRAPHAR → SHUKRAMED
- NSE Circular NSE/CML/77446, Circular Ref. 2061/2026, dated 16-Nov-2026, states Shukra Pharmaceuticals Limited symbol changes from SHUKRAPHAR to SHUKRAMED effective 20-Nov-2026. Official PDF: https://nsearchives.nseindia.com/content/circulars/CML77446.pdf
- Issuer's Regulation 30 disclosure dated 16-Nov-2026 independently states ISIN INE551C01044 and the same 20-Nov-2026 effective date. Official NSE archive PDF: https://nsearchives.nseindia.com/corporate/SHUKRA_16112026190531_Reg_30_change_of_name_shukra_sw.pdf
- Dated CM Security_File observation: 19-Nov uses SHUKRAPHAR EQ; 20-Nov uses SHUKRAMED EQ. This exactly follows the official effective date.
- The retained MII 19-Nov payload contains the new SHUKRAMED symbol before its official effective date, while the 19-Nov traded CM file still uses SHUKRAPHAR. This is now classified as a master-snapshot/effective-date timing boundary, not evidence that the official effective date moved earlier. Do not use the 19-Nov MII new-symbol row to rewrite the 19-Nov PIT traded symbol.
- Symbol-change mapping and effective date: PASS. MII snapshot cutoff/availability timestamp semantics remain UNKNOWN; historical PIT admission for that MII row remains BLOCKED pending timestamp/availability proof.

### VIRAT → BRAHMVIRAT
- NSE Circular NSE/CML/77472, Circular Ref. 2075/2026, dated 17-Nov-2026, states VIRAT changes to BRAHMVIRAT effective 19-Nov-2026. It identifies the company as being in the 'Permitted to Trade' category at NSE. Official PDF: https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
- Dated CM Security_File shows BRAHMVIRAT BE on 19-Nov and 20-Nov. The Library symbol-history file also records VIRAT → BRAHMVIRAT effective 19-Nov-2026.
- Symbol-change mapping/effective date: PASS. The NSE circular's 'Permitted to Trade' category is not proof of the MII `PrtdToTrad` field's numeric 0/1 meaning and is not proof of EQ/BE equivalence.

## 3. Retained symbol-history file integrity
- File: NSE_Symbol_Change_History.csv; 70,585 bytes; 1,092 lines including header.
- Direct SHA-256: ddb7e00772fe21b32cdbc8595b85f8b7dcac749b92b45cf3217d2bfaee462a32.
- The two relevant rows (VIRAT → BRAHMVIRAT, 19-Nov-2026; SHUKRAPHAR → SHUKRAMED, 20-Nov-2026) are corroborated independently by the official NSE circulars above. File-wide provenance is not assumed solely from filename.

## 4. Minimum-cohort identity and series status
| Company / ISIN | Official change | MII observation | CM traded-file observation | PIT conclusion |
|---|---|---|---|---|
| Shukra Medtech / INE551C01044 | SHUKRAPHAR → SHUKRAMED effective 20-Nov | 19-Nov MII already displays SHUKRAMED EQ; 20-Nov MII SHUKRAMED EQ | 19-Nov SHUKRAPHAR EQ; 20-Nov SHUKRAMED EQ | Symbol mapping PASS; 19-Nov MII snapshot timing unknown; do not retroactively use new symbol for 19-Nov PIT. |
| Brahm Virat Industries / INE467D01017 | VIRAT → BRAHMVIRAT effective 19-Nov | 19/20-Nov MII BRAHMVIRAT EQ | 19/20-Nov CM file BRAHMVIRAT BE | Symbol mapping PASS; EQ-vs-BE series crosswalk UNKNOWN; no series coercion. |

- The dated CM Security_File CSV does not contain an ISIN column. The issuer disclosure provides Shukra ISIN, but the available CM row itself cannot independently prove ISIN continuity.
- BRAHM VIRAT official circular does not supply ISIN in the inspected circular and does not define the EQ-vs-BE discrepancy. No automatic series mapping is permitted.

## 5. Still unresolved gates
- Official per-file NSE All Reports receipt/response for the four MII payloads: UNKNOWN.
- MII `PrtdToTrad=0/1` semantics: UNKNOWN. NSE circulars here do not define these values.
- MII `DelFlg=Y/N` semantics: UNKNOWN. Legacy `security.txt` Delete Flag definitions cannot be transferred to MII CSV without explicit crosswalk.
- BRAHMVIRAT MII EQ vs CM BE equivalence: UNKNOWN.
- MII file generation/cutoff/availability timestamp relative to effective date: UNKNOWN.
- Minimum-cohort PIT admission: BLOCKED. Full-universe PIT accepted rows 0; historical per-session ISIN continuity accepted 0; G0 BLOCKED_NOT_ESTABLISHED.
- Backtest: NOT_RUN.

## 6. Controls
No new NSE download, scraping, endpoint probing, external contact, institutional application, simulation, backtest, workflow dispatch, production edit, merge, or spend. Existing Library evidence and official public NSE circulars only. ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2, and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Next highest-impact action
Resolve BRAHMVIRAT EQ-vs-BE only with an authoritative MII/CM series crosswalk or a date-effective NSE security-master/circular record. Separately obtain MII snapshot availability/cutoff semantics and official per-file receipts from retained evidence. Do not admit PIT rows or run a backtest until those gates are satisfied.
