# PRECISION-WIRES Research Verification 107 — Part-74
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — resolve the actual missing evidence dependency, not repeat failed NSE routes
Decision: PART74_SOURCE_ARCHIVE_DEPENDENCY_PINNED__ORIGINAL_BUNDLE_BYTES_NOT_AVAILABLE_IN_SEARCHED_LIBRARY_RESULTS__198_OF_200_BLOCKED

## 1. Mandatory continuity and duplicate-work audit
- Re-read current Master Continuity Ledger through Part-73; pre-Part-74 ledger blob SHA: 5e6fce49456d919748d9e3640c893a6c7e00e3dd.
- Re-read Part-73/72 reports.
- Searched Library for the exact unresolved filenames, source archive names, Part-94 recovery manifest/QA and canonical 200-session manifest. Reused existing Part-94 evidence; did not rebuild/re-hash the 198 accepted raw sessions or rerun any Engine A–E / CORE-672 / selector work.
- Exact canonical manifest and Part-94 recovery manifest identify the missing bytes as members of two specific user-supplied source ZIPs. This is a more direct dependency than another public NSE URL retry.

## 2. New high-impact dependency finding
The two canonical unresolved CSVs were previously individually QA-passed from user-supplied report bundles, but the original NSE receipt/URL/publication timestamp is UNKNOWN:
1. 2026-02-01: expected member `sec_bhavdata_full_01022026.csv`; expected source bundle `Reports-Archives-Multiple-01022026.zip`; expected ZIP SHA-256 `f2c56354374feb02ee1c0d4244f4eae46f05da377e485d0511aa140e36b515ac`; member expected 349,303 bytes; member SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`.
2. 2026-11-08: expected member `sec_bhavdata_full_08112026.csv`; expected source bundle `Reports-Archives-Multiple-08112026.zip`; expected ZIP SHA-256 `d42e556338b128885046a2fec04558e4520e936fb59a9f8e46ecee1207584d2e`; member expected 387,893 bytes; member SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`.
- These source ZIP hashes are already pinned in the canonical manifest. The current semantic Library search did not surface either exact ZIP as a retrievable archive result; the returned results were the manifests/reports and Library index metadata. A recursive Library listing attempt did not complete, so this part does NOT claim the ZIPs are absent from the entire Library.
- No archive bytes were materialized and no new member bytes/DATE1 were verified. No source authenticity claim is upgraded.

## 3. Why previous route retries cannot close this
- Part-70/71/72 tested direct archive and exact All Reports API paths without receiving readable response bodies.
- Part-73 tested current .in hostname and clarified member Extranet DAT is a different product.
- Part-74 therefore does not repeat those same blocked requests. The immediate evidence dependency is the exact original user-supplied ZIP bundles whose expected ZIP hashes are already known.
- If either ZIP is recovered, first verify whole ZIP SHA-256 against the pinned expected archive digest, test ZIP CRC, extract only the exact canonical member, then verify member byte count, SHA-256 and embedded DATE1. If ZIP hash differs, quarantine as unaccepted and investigate; do not accept by filename alone.

## 4. Gate status
- Canonical raw sessions: 200
- Existing verified raw member byte + SHA-256 + DATE1: 198
- New exact members recovered in Part-74: 0
- Remaining UNKNOWN: 2
- Accepted mismatches: 0
- Full raw integrity: NOT PASS / BLOCKED (198/200).
- Historical PIT membership, ISIN continuity, MII semantics and V11.4 selector validation remain separate open gates.

## 5. Invariants
No synthetic rows, date relabelling, guessed mapping, forward-fill, filtered mirror, alternate-format substitution, backtest, workflow dispatch, production/selector/ranking/threshold change, Engine A–E / CORE-672 rebuild, external contact, paid source or spend. ₹0. UNKNOWN remains neither PASS nor FAIL.

## 6. Next exact action
Recover the two exact original ZIPs by their names and pinned ZIP SHA-256 values from the Library or user-provided source. Do not ask for unrelated files or repeat broad archive research. If either exact ZIP is available, verify archive digest and the exact member; otherwise request only the missing ZIP(s) from the user. Preserve 198/200 BLOCKED until both exact members pass.
