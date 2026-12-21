# PRECISION-WIRES V11.3 — Research Verification 107, Part-49
Date: 21-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Point-in-Time active/eligible membership source-contract audit
Status: PARTIAL_PASS_SOURCE_CONTRACT_CONFIRMED__HISTORICAL_MEMBERSHIP_NOT_ACCEPTED
Decision: PART49_OFFICIAL_DAILY_MII_SOURCE_AND_TWO_VARIANT_CONTRACT_CONFIRMED__20NOV_ANCHOR_IS_IDENTITY_ONLY__DATE_ALIGNED_MEMBERSHIP_EVIDENCE_MISSING__PIT_GATE_BLOCKED

## 1. Continuity preflight and PASS reuse
- Re-read Master Continuity Ledger through Part-48; pre-Part-49 ledger blob: d7f595b285788bec09614137f91a06767219e0aa; Part-48 ledger commit: 5a88307c561db2b46923a02b03e3b5a121dae29c.
- Reused Part-34 identity crosswalk and Part-35/39/40/41 historical identity evidence. No repeat of the 200-session panel, 2,958/3,001 crosswalk, 43-symbol candidate audit, 18-symbol audit, 37/37 candidate check or seven-record scope reconciliation.
- Reused the accepted 20-Nov-2026 NSE CM MII master (48,153 rows × 120 columns; decompressed SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad). This is a single-date security-master identity anchor, not a dated active/eligible membership ledger.

## 2. Official NSE source-contract confirmation
- Official NSE circular NSE/MSD/60315 (19-Jan-2024) states that daily CM MII security master files are additionally disseminated on the NSE website through All Reports, effective 05-Feb-2024. File nomenclature: NSE_CM_security_ddmmyyyy.csv.gz.
- Official NSE circular NSE/MSD/67344 distinguishes two different CM MII payload variants sharing that basename: (A) NSE Listed securities and (B) NSE Listed and BSE Exclusive securities. The variant is therefore a required provenance field; filename alone is insufficient to identify the population.
- Official NSE All Reports page currently displays the daily CM MII security file(s), supporting the existence of a date-selectable official report family. It does not itself prove that every historical date/variant payload is retained or retrievable.
- Official evidence links:
  * https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
  * https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
  * https://www.nseindia.com/all-reports

## 3. PIT acceptance contract — specified, not yet satisfied
For each exchange session date T used by the historical universe, preserve both source variants separately and require:
1. Exact original NSE payload bytes, official report identity, selected report date, retrieval UTC timestamp, response/receipt metadata, byte count and recomputed SHA-256.
2. GZIP integrity and deterministic decompression; retain both compressed-source SHA-256 and decompressed CSV SHA-256.
3. Exact schema/header and row-count QA; unique composite TckrSymb+SctySrs; nonblank ISIN for records where the schema requires it; no symbol-only joins.
4. Preserve raw fields PrtdToTrad, SctyStsNrmlMkt, ElgbltyNrmlMkt, DelFlg, SctyTpFlg exactly. Do not infer active/eligible/tradable status until official field definitions and values are independently validated.
5. Date T must be the report's effective/session date, not the download date. Missing dates, unavailable variant, schema drift or uncertain semantics remain UNKNOWN/BLOCKED.
6. Build date-specific membership decisions from that date's MII payload(s), with separate NSE-listed and NSE-listed+BSE-exclusive populations. Never backfill membership from the 20-Nov anchor.
7. Join historical price rows by exact date + symbol + series + ISIN after identity continuity is established. A current-symbol anchor or later ISIN does not prove earlier identity.

## 4. Evidence gap matrix
| Requirement | Evidence available | Result |
| Daily official MII dissemination | NSE/MSD/60315 circular | PASS — source family |
| Two population variants distinguished | NSE/MSD/67344 circular | PASS — source contract |
| 20-Nov-2026 anchor integrity | Prior 48,153×120 QA and hash | PASS — single-date anchor only |
| Full 200-session date-aligned MII payloads | Not established in accepted evidence | UNKNOWN/BLOCKED |
| Historical raw field semantics for active/eligible | Not fully validated | UNKNOWN/BLOCKED |
| Full-universe dated PIT decision ledger | Not built | BLOCKED |
| Historical per-session ISIN continuity | Prior accepted count 0 | BLOCKED |
| Four rename/identity exceptions | SETFGOLD, SETFNIF50, SETFNIFBK, SPELS unresolved for 2026 identity/ISIN | BLOCKED |

## 5. Scope and non-claims
- No historical MII payloads were newly downloaded in this bounded audit; no raw bytes, retrieval receipts, byte counts or new hashes are claimed.
- This audit confirms the official daily source contract and the two-variant requirement; it does NOT establish 200-session active/eligible membership or promote any symbol/ISIN mapping.
- Part-40's bounded finding remains: 0 historical per-session ISIN continuity accepted; 0 active/eligible membership accepted; symbol-change CSV retrieval blocked.
- Fixed Rolling Backtest remains BLOCKED/NOT RUN. Part-48's two missing Bhavcopy files remain UNKNOWN.
- No source/test code changes, tests, workflow dispatch, backtest, NSE download, external contact or spend.
- Engine A–E, CORE-672 (56×12), Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. ₹0. UNKNOWN is neither PASS nor FAIL.

## 6. Next action
Recover date-selected original NSE All Reports CM MII files for the exact canonical session dates, preserving both official variants and receipts. Start with the previously identified high-impact rename/effective-date boundaries, then complete the full date spine only if the official source actually supplies the payloads. Validate schema/field semantics before creating the PIT decision ledger. Do not infer status or run the fixed backtest until all independent hard gates pass.

Decision: PART49_OFFICIAL_DAILY_MII_SOURCE_AND_TWO_VARIANT_CONTRACT_CONFIRMED__20NOV_ANCHOR_IS_IDENTITY_ONLY__DATE_ALIGNED_MEMBERSHIP_EVIDENCE_MISSING__PIT_GATE_BLOCKED
