# PRECISION-WIRES V11.3 — Research Verification 107, Part-82
**Date:** 22-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — close exact raw-session byte gaps  
**Decision:** `PART82_TWO_RAW_MEMBERS_BYTE_SHA_DATE1_PASS__CANONICAL_RAW_MEMBER_GATE_200_OF_200__SOURCE_PROVENANCE_AND_V114_ADMISSION_STILL_BLOCKED`

## 1. Mandatory continuity preflight
- Re-read the current GitHub Master Continuity Ledger (pre-Part-82 blob SHA: `8cb9968ee1d7052e5a8c3bf97bb45d19b2222832`), Parts 78–80 reports/QA, Part-94 recovery report/manifest/QA and canonical 200-session manifest/QA.
- Reused prior PASS evidence; no rehash of the 198 accepted files, no duplicate Engine A–E / CORE-672 work, no repeat NSE endpoint calls and no workflow dispatch.
- Part-80 still records no test-only authorization for new production-fold/PF07–PF12 or label-v2 test execution. No code/tests were run in Part-82.

## 2. Newly located Library files and exact raw-byte verification
Both files were located by exact name in the Library and their original CSV bytes were materialized for independent checks.

| Session | Exact file | Bytes | SHA-256 | DATE1 | Result |
|---|---|---:|---|---|---|
| 2026-02-01 | `NSE_Security_Bhavcopy_Full_2026-02-01.csv` | 349,303 | `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247` | 01-Feb-2026 | PASS |
| 2026-11-08 | `NSE_Security_Bhavcopy_Full_2026-11-08.csv` | 387,893 | `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8` | 08-Nov-2026 | PASS |

Additional structure checks:
- 2026-02-01: 3,079 data rows, 15 columns; one distinct DATE1 value exactly matching the manifest date.
- 2026-11-08: 3,474 data rows, 15 columns; one distinct DATE1 value exactly matching the manifest date.
- Both actual byte counts and SHA-256 values exactly match the canonical manifest's expected values.

## 3. Consolidated decision
- Prior accepted members: 198/198 evidence reused without repeating their hashes.
- Newly verified members: 2/2 exact byte count + SHA-256 + DATE1 PASS.
- Canonical expected raw members: **200/200 verified**; accepted mismatches: 0.
- This closes the two raw-member byte gaps recorded in Parts 74–81.

## 4. Provenance and downstream gates — explicitly not promoted
The two newly found files are user-supplied Library CSVs. Their original NSE receipt, retrieval URL and publication timestamp remain UNKNOWN. Raw-byte integrity PASS is not equivalent to original-NSE acquisition-provenance PASS.

This Part does not certify PIT membership, per-session ISIN continuity, MII semantics, the canonical rebuilt exchange-session panel, exact exchange-wide T+1/T+3/T+5 labels, matured outcome masks, or V11.4 predictive performance. The existing per-symbol shift(-1) + partial rolling-window label defect remains; H+3 DATA_CONTAMINATED remains 24 observations against the minimum 50. V11.4 remains BLOCKED / NOT_ADMISSIBLE. V11.3 cost-aware replay remains UNKNOWN / NOT_AUTHORIZED / NOT_RUN.

## 5. Next highest-impact work
1. Reconcile these two exact members into the research-only canonical panel and independently validate the complete 200-session exchange spine, PIT universe, ISIN continuity and source-vintage.
2. Obtain explicit test-only authorization before new exact-session label or production-fold/PF07–PF12 test execution; reuse existing helper/calendar tests.
3. Only after all admission gates pass, perform leakage-safe matured walk-forward evaluation for +2%, +5%, +10%, +15%, +20% at H+1/H+3/H+5, reporting precision, recall, false positives, missed winners, sample sizes and confidence limits.

## 6. Invariants
₹0; free official sources only; no synthetic rows, substitutions, date relabeling, guessed mappings, forward-fill, fabricated timestamps, paid API, external contact, production integration or workflow dispatch. Production selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and CORE-672 unchanged. UNKNOWN is neither PASS nor FAIL.
