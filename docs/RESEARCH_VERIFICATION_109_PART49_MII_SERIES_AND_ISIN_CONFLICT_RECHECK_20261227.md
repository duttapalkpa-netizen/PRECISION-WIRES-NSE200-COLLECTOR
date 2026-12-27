# PRECISION-WIRES V11.3 — Research Verification 109 / Part-49
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — targeted retained MII snapshots vs dated CM trading reports for SHUKRAMED, BRAHMVIRAT and three ISIN conflicts
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | read-only targeted reconciliation

## 1. Mandatory continuity preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch: main.
- Current Master Continuity Ledger fetched before work; pre-Part-49 blob SHA-1: 647810bea1c0dc3255e51fe51fbaf0f40f5d51a0.
- Latest Part-48 ledger commit: 601bc8af6b27df54e8e7adec55503d2e3d5e4bec.
- Part-48 report blob: 03cb62e091fc6a8d565ba8e35f419d820b41e162; QA blob: 85cb5e80e6dee8c28b00d9b636c433ebe06815e9; both fetched/read back.
- Prior PASS work reused: four MII raw byte-integrity/SHA-256 checks and schema checks were not repeated. Part-48 candidate symbol join was not repeated. No Run #498 replay.

## 2. Retained inputs and new byte-level evidence
### CM daily security trading reports (newly parsed)
- Library path: /PRECISION-WIRES V11.3/NSE_Bhavcopy_Security_Files/2026-11-19_to_2026-11-20/
- Security_File_2026-11-19.csv: 401,960 bytes; SHA-256 b56c51aed13becb823543dafb6aa3d4b2bc7f0f67d7bec9dd38b95bdeb5201b4; 3,555 rows × 15 columns; DATE1 exclusively 19-Nov-2026; 3,555 unique SYMBOL+SERIES keys; 0 duplicates; 0 blank SYMBOL/SERIES.
- Security_File_2026-11-20.csv: 405,548 bytes; SHA-256 ec8f1f246ad97ec2b4b57fd06a81084257d45c82b51af5072edbf586a9faaaa3; 3,583 rows × 15 columns; DATE1 exclusively 20-Nov-2026; 3,583 unique SYMBOL+SERIES keys; 0 duplicates; 0 blank SYMBOL/SERIES.
- These are retained Library extracts from the date archive family; byte integrity/structure are new local checks, but an independently retained NSE per-file receipt is not present in the inspected evidence. Do not overstate their provenance as independently receipt-verified.

### Retained MII payloads (targeted row inspection only; prior integrity PASS reused)
| Snapshot | Variant | Library bytes |
|---|---|---:|
| 19-Nov-2026 | NSE-listed | 1,284,829 |
| 20-Nov-2026 | NSE-listed | 1,284,571 |
| 19-Nov-2026 | NSE-listed + BSE-exclusive | 1,563,770 |
| 20-Nov-2026 | NSE-listed + BSE-exclusive | 1,564,844 |
- All four files are retained Library objects with the exact dated names. Part-46/earlier MII SHA-256, gzip and schema PASS results are reused, not rerun here. The four contemporaneous official per-file population/cutoff receipts remain UNKNOWN (4/4); screenshot linkage is not an NSE-origin receipt.
- Targeted row inspection found the expected 120-column MII schema. No new file hash is claimed in this part.

## 3. SHUKRAMED / INE551C01044 — date discrepancy clarified, PIT still blocked
- Both 19-Nov MII variants (NSE-only and combined) contain TckrSymb=SHUKRAMED, SctySrs=EQ, ISIN=INE551C01044.
- Both 20-Nov MII variants contain the same EQ/ISIN identity.
- 19-Nov CM daily Security_File has no SHUKRAMED trading row; 20-Nov CM daily Security_File has SHUKRAMED / EQ / 20-Nov-2026.
- Therefore the 19-Nov trading-file absence does not contradict the retained MII security-master presence and is not evidence of delisting or an identity mismatch. 20-Nov provides direct CM EQ trading-row concordance.
- Raw MII values for the EQ row on both dates: PrtdToTrad=0; SctyStsNrmlMkt=6; ElgbltyNrmlMkt=1; DelFlg=N. These are preserved as raw codes; no undocumented interpretation is applied.
- Identity/date contradiction: clarified by the new cross-file evidence. PIT admission: BLOCKED pending official per-file receipt/population proof and validated PIT field semantics. Do not promote to accepted PIT.

## 4. BRAHMVIRAT / INE467D01017 — BE-to-BE match newly found
- CM daily Security_File contains BRAHMVIRAT / BE on both 19-Nov and 20-Nov.
- All four retained MII snapshots contain BRAHMVIRAT / BE / INE467D01017; they also contain a separate BRAHMVIRAT / EQ row. Do not substitute EQ for BE.
- MII BE raw values: PrtdToTrad=1; SctyStsNrmlMkt=6; ElgbltyNrmlMkt=1; DelFlg=N. MII EQ row has distinct raw status/eligibility values (SctyStsNrmlMkt=1; ElgbltyNrmlMkt=0). No undocumented code meaning is inferred.
- New acceptance: BE-to-BE symbol/series/ISIN concordance PASS (content-level only). Prior Part-46 comparison of CM BE against MII EQ was a non-equivalent comparison and is superseded by discovery of the MII BE row. This does not make BRAHMVIRAT an EQ cohort member or grant PIT admission. It remains outside the 18-Dec EQ-only inventory and Run #498 candidate set; accepted PIT remains 0.

## 5. INTERARCH, SPAL, VGL — four-snapshot ISIN cross-check
The 18-Dec derived reconciliation had PART34 vs RUN614 conflicts; Run #498 candidate coverage matched RUN614. The four retained MII snapshots consistently match PART34 instead:
| Symbol | PART34 (18-Dec derived CSV) | RUN614 (18-Dec derived CSV) | MII EQ ISIN in all 4 snapshots | Content-level finding |
|---|---|---|---|---|
| INTERARCH | INE00M901018 | INE00M901026 | INE00M901018 | MII agrees with PART34 |
| SPAL | INE212I01016 | INE212I01024 | INE212I01016 | MII agrees with PART34 |
| VGL | INE273D01027 | INE273D01035 | INE273D01027 | MII agrees with PART34 |
- Each symbol is present as EQ in both NSE-only snapshots and both NSE-listed+BSE-exclusive snapshots, with the same ISIN in all four.
- This is strong cross-snapshot evidence against the RUN614 values, but the derived 18-Dec CSV has UNKNOWN provenance and the four MII per-file official receipts are still UNKNOWN. Therefore source adjudication remains BLOCKED; no ISIN is silently overwritten and no master data is corrected.
- Keep both source values and the four-snapshot MII evidence side-by-side until original source provenance/receipt is verified.

## 6. Acceptance matrix
| Work item | New result | Evidence / limitation |
|---|---|---|
| 19-Nov CM daily file byte/schema/key checks | PASS | 401,960 bytes; SHA-256 above; 3,555 rows; 0 duplicate keys |
| 20-Nov CM daily file byte/schema/key checks | PASS | 405,548 bytes; SHA-256 above; 3,583 rows; 0 duplicate keys |
| SHUKRAMED 19/20 MII EQ identity consistency | PASS — content-level | Present EQ/ISIN in both variants on both dates |
| SHUKRAMED 20-Nov CM EQ concordance | PASS — content-level | CM trading report has EQ row |
| SHUKRAMED 19-Nov CM trading row | NOT PRESENT | Absence does not prove delisting; MII still lists EQ |
| BRAHMVIRAT 19/20 BE-to-BE concordance | PASS — content-level | CM BE row and MII BE row share ISIN |
| INTERARCH/SPAL/VGL four-snapshot MII ISIN consistency | PASS — content-level | All 4 snapshots match PART34, not RUN614 |
| Authoritative resolution of 3 conflicts | BLOCKED | MII official per-file receipt/population proof missing; derived source provenance unknown |
| Official MII population/cutoff receipts | UNKNOWN 4/4 | No contemporaneous NSE-origin per-file receipt |
| Minimum accepted PIT cohort / G0 | 0 / BLOCKED | Content concordance is not PIT admission |
| Backtest / simulation | NOT RUN | No authorization; no approval inferred |

## 7. Controls and next action
- ₹0. No new exchange collection, external endpoint probing, institutional application/contact, paid route, workflow dispatch, simulation, backtest or production modification.
- No raw MII SHA/gzip rehash; prior PASS reused. New CM daily CSV SHA-256 values recorded above.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- Next highest-impact action: search only retained archive receipts/screenshots/metadata for official date/variant population binding of the four 19–20 Nov MII files. If no NSE-origin per-file evidence exists, keep receipt and PIT gates UNKNOWN/BLOCKED; do not pursue institutional permission routes.
- Decision: PART49_SHUKRAMED_MII_EQ_PRESENCE_CONFIRMED_AND_19NOV_TRADING_ABSENCE_NOT_DELISTING__BRAHMVIRAT_BE_TO_BE_MATCH_FOUND__3_MII_ISIN_CONFLICTS_SUPPORT_PART34_BUT_OFFICIAL_RECEIPTS_UNKNOWN__PIT_G0_BLOCKED__NO_BACKTEST.
