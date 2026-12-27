# PRECISION-WIRES V11.3 — Research Verification 109 / Part-72
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — minimum-cohort official identity / MII / Bhavcopy / PIT reconciliation
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | no endpoint access | no backtest

## 1. Mandatory continuity preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
- Working branch: research/part109-70-protected-entrypoint-inventory-20261227
- Master Continuity Ledger fetched first; Part-71 final blob: fdd460897f0800f2e4fd161ca8ec28cf68f3c2ee (6,959 lines).
- Part-71 report read-back blob: 977949b069bf2aab3a97f891b5937c14e62c0940.
- Part-71 QA read-back blob: 0636d4d99d27f38428e16d14b93bc072ce3017dc.
- Part-71 known workflow/entrypoint inventory PASS reused; no duplicate inventory or code-search work.
- Part-53 official rename identity PASS, Part-54/57 MII content/integrity PASS, Part-63 schema PASS, Part-64/65 PIT/G0 BLOCKED findings, and Part-71 gate findings are reused, not rerun.

## 2. Smallest cohort and official identity bridge
Candidate: SHUKRAPHAR → SHUKRAMED / ISIN INE551C01044 / series EQ.
- Official NSE Listing Circular NSE/CML/77446, Circular Ref. 2061/2026, dated 16-Nov-2026: old symbol SHUKRAPHAR changes to SHUKRAMED effective 20-Nov-2026. Official URL: https://nsearchives.nseindia.com/content/circulars/CML77446.pdf
- NSE-hosted issuer disclosure dated 16-Nov-2026 confirms ISIN INE551C01044, old/new symbols, NSE approval reference NSE/LIST/418 and effective date 20-Nov-2026. Official URL: https://nsearchives.nseindia.com/corporate/SHUKRA_16112026190531_Reg_30_change_of_name_shukra_sw.pdf
- NSE Press Release No. 1 dated 12-Aug-2026 confirms initial listing effective 14-Aug-2026 as SHUKRAPHAR / INE551C01044 / EQ. Official URL: https://nsearchives.nseindia.com/web/pressrelease/2026-08/PR_LIST_12082026_20260812181801.pdf
- Reused Part-53 PASS: event-level official symbol/ISIN bridge and effective date. The original PDF binary byte counts and SHA-256 were not obtained in Part-53; they remain NOT_COMPUTED. No digest is invented.

## 3. Four retained MII payload integrity anchors (reused)
Part-64 records these four retained user-supplied payload hashes and byte counts; Part-54/57 records prior gzip/schema/unique-key and content checks:
| Date | Payload label | Bytes | SHA-256 |
|---|---|---:|---|
| 2026-11-19 | V01 | 1,284,829 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 |
| 2026-11-19 | V02 | 1,563,770 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def |
| 2026-11-20 | V01 | 1,284,571 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d |
| 2026-11-20 | V02 | 1,564,844 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d |
- Reused integrity result: all four retained payloads passed byte-count/SHA-256, gzip, schema and unique-key checks.
- Reused content result: SHUKRAMED / EQ / INE551C01044 was observed in all four retained payloads; retained PrtdToTrad=0 is content-only evidence.
- Do NOT map V01/V02 to the two NSE population labels. No contemporaneous per-file receipt/response establishes which retained payload is “NSE Listed securities” versus “NSE Listed and BSE Exclusive securities”.
- Official NSE circular NSE/MSD/60315 establishes daily MII dissemination and filename convention. NSE/MSD/67344 establishes two distinct CM MII populations sharing a date-based basename and the BSE-exclusive PrtdToTrad=2 / invocation semantics. These circulars do not identify the variant or snapshot cutoff for any of the four retained payloads.

## 4. Legacy daily security-file evidence — not a UDiFF substitute
Reused Part-94 / canonical 200-session manifest evidence:
| Date | Legacy file | Bytes | SHA-256 | Embedded DATE1 |
|---|---|---:|---|---|
| 2026-11-19 | sec_bhavdata_full_19112026.csv | 401,960 | b56c51aed13becb823543dafb6aa3d4b2bc7f0f67d7bec9dd38b95bdeb5201b4 | 2026-11-19 |
| 2026-11-20 | sec_bhavdata_full_20112026.csv | 405,548 | ec8f1f246ad97ec2b4b57fd06a81084257d45c82b51af5072edbf586a9faaaa3 | 2026-11-20 |
- The accepted manifest records these under run398_raw_session_archive.zip; archive SHA-256 212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898. It states NSE source URL and retrieval timestamp are retained in acquisition_manifest.json; those exact receipt fields were not independently re-read in this Part.
- Library's parsed Security_File_2026-11-19.csv and Security_File_2026-11-20.csv were checked for exact SHUKRAPHAR and SHUKRAMED text; no matching row was returned by exact file search.
- These are legacy sec_bhavdata_full security files, not the date-specific CM UDiFF Common Bhavcopy Final ZIP required by the current UDiFF evidence contract. They do not establish the target's UDiFF row, ISIN, or activity. No substitution is allowed.
- Exact date-specific CM UDiFF payload, contemporaneous receipt, bytes, SHA-256, ZIP integrity, actual header/TradDt/BizDt, and SHUKRAMED / INE551C01044 / EQ row remain UNKNOWN / NOT_FOUND_IN_RETAINED_SEARCH. No NSE endpoint was probed and no download attempted.

## 5. Minimum-cohort acceptance matrix
| Evidence gate | Result | Reason |
|---|---|---|
| Official old→new symbol event | PASS_REUSED_PART53 | NSE listing circular |
| Official ISIN bridge / initial EQ listing | PASS_REUSED_PART53 | NSE issuer disclosure + listing press release |
| Four retained MII raw byte/SHA/gzip/schema/keys | PASS_REUSED_PART54/57/64 | Integrity only; user-supplied retained bytes |
| SHUKRAMED/EQ/ISIN in four retained MII payload contents | PASS_REUSED_PART57 | Content only; not official origin or dated PIT |
| PrtdToTrad=0 in retained rows | PASS_REUSED_PART57 | Not marked BSE-exclusive value 2; does not prove active membership or trade |
| MII population variant receipt | UNKNOWN 4/4 | No contemporaneous per-file receipt |
| MII snapshot cutoff/availability | UNKNOWN | No per-file cutoff evidence |
| 19-Nov pre-effective new-symbol content | CONFLICT_UNRESOLVED | MII content appears before official 20-Nov effective date |
| 20-Nov active/eligible PIT membership | BLOCKED | MII row alone and unknown cutoff/variant are insufficient |
| 19/20-Nov CM UDiFF Bhavcopy raw row | UNKNOWN | Exact dated payload/receipt not located |
| Same-session traded activity for cohort | UNKNOWN | Legacy file search is not accepted as UDiFF proof; no target row found there |
| Historical per-session ISIN continuity | BLOCKED / UNKNOWN | No date-aligned PIT series |
| Accepted PIT membership rows | 0 | No relaxation of admission gate |
| G0 permission | BLOCKED | No issuer-authenticated project-specific permission instrument / approval provenance |
| Backtest | NOT RUN — NO AUTHORIZATION | Separate backtest permission absent |

## 6. High-impact blocker disposition
- G0 is still the controlling legal/permission blocker. No issuer instrument, scope, effective/expiry dates, approved retrieval mode, storage/retention, processing or output/sharing conditions are evidenced. Do not retrieve, copy, retain or process new NSE data.
- Technical blockers reused from Part-71: direct local guards absent in collector/security_master.py, collector/live_1m.py and the NSE subpaths of collector/context_data.py; operation allow-list enforcement absent; separate backtest gate absent. No code change or tests were authorized in this part.
- The next permissible step is evidence-only: obtain an issuer-authenticated permission instrument through a user-authorized route, and locate pre-existing contemporaneous receipts/variant/cutoff records plus retained UDiFF payloads if lawfully available. No external contact is made by this research.
- After separate explicit code-change authorization naming files and offline tests, implement fail-closed direct guards and an operation allow-list; do not run tests or dispatch workflows before that authorization. Data use remains blocked until G0 is independently verified.

## 7. Execution and invariants
- No NSE/BSE endpoint probe, download, scraping, external contact/submission, subscription, workflow dispatch, runtime test, simulation, backtest, source-code edit, production edit, merge or spend.
- Cost ₹0. Backtest NOT_RUN_NO_AUTHORIZATION.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged.
- No synthetic rows, symbol-only joins, guessed MII variants/cutoffs, fabricated timestamps, forward-fill or look-ahead. UNKNOWN is neither PASS nor FAIL.

## Decision
PART72_OFFICIAL_RENAME_ISIN_BRIDGE_PASS_REUSED__FOUR_RETAINED_MII_INTEGRITY_PASS_REUSED__LEGACY_BHAVCOPY_DATE_SHA_PASS_REUSED_NOT_UDIFF__MII_VARIANT_CUTOFF_UNKNOWN__PRE_EFFECTIVE_MII_CONFLICT_UNRESOLVED__UDIFF_ROW_UNKNOWN__PIT_BLOCKED_ACCEPTED_0__G0_BLOCKED__NO_DOWNLOAD_NO_TEST_NO_BACKTEST_NO_SPEND
