# PRECISION-WIRES V11.3 — Research Verification 107, Part-91
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — original NSE MII historical payload recovery and dated identity validation

Decision: PART91_FOUR_DATE_VARIANT_MII_PAYLOADS_FOUND_AND_GZIP_SCHEMA_QA_PASS__DATED_IDENTITY_ROWS_PRESENT__MII_STATUS_SEMANTICS_AND_PIT_MEMBERSHIP_STILL_BLOCKED

## 1. Continuity preflight
- Re-fetched the current Master Continuity Acceptance Ledger, blob SHA d73611b83b650610958e3df87c41a14a9a9cd780, and re-read Part-90 report/QA.
- Part-90's missing-payload finding is superseded by the newly supplied Library files. Part-89's MII field-semantics boundary remains binding.
- No production, ranking, Engine A–E or CORE-672 changes; no workflow dispatch or paid source use.

## 2. Library inventory
Four date-by-variant payloads and two byte-identical renamed duplicates were found.
- 19-Nov smaller: NSE_CM_security_19112026.csv.gz; 1,284,829 bytes; SHA-256 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136.
- 19-Nov larger: NSE_CM_security_19112026 (1).csv.gz; 1,563,770 bytes; SHA-256 d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def.
- 20-Nov smaller: NSE_CM_security_20112026 (1).csv.gz; 1,284,571 bytes; SHA-256 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d.
- 20-Nov larger: NSE_CM_security_20112026 (2).csv.gz; 1,564,844 bytes; SHA-256 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d.
- NSE_CM_Security_Master_2026-11-19_Variant-01.csv.gz is byte-identical to the 19-Nov smaller payload.
- NSE_CM_Security_Master_2026-11-20_Variant-01.csv.gz is byte-identical to the 20-Nov smaller payload.
- The 20-Nov larger payload matches the previously accepted compressed MII anchor; decompressed SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad.

## 3. GZIP, schema and row QA
All four date-by-population payloads passed gzip decompression and UTF-8 CSV parsing. Each has 120 columns, identity fields TckrSymb, SctySrs, ISIN, and raw fields PrtdToTrad and DelFlg. No blank ISINs or duplicate composite identity keys were found.

| Date | Empirical variant | Data rows | Columns | Compressed SHA-256 |
|---|---|---:|---:|---|
| 19-Nov-2026 | Smaller | 38,487 | 120 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 |
| 19-Nov-2026 | Larger | 48,144 | 120 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def |
| 20-Nov-2026 | Smaller | 38,495 | 120 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d |
| 20-Nov-2026 | Larger | 48,153 | 120 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d |

Within each date, every smaller-variant identity key is present in the larger variant. The larger variant has 9,657 additional keys on 19-Nov and 9,658 on 20-Nov. For common keys, the only observed row-field difference between same-date variants is UpdDt: 3,287 rows on 19-Nov and 3,302 rows on 20-Nov. Additional rows in the larger variant carry raw PrtdToTrad=2; this is an observed raw value only, not an interpreted population label or tradability status.

## 4. Dated identity findings
Both variants on both dates contain five rows each for each anchor symbol, spanning series BE, BL, EQ, IQ and RL.
- SHUKRAMED — ISIN INE551C01044; EQ row present on 19-Nov and 20-Nov in both variants.
- BRAHMVIRAT — ISIN INE467D01017; EQ row present on 19-Nov and 20-Nov in both variants. BE row is separately present; no BE-to-EQ coercion was performed.
- Dated ISIN is consistent across all four payloads for both symbols.

This upgrades the two target symbols' 19/20-Nov date-aligned symbol+series+ISIN presence from NOT_VERIFIED to VERIFIED_PRESENT. It does not establish full-universe per-session ISIN acceptance or current tradability.

## 5. Interpretation boundary and blockers
- Exact NSE All Reports display labels are known from official NSE circulars, but uploaded files do not carry independently captured report-label receipts or response metadata. Smaller/larger payloads are labelled empirically by row count only; exact All Reports label-to-file provenance remains UNKNOWN.
- Part-89's official-source boundary remains binding: legacy security.txt field-6 value 2 is not transferable to MII CSV field-17 PrtdToTrad. MII PrtdToTrad semantics remain UNKNOWN. Do not infer BSE-exclusive status solely from observed MII value 2.
- MII DelFlg semantics remain UNKNOWN. Raw values are retained; no PASS/FAIL or active/deleted interpretation is applied.
- Presence in a security master is identity/payload evidence, not proof of current tradability, eligibility or PIT active membership.
- Full-universe PIT active/eligible membership remains 0 accepted; full PIT Decision Ledger remains BLOCKED. V11.4 remains BLOCKED / NOT_ADMISSIBLE until explicit MII status/eligibility semantics and full-universe date-aligned acceptance are established.

## 6. Part-91 acceptance
- Four date-by-variant payloads located and decompressed: 4/4 PASS.
- Header/schema and composite-key integrity: 4/4 PASS.
- Duplicate renamed files identified by exact compressed-byte SHA equality: 2/2 duplicate pairs PASS.
- SHUKRAMED and BRAHMVIRAT dated identity presence: all four payloads PASS.
- Exact official report-label provenance: UNKNOWN.
- MII field semantics, PIT membership and V11.4 admissibility: BLOCKED / NOT_ADMISSIBLE.

## 7. Invariants
Research spend INR 0; official/free source files supplied by the user; no synthetic rows, guessed mappings, forward-fill, fabricated timestamps, paid APIs, external contact or guessed download URLs. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 and Engines A–E unchanged. UNKNOWN is neither PASS nor FAIL.

## Next highest-impact step
Produce a bounded raw-field/status crosswalk and a full-universe PIT membership decision specification only where official MII-specific semantics are documented. Keep unresolved values UNKNOWN; do not promote the PIT gate or V11.4.