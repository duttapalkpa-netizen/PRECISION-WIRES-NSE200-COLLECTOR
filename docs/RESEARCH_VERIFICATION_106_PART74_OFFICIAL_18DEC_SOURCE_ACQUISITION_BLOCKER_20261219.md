# PRECISION-WIRES Research Verification 106 — Part-74 (Correction: Library file located)
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: verify user-saved 18-Dec full bhavcopy, calculate byte hash, structural QA, and retain separate-source provenance boundaries.

## Continuity / reuse
- Re-read Master Continuity Ledger and Parts 71–73. Reused Run #553 / artifact 17138800063 and Run #614 / artifact 17294002956. No 200-session rebuild, no Engine A–E / CORE-672 rerun, no production selector/ranking change.
- Correcting the earlier Part-74 blocker: the Library search initially missed the file, but a subsequent search located `2026-12-18_Full_Bhavcopy.csv`. The earlier statement that no 18-Dec bhavcopy was present is superseded by this correction.

## Located Library file
- Name: `2026-12-18_Full_Bhavcopy.csv`
- Library file id: `libfile_b1c2f7f5d5a88191badeb1bb3933ea50`
- File id: `file_0000000075d48211a659bb48a7bcd8dd`
- Library created_at: `2026-12-19T06:29:17Z` (this is Library ingestion time, not claimed as NSE retrieval time).
- Exact byte size: 405,026
- SHA-256: `f483a67f0bff49c691be457e2910642993dd1d942a0584563191ac7b1f146ed2`
- Parsed rows: 3,582; columns: 15; every DATE1 value is 18-Dec-2026.
- Series counts: EQ 2,803; SM 358; BE 175; ST 95; GS 56; GB 38; BZ 31; IV 15; RR 6; E1 5.
- Embedded delivery fields `DELIV_QTY` and `DELIV_PER` are present in this file.

## Structural QA
- PASS: file readable as CSV; 3,582 data rows; 15 expected fields; no blank symbols.
- PASS: all 3,582 rows have DATE1 = 18-Dec-2026.
- PASS: duplicate SYMBOL+SERIES+DATE1 keys = 0.
- PASS: all 10 core numeric fields parse without errors or negative values.
- PASS: LOW_PRICE <= HIGH_PRICE for all rows; CLOSE_PRICE is within the low/high range for all rows.
- PASS: delivery dash markers are paired; 206 rows have `-` in both DELIV_QTY and DELIV_PER; no malformed non-dash delivery values.
- Structural/row-level file QA = PASS.

## Provenance and separate delivery file boundary
- The file is now located, byte-hashed and structurally QA-checked. However, the Library record does not by itself establish the original NSE download URL, retrieval receipt/time, or original-source byte identity. Those provenance fields remain UNKNOWN until source receipt or byte-for-byte official comparison is available.
- Separate official Security-wise Delivery Positions file `MTO_18122026.DAT` has not been located in Library in this search. This is NOT a blocker for the embedded delivery columns in the located full bhavcopy, but separate MTO reconciliation remains pending.
- The CM-UDiFF zip listing remains a distinct official file; no claim is made that this CSV is byte-identical to that zip's decompressed contents.

## Cutoff / production decision
- Part-73 established 11-Dec-2026 as the latest matured H+5 cutoff. The 18-Dec file is a market session input, not a matured forward-outcome cutoff. No new matured H+5 result is claimed in this correction.
- Rank 31–50 remains shadow-only; Production Top-30 unchanged. No selector, RANKING_SCORE, +1 PRESSURE_FADE, Engine A–E or CORE-672 changes.
- ₹0 spend; no paid APIs, synthetic rows, fabricated timestamps or external contact.

## Updated decision
`PART74_LIBRARY_18DEC_FULL_BHAVCOPY_LOCATED__SHA256_AND_STRUCTURAL_QA_PASS__ORIGINAL_NSE_RECEIPT_AND_SEPARATE_MTO_RECONCILIATION_UNKNOWN__NO_NEW_MATURED_H5_CUTOFF__RANK31_50_SHADOW_ONLY__TOP30_UNCHANGED`
