# Research Verification 106 — Part-32: Remaining Ten NSE Raw Sessions Located & QA
Date: 2026-12-16 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight
- Re-read current Master Continuity Ledger and Part-31 continuity append/report context. Reused the prior 188-distinct-DATE1 audit and Part-31 PASS for 01-Feb-2026 and 08-Nov-2026; did not rerun their file QA or the 200-file artifact replay.
- Searched the dedicated Library folder and Library-wide indexed metadata. The dedicated folder contains only the two Part-31 date ZIPs. A Library-wide recursive listing reached its traversal limit; therefore absence was not inferred from that listing.
- Inspected the Library's existing `06_Library_Files_Index.json` and found `nse-200-session-raw-archive-5.zip` (26,279,303 bytes), materialized that exact Library object and inspected its members. This archive contains the ten previously outstanding daily security Bhavcopy CSVs.
- Work selected: verify only those ten missing dates against the archive's own raw manifest and CSV bytes. No broad collector, Engine A–E, selector or production workflow was run.

## 2. Source archive integrity
- Library file: `nse-200-session-raw-archive-5.zip`; 26,279,303 bytes.
- ZIP SHA-256: `3c15ceb5cd6cb3270515090eb8393d22f8ca609a6032d0d7e128c5b78fb57494`.
- ZIP members: 202; ZIP CRC test: PASS.
- Embedded `qa/raw_archive_manifest.json`: 70,728 bytes; SHA-256 `479e93321433d305aab683ad1e8e6300d71f699634f971035822b031a48daf1b`; status PASS; declares 200 raw files and 200 session labels from 2026-01-21 through 2026-11-13.
- Embedded `raw/sessions.txt`: 2,200 bytes; SHA-256 `985ac640242bfce114ce289c83e35a5cb0c1ee0d2facb75fc85bd63f008a8c71`.
- For each of the ten target CSVs, independently recomputed byte size and SHA-256; both exactly match the corresponding embedded manifest entry (10/10).

## 3. Ten-file CSV validation
All ten CSVs have the expected 15-column schema. Each row's normalized `DATE1` equals its requested target date; no blank cells, no duplicate `SYMBOL+SERIES+DATE1` keys, and no numeric parse failures in the ten numeric market fields. Manifest `date_mismatch_rows=0` and status PASS for all ten.

| Date | Rows | EQ rows | Unique symbols | CSV bytes | SHA-256 |
|---|---:|---:|---:|---:|---|
| 02-Feb-2026 | 3,102 | 2,410 | 3,100 | 352,360 | `bb4f282a5b59034d6c767526fa4717af22eca6203dac8f2e2587c75afa7350bd` |
| 03-Feb-2026 | 3,124 | 2,411 | 3,122 | 357,071 | `9212a0a4ffaee43a49b24b4d6ba3de432c150270715d5cfae7e87003988c6146` |
| 04-Feb-2026 | 3,105 | 2,410 | 3,104 | 353,946 | `beb729e3e9f9c7da7b550586982ca9dca43f2df7d050f6480342a41ebb3f8e30` |
| 05-Feb-2026 | 3,087 | 2,409 | 3,086 | 350,963 | `3e0a4556e27e16fc1144fcfc804ef35f99cae533f891e50cd56a1c97c4adab75` |
| 06-Feb-2026 | 3,070 | 2,409 | 3,069 | 348,962 | `c66ebacf6d5c719b22ed1850fdac9fad395286a77fba7103f44802b70ba56e0c` |
| 09-Feb-2026 | 3,127 | 2,413 | 3,125 | 356,710 | `91934e2cc8a179c884560255740d3324eaa3ead77efeb66cbdea48e713443deb` |
| 10-Feb-2026 | 3,108 | 2,410 | 3,106 | 354,576 | `165a242a7e6eba66a87fb42627527055b0fc39e5eb32cc170c310c51a606e65b` |
| 11-Feb-2026 | 3,093 | 2,412 | 3,091 | 352,518 | `76cc16dc85f34b4c897a4d04126c73c820688ab160f7fbf1c23f149919b61c35` |
| 12-Feb-2026 | 3,101 | 2,411 | 3,099 | 353,112 | `7c76d0aef0b64d81c1e583486ca59d50953502656192032ea6e53d3c9900a0ac` |
| 13-Feb-2026 | 3,088 | 2,410 | 3,088 | 351,817 | `cfea76e512e44d6f61a33bf0f018243289a316c4de7efdf3aa8e3fb247f09642` |

## 4. Session coverage reconciliation
- Part-31 verified the other two previously missing dates: 01-Feb-2026 (Union Budget special session) and 08-Nov-2026 (Diwali Muhurat special session).
- Part-32 verified all ten remaining earlier dates listed above.
- Combined with the previously accepted 188 distinct observed dates, all 12 previously missing expected dates now have original raw security Bhavcopy bytes and exact embedded DATE1 values.
- Coverage inventory: 188 prior observed dates + 12 separately evidenced missing-date files = 200 candidate distinct session dates. No overlapping target date exists between the 12 additions and the 188-date retained window.
- This is a **200-session raw-input availability/QA completion**, not yet a declaration that a newly assembled canonical research panel, its PIT eligible universe, or backtest metrics have passed. The old archive's 200 requested-date/188 DATE1 defect remains preserved and must not be relabelled as fixed in place. Build a separate corrected research-only panel from the 188 accepted files plus the 12 new files, then run a one-to-one date-spine and security-level reconciliation before promoting its acceptance.

## 5. Provenance boundary
- The ZIP, embedded manifest and individual CSV bytes were independently hashed and internally cross-checked. The manifest is a retained archive manifest, not an independent NSE signature.
- The exact original NSE download receipt/URL and publication timestamps for these ten files were not present in the material inspected in Part-32. Source authenticity/terms provenance remains UNKNOWN pending the original receipt or other admissible official provenance evidence.
- No new NSE endpoint was contacted or probed; no automated NSE collection, paid API or external contact was used.

## 6. Acceptance matrix
| Gate | Status |
|---|---|
| Library source archive located | PASS |
| ZIP SHA-256 / CRC | PASS |
| Embedded 200-file manifest and sessions list integrity | PASS |
| Ten target CSVs present | PASS |
| Ten CSV SHA-256 == embedded manifest | PASS (10/10) |
| Ten CSV schema/date/row QA | PASS (10/10) |
| 12/12 previously missing expected raw files available | PASS |
| Candidate date coverage = 200 distinct dates | PASS (evidence inventory) |
| Corrected 200-session canonical panel build/reconciliation | NOT YET RUN |
| Per-file NSE receipt/publication provenance | UNKNOWN |
| PIT eligible-universe and backtest acceptance | NOT ACCEPTED |

## Decision
`PART32_ALL_12_MISSING_SESSION_FILES_FOUND_AND_INDIVIDUALLY_QA_PASS__CORRECTED_PANEL_BUILD_NEXT`

Constraints: ₹0; free official sources only; no synthetic rows, forward-fill, date relabeling, guessed mappings, paid API, external contact, selector/ranking/CORE-672/Engine A–E/production changes.
