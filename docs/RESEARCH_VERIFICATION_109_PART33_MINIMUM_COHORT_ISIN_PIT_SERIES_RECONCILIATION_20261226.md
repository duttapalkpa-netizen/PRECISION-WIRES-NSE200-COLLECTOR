# PRECISION-WIRES V11.3 — Research Verification 109, Part-33
**Date:** 26-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 — minimum two-ISIN/two-session identity and PIT evidence gate
**Scope:** Read-only analysis of four already-retained MII payloads and two already-retained NSE CM Security/Bhavcopy files for SHUKRAMED/SHUKRAPHAR and BRAHMVIRAT. No new NSE download, scraping, endpoint probing, external contact, backtest, workflow dispatch, production edit, or spend.

## 1. Mandatory continuity preflight
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; branch `main`.
- Pre-Part-33 HEAD: `568afd1586827c15d6c33328984de4bdc3249b99`.
- Master Continuity Ledger blob SHA-1 read-back: `6c9ff7b8d7bae3b9b61042f36043edc234ed9671`.
- Part-32 report and QA re-read. Prior PASS work (four MII raw-byte SHA/gzip/schema/key/ISIN checks, structural population signature, official daily dissemination route, symbol effective dates) reused; no repeated full-file integrity test.
- Existing retained raw files only were materialized for bounded two-symbol row-level comparison.

## 2. Source bytes and integrity anchors
The following hashes/byte counts were independently checked against the already-retained Library objects in this bounded run; no new download was performed.

| Existing file | Bytes | SHA-256 | Result |
|---|---:|---|---|
| MII 2026-11-19 Variant-01 | 1,284,829 | `75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136` | PASS |
| MII 2026-11-19 Variant-02 | 1,563,770 | `d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def` | PASS |
| MII 2026-11-20 Variant-01 | 1,284,571 | `1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d` | PASS |
| MII 2026-11-20 Variant-02 | 1,564,844 | `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d` | PASS |
| CM Security/Bhavcopy 2026-11-19 | 401,960 | `b56c51aed13becb823543dafb6aa3d4b2bc7f0f67d7bec9dd38b95bdeb5201b4` | PASS |
| CM Security/Bhavcopy 2026-11-20 | 405,548 | `ec8f1f246ad97ec2b4b57fd06a81084257d45c82b51af5072edbf586a9faaaa3` | PASS |

All four MII gzip payloads parsed as 120-column CSV. The two CM files parsed with the retained 15-column security-bhavcopy schema. These are file-integrity/structure findings only; they do not establish contemporaneous MII receipt or publication cutoff.

## 3. Minimum cohort: direct row observations
The cohort is limited to two ISIN anchors and two sessions. MII rows are keyed by `TckrSymb + SctySrs + ISIN`; the CM Security/Bhavcopy file has no ISIN column, so a direct cross-family ISIN join cannot be claimed.

| Session | ISIN anchor | MII observation | CM file observation | Cross-file result |
|---|---|---|---|---|
| 2026-11-19 | INE551C01044 | SHUKRAMED / EQ; PrtdToTrad=0; DelFlg=N | SHUKRAPHAR / EQ | Symbol disagreement; future-effective MII symbol observed; PIT blocked |
| 2026-11-20 | INE551C01044 | SHUKRAMED / EQ; PrtdToTrad=0; DelFlg=N | SHUKRAMED / EQ | Symbol+series concordance; CM has no ISIN, and MII receipt/cutoff unknown |
| 2026-11-19 | INE467D01017 | BRAHMVIRAT / EQ; PrtdToTrad=1; DelFlg=N | BRAHMVIRAT / BE | Series disagreement; no EQ/BE coercion |
| 2026-11-20 | INE467D01017 | BRAHMVIRAT / EQ; PrtdToTrad=1; DelFlg=N | BRAHMVIRAT / BE | Series disagreement; no EQ/BE coercion |

The MII files contain the same two ISIN anchors in both retained daily snapshots. That establishes repeated identity anchors inside the retained MII payloads, not their historical PIT admissibility or direct linkage to CM rows.

## 4. Official NSE rule reconciliation
1. NSE Circular NSE/MSD/60315 (19-Jan-2024) establishes daily website dissemination of the CM MII security file, the date-based filename pattern `NSE_CM_security_ddmmyyyy.csv.gz`, and the All Reports route. It does not establish a historical receipt or timestamp for any of the four retained objects: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
2. NSE Circular NSE/MSD/67344 distinguishes NSE-only and NSE+BSE-exclusive MII report populations and defines the MII `PrtdToTrad=2` BSE-listed marker. It does not define MII `PrtdToTrad=0/1` or `DelFlg=Y/N` semantics in the inspected provisions: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
3. NSE Legend of Series states fully paid equity shares use EQ for rolling settlement and BE/BZ for Trade-for-Trade. Therefore EQ and BE are distinct trading series; this is not evidence that one series can be substituted for the other: https://betanseapi.nseindia.com/static/market-data/legend-of-series
4. NSE Circular NSE/CML/77472 (Circular 2075/2026) confirms VIRAT → BRAHMVIRAT effective 19-Nov-2026 and Permitted-to-Trade category. It does not map the MII EQ row to CM BE: https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
5. NSE Circular NSE/CML/77446 (Circular 2061/2026) confirms SHUKRAPHAR → SHUKRAMED effective 20-Nov-2026; issuer disclosure identifies ISIN INE551C01044. The 19-Nov MII SHUKRAMED row precedes that effective date and cannot be backdated into the 19-Nov CM symbol: https://nsearchives.nseindia.com/content/circulars/CML77446.pdf

## 5. Gate decisions
- Six retained raw objects' byte counts and SHA-256: PASS.
- MII 120-column and CM 15-column parse/schema checks: PASS.
- Two ISIN anchors present in all four MII payloads: PASS (MII-internal identity only).
- SHUKRAMED 20-Nov symbol+series concordance: PASS (no cross-family ISIN join).
- SHUKRAMED 19-Nov PIT symbol admissibility: BLOCKED (effective date 20-Nov; MII snapshot cutoff unknown).
- BRAHMVIRAT EQ-vs-BE equivalence: NOT_EQUIVALENT under NSE series legend; cross-family row reconciliation BLOCKED.
- Direct CM-to-MII ISIN join: UNKNOWN (CM file contains no ISIN field).
- Historical per-file MII receipt/population label and snapshot availability timestamp: UNKNOWN 4/4.
- MII PrtdToTrad 0/1 semantics: UNKNOWN; MII DelFlg Y/N semantics: UNKNOWN.
- Minimum-cohort historical PIT admission: BLOCKED; accepted PIT rows: 0; historical per-session ISIN continuity accepted: 0; G0: BLOCKED_NOT_ESTABLISHED.
- Backtest: NOT_RUN (no approval received).

## 6. Safeguards and invariants
No new NSE collection, scraping, endpoint probing, external contact, paid data, backtest, workflow dispatch, production edit, or spend. ₹0. Only existing retained files and public official NSE documentation were used. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR remain unchanged. UNKNOWN is not PASS.

**Decision:** PART33_TWO_ISIN_TWO_SESSION_RAW_HASH_AND_SCHEMA_PASS__MII_INTERNAL_ISIN_ANCHORS_PASS__SHUKRAMED_20NOV_SYMBOL_SERIES_CONCORDANCE_PASS_BUT_DIRECT_ISIN_JOIN_UNKNOWN__SHUKRAMED_19NOV_PIT_BLOCKED__BRAHMVIRAT_EQ_BE_NOT_EQUIVALENT__MII_RECEIPT_CUTOFF_AND_FIELD_SEMANTICS_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST.
