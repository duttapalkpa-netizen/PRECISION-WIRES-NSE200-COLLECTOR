# PRECISION-WIRES V11.3 — Research Verification 109 / Part-54
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — retained MII raw-byte integrity and minimum EQ cohort discrepancy
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | no new NSE acquisition | no backtest

## 1. Mandatory preflight
- Master Continuity Ledger fetched first from main; pre-Part-54 blob SHA-1: d8f29a5505a348e7ef9c19c4871dceb79739565e.
- Part-53 report read-back blob: 56ec0cd9b109bef10a4a899b6cb17a05fd28d482.
- Part-53 QA read-back blob: 50100be96c3fb7ad0ffe5b6545a36113a2ce6e44.
- Part-53 official NSE rename-event PASS reused; no duplicate circular search.
- Library search/list located four user-provided, dated MII payloads. Raw bytes were materialized from those exact Library files and audited locally. No NSE endpoint access/download was attempted.

## 2. Four retained payloads — newly computed integrity and structure
All four raw files were SHA-256 hashed from their retained bytes, gzip-decompressed, parsed as UTF-8 CSV, and checked for 120 columns, nonblank TckrSymb/SctySrs/ISIN, and duplicate (TckrSymb,SctySrs,ISIN) keys.

| Dated report label | Bytes | Raw gzip SHA-256 | Decompressed bytes | CSV SHA-256 | Rows × columns | Duplicate composite keys |
|---|---:|---|---:|---|---:|---:|
| NSE Listed, 2026-11-19 | 1,284,829 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 | 11,546,979 | 6477fd0b966f774dfb1bea5651e18c1e81d68de033d96ccd3d976c5965311b73 | 38,487 × 120 | 0 |
| NSE Listed, 2026-11-20 | 1,284,571 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d | 11,549,320 | 7dd299bdae87d1f924dc6738f7ab9f545db364097cf65960c03eea5e7a350946 | 38,495 × 120 | 0 |
| NSE Listed + BSE Exclusive, 2026-11-19 | 1,563,770 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def | 14,284,799 | 1083d8a4ab0267395e02c6caf87fa676477c681b1819bf9a6791db678cf7eb3e | 48,144 × 120 | 0 |
| NSE Listed + BSE Exclusive, 2026-11-20 | 1,564,844 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d | 14,287,461 | 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad | 48,153 × 120 | 0 |

Results: 4/4 gzip integrity PASS; 4/4 120-column schema PASS; 4/4 composite-key uniqueness PASS; 4/4 required identity fields nonblank. These are hashes of the exact retained user-provided files, not proof of NSE origin or official publication.

## 3. Minimum cohort — SHUKRAMED / INE551C01044 / EQ
- The exact EQ row is present in all four retained payloads: FinInstrmId=764537, TckrSymb=SHUKRAMED, SctySrs=EQ, ISIN=INE551C01044.
- Raw field values are identical across all four: PrtdToTrad=0, SctyStsNrmlMkt=6, ElgbltyNrmlMkt=1, DelFlg=N. No undocumented interpretation of these code values is made.
- This is a newly verified retained-content PASS: four payloads contain the same SHUKRAMED/EQ/ISIN row.
- Critical date conflict is now byte-backed: both 19-Nov payloads contain SHUKRAMED/EQ/INE551C01044, while official NSE Circular NSE/CML/77446 states the rename becomes effective 20-Nov-2026. This does not alter the official effective date. It proves only what the retained files contain; without contemporaneous NSE response/receipt, exact report-row variant binding and cutoff, it cannot establish 19-Nov PIT membership.
- 20-Nov row presence is also identity/security-master content only; it is not, by itself, a dated active/eligible membership certificate.
- The 19-Nov CM daily security/Bhavcopy crosswalk has no SHUKRAMED row; absence from that trading file is not evidence of delisting and does not resolve the MII discrepancy.

## 4. Acceptance states
| Gate | Part-54 result |
|---|---|
| Four retained payload raw-byte SHA-256 | PASS — newly computed |
| Four gzip integrity checks | PASS — newly computed |
| Four CSV 120-column schema checks | PASS — newly computed |
| Four composite-key uniqueness checks | PASS — newly computed |
| SHUKRAMED/EQ/ISIN row in all four retained payloads | PASS — retained-content only |
| Official NSE origin / contemporaneous per-file receipt | UNKNOWN 4/4 |
| Official report variant + population + cutoff binding | UNKNOWN 4/4 |
| 19-Nov pre-effective-date content discrepancy | VERIFIED CONTENT; cause UNKNOWN |
| Dated active/eligible PIT membership | BLOCKED |
| Full historical per-session ISIN continuity | UNKNOWN |
| Accepted PIT rows | 0 |
| G0 | BLOCKED |
| Backtest | NOT_RUN_NO_AUTHORIZATION |

The four payloads were user-provided Library files. The official NSE source checkpoint establishes that two distinct report labels exist, but does not bind these specific bytes to contemporaneous NSE report rows. Do not call the files officially authenticated.

## 5. Controls and invariants
- No new NSE/BSE download, scraping, endpoint probing, permission/contact route, workflow dispatch, simulation, backtest, or spend.
- ₹0. Backtest NOT_RUN_NO_AUTHORIZATION.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## Decision
PART54_FOUR_RETAINED_MII_PAYLOADS_RAW_SHA_GZIP_SCHEMA_PASS__SHUKRAMED_EQ_ISIN_CONTENT_PASS_4_OF_4__19NOV_PRE_EFFECTIVE_DATE_CONTENT_CONFLICT_VERIFIED__OFFICIAL_RECEIPTS_AND_VARIANT_CUTOFF_UNKNOWN_4_OF_4__DATED_PIT_BLOCKED__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST
