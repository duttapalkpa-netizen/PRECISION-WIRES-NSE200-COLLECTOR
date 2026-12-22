# PRECISION-WIRES V11.3 — Research Verification 107, Part-88
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — original NSE CM MII payload recovery

Decision: PART88_OFFICIAL_MII_SOURCE_CONTRACT_AND_20NOV_PRIOR_ANCHOR_RECONFIRMED__19NOV_RAW_PAYLOAD_NOT_LOCATED__DATED_ROWS_AND_PIT_LEDGER_BLOCKED

## 1. Continuity preflight
- Re-fetched docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md; blob SHA observed: 48a7ccf14ea6aa651b5a0fdfbcc6b89871313b42.
- Re-read Parts 49, 85, 86 and 87. Reused all prior PASS evidence; no panel rebuild, archive rehash, duplicate crosswalk, tests, workflow dispatch or production changes.
- Reused prior 20-Nov MII archive SHA-256: 941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59.
- Reused compressed MII SHA-256: 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d.
- Reused decompressed CSV SHA-256: 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad; 48,153 rows × 120 columns. Not rehashed in Part-88.

## 2. Bounded payload retrieval
- Library searches for NSE_CM_security_19112026.csv.gz and Reports-Archives-Multiple-19112026.zip did not surface original 19-Nov raw payload bytes or a receipt.
- Library search for NSE_CM_security_20112026.csv.gz surfaced the prior Part-34 hash manifest. The 20-Nov single-date anchor is reused; no second extraction or rehash.
- Official NSE All Reports indexed page exposes a date selector and separate report labels but not the historical 19-Nov report-specific download URL/response bytes.
- Circular NSE/MSD/60315 confirms daily MII dissemination and the NSE_CM_security_ddmmyyyy.csv.gz naming pattern. Circular NSE/MSD/67344 distinguishes NSE Listed securities and NSE Listed and BSE Exclusive securities. Same basename, distinct populations: do not guess a URL.
- No raw 19-Nov bytes, receipt, byte count, compressed hash or decompressed hash is claimed. Neither date's two variants were newly acquired as a paired dataset.

## 3. Identity and series
- SHUKRAMED current ISIN INE551C01044 is source-confirmed, but exact 20-Nov SHUKRAMED + EQ + ISIN MII row was not independently re-read in this part.
- BRAHMVIRAT current ISIN INE467D01017 is source-confirmed by an 11-Dec NSE quote snapshot; reported series BE, class Equity, status Permitted to trade, Trading Status Active.
- VIRAT → BRAHMVIRAT effective 19-Nov is confirmed by the Part-85 NSE circular. The later BE quote does not establish the 19/20-Nov MII series.
- Never coerce BRAHMVIRAT BE into EQ. Exact dated SYMBOL + SERIES + ISIN rows remain NOT_VERIFIED.

## 4. Acceptance
- Official daily MII source contract: PASS (circulars 60315 and 67344 reused).
- Two population labels: PASS as source-contract evidence; retain variants separately.
- 20-Nov single-date anchor: REUSED PRIOR PASS (48,153 × 120; hashes above).
- 19-Nov NSE-only and NSE+BSE-exclusive raw payloads: NOT LOCATED / UNKNOWN.
- 20-Nov two-variant paired deliverables: NOT RE-ACQUIRED; one prior master anchor only.
- SHUKRAMED dated 20-Nov EQ+ISIN row: NOT_VERIFIED in Part-88.
- BRAHMVIRAT dated 19/20-Nov series+ISIN row: NOT_VERIFIED.
- Historical per-session ISIN accepted: 0; PIT active/eligible membership accepted: 0.
- Full-universe PIT decision ledger: NOT_BUILT / BLOCKED; MII DelFlg: UNKNOWN; V11.4: BLOCKED / NOT_ADMISSIBLE.

## 5. Next action
- Use NSE All Reports date selector for 19-Nov and 20-Nov-2026, independently selecting each exact report label; capture response identity, receipt and original bytes before hashing.
- If the date-selected response is not retrievable through the available read-only interface, record the limitation; no guessed URL, vendor SFTP workaround, external contact or synthetic substitute.
- After acquisition, verify gzip, compute compressed/decompressed SHA-256, record bytes/rows/columns/headers/source label/date/retrieval timestamp, then inspect exact TckrSymb + SctySrs + ISIN rows and raw status fields.
- Build PIT Decision Ledger only after dated sources and authoritative status semantics are accepted.

## 6. Invariants
₹0; official/free sources only; no paid APIs, external contact, synthetic rows, guessed mappings, forward-fill, fabricated timestamps, workflow dispatch, tests, production integration, ranking changes or Engine A–E / CORE-672 rebuild. Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
