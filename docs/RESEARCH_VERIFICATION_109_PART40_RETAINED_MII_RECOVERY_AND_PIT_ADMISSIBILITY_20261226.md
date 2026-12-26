# PRECISION-WIRES V11.3 — Research Verification 109, Part-40

Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Mode: HIGH-IMPACT EVIDENCE-FIRST
Scope: Ledger-first continuity; recover and inventory the four already-retained 19/20-Nov-2026 MII payloads; re-assess primary circular and admissibility blockers; no new collection or backtest.

## 1. Mandatory preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
- Branch: main
- HEAD before Part-40: a9f371f4c5060e1d5068e5cbab8a6cc21ca61430
- Master Ledger blob before Part-40: 8657e9990bf18dcfce9b289cd451e79793929211
- Part-39 report blob: 24bf142188e6a7599defcef7693e53d10d77f95a
- Part-39 QA blob: 1de0f2345351a62c19509b20092780331a0c7631
- Part-39 artifacts fetched and read back. Prior PASS work reused, not repeated.

## 2. Four retained MII files — Library recovery
The four existing raw files were found in Library folder /PRECISION-WIRES/Raw NSE/Security Master and materialized for inventory. Materialized byte sizes match Library metadata.

| Session | Variant label in retained Library filename | Bytes | Existing SHA-256 (Part-33; reused) |
|---|---|---:|---|
| 2026-11-19 | Variant-01 | 1,284,829 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 |
| 2026-11-19 | Variant-02 | 1,563,770 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def |
| 2026-11-20 | Variant-01 | 1,284,571 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d |
| 2026-11-20 | Variant-02 | 1,564,844 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d |

- NEW PASS: all four retained raw Library artifacts located and successfully materialized; byte counts match Library metadata (4/4).
- Reused Part-33 PASS: raw SHA-256, gzip integrity, 120-column schema, and internal ISIN anchors. No duplicate hashing, decompression, schema replay, or ISIN replay was performed.
- Important boundary: Variant-01/Variant-02 are retained artifact labels, not independent proof of NSE All Reports population receipt. A file name, byte count, size ordering, row count or inferred content difference cannot substitute for a dated receipt bound to the exact NSE report label.
- Dated official All Reports receipt / source URL / download timestamp / exact population binding remains UNKNOWN 4/4.

## 3. Official source and use-policy review
- Official NSE/MSD/60315 establishes daily website dissemination from 05-Feb-2024, the CM filename pattern NSE_CM_security_ddmmyyyy.csv.gz, and the All Reports route.
- Official NSE/MSD/67344 distinguishes two separate MII populations: NSE Listed securities and NSE Listed and BSE Exclusive securities. These labels do not by themselves bind any retained byte stream to a population.
- Official NSE/MSD/57416 references the circular chain 54422/55276/56654 and compressed MII filename convention.
- Direct primary NSE archive retrieval for MSD55276 and MSD56654 was attempted again; both URLs remain inaccessible through the available retrieval surface. Search results exposed secondary-hosted summaries only; these were not admitted as primary field-value evidence.
- Current NSE Terms of Use (updated 15-Dec-2026) states content ownership and prior-written-permission restrictions for copying/storing/disseminating, and prohibits systematic or automated data collection. No scraping, automated download, endpoint probing, or unapproved external collection was attempted. This research pass does not interpret the terms as legal advice; it records the access/use-policy gate and does not assume permission.
- The project-specific permission gate remains BLOCKED_NOT_ESTABLISHED in the retained MII collection register. No institutional permission/contact route was pursued, consistent with the research constraints.

## 4. Minimum two-ISIN/two-session PIT cohort — reuse only
- INE551C01044 / SHUKRAMED:
  - 19-Nov-2026 PIT BLOCKED.
  - 20-Nov-2026 symbol+series concordance PASS_REUSED only; not PIT admission. CM file lacks ISIN, so no direct CM-to-MII ISIN join.
- INE467D01017 / BRAHMVIRAT:
  - MII EQ versus CM BE remains NOT_EQUIVALENT; no coercion.
- MII PrtdToTrad 0/1/2: UNKNOWN/NOT_ESTABLISHED.
- MII DelFlg Y/N: UNKNOWN.
- Per-file snapshot cutoff/availability: UNKNOWN.
- Four dated population receipts: UNKNOWN 4/4.
- Accepted PIT rows: 0.
- Minimum-cohort PIT / G0: BLOCKED.
- Backtest: NOT_RUN; no approval.

## 5. Part-40 outcome
- NEW PASS: 4/4 retained Library raw files found, materialized, and byte sizes matched Library metadata.
- PASS_REUSED: four raw SHA-256/gzip/schema/internal-ISIN checks from Part-33.
- BLOCKED: primary NSE/MSD/55276 and NSE/MSD/56654 annexure retrieval through available public retrieval surface; permission gate not established; minimum-cohort PIT/G0.
- UNKNOWN: exact dated population receipt 4/4, MII field-value codebooks, per-file cutoff/availability, direct CM-to-MII ISIN join.
- No PASS was inferred from a filename or byte size. UNKNOWN was not promoted to PASS.

## 6. Safeguards
No new NSE download, scraping, automated collection, endpoint probing, external contact, institutional application, raw reprocessing, rehash, workflow dispatch, backtest, production edit, merge or spend. INR 0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR remain unchanged.

Decision: PART40_LEDGER_PREFLIGHT_PASS__FOUR_RETAINED_MII_FILES_FOUND_AND_BYTE_METADATA_MATCH_PASS__PRIOR_RAW_SHA_GZIP_SCHEMA_ISIN_PASS_REUSED__PRIMARY_55276_56654_NOT_RETRIEVED__FOUR_DATED_POPULATION_RECEIPTS_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST
