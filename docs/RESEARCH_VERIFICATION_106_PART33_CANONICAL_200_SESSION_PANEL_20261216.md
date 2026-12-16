# PRECISION-WIRES Research Verification 106 — Part-33
Date: 2026-12-16 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight
- Re-read Part-31 and Part-32 reports, their QA registries, the current Master Continuity Ledger and the accepted Run 45027842316 / Artifact 14757294944 provenance.
- Reused the accepted archive's 188 distinct, filename/DATE1-aligned sessions and the prior PASS evidence; the 12 duplicate holiday-fallback files were excluded rather than replayed or relabelled.
- Reused Part-32's ten individually QA-passed February CSVs and Part-31's two special-session CSVs. No Engine A–E, selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, collector or production workflow was run or changed.

## 2. Controlled 200-session construction
- 188 prior valid distinct sessions reused from the accepted 200-request acquisition archive.
- 10 additional February sessions: 02–06 and 09–13 February 2026, individually QA PASS in Part-32.
- 2 special sessions: 01-Feb-2026 Union Budget session and 08-Nov-2026 Diwali Muhurat session, individually QA PASS in Part-31.
- Result: 200 unique DATE1 sessions, 2026-02-01 through 2026-11-20, with exactly one source file per date and no overlap among the 12 additions and the retained 188 dates.

## 3. Exclusion rule for the old archive's 12 duplicate fallback files
The accepted archive had 200 requested URLs but only 188 distinct embedded DATE1 values. The following 12 requested-date files contained the prior session's DATE1 and therefore duplicated an existing session; they were excluded. No date was relabelled:

| Requested filename date | Actual embedded DATE1 |
|---|---|
| 2026-03-03 | 2026-03-02 |
| 2026-03-26 | 2026-03-25 |
| 2026-03-31 | 2026-03-30 |
| 2026-04-03 | 2026-04-02 |
| 2026-04-14 | 2026-04-13 |
| 2026-05-01 | 2026-04-30 |
| 2026-05-28 | 2026-05-27 |
| 2026-06-26 | 2026-06-25 |
| 2026-09-14 | 2026-09-11 |
| 2026-10-02 | 2026-10-01 |
| 2026-10-20 | 2026-10-19 |
| 2026-11-10 | 2026-11-09 |

## 4. Research-only outputs and QA
- All-series panel: `PRECISION_WIRES_RESEARCH_ONLY_CANONICAL_200_SESSION_ALL_SERIES_20261216.csv`; 65,931,430 bytes; SHA-256 `5d5e076cb26ac64a63ec79603f8130ae1aabcac3406b43bbb03bfa686ed90523`; 663,106 rows; 3,915 symbols.
- EQ-only panel: `PRECISION_WIRES_RESEARCH_ONLY_CANONICAL_200_SESSION_EQ_20261216.csv`; 51,130,989 bytes; SHA-256 `3346bda8a9cd8c937a6ebc94c16419a018fa4615fc1dfdbde411c0d04bfa641d`; 502,866 rows; 3,001 symbols.
- Session/date QA: 200/200 unique dates; row DATE1 agrees with selected session file; one source file per date.
- Cross-session duplicate `SYMBOL+SERIES+DATE1` keys: 0 (all-series); duplicate `SYMBOL+DATE1` keys: 0 (EQ-only); duplicate full rows: 0 (EQ-only).
- EQ numeric fields: no numeric parse failures. One literal `-` marker each in DELIV_QTY and DELIV_PER is preserved as a source marker, not coerced to zero.
- SHA-256 manifest: `PRECISION_WIRES_RESEARCH_ONLY_CANONICAL_200_SESSION_SHA256_MANIFEST_20261216.json`; SHA-256 `ad31c8b18cb3261211e0a7809e558d57159fbae5a68f4eb5746e05a963e1723d`; 200 session entries.

## 5. Provenance and acceptance boundary
- 188 prior sessions: source URLs, retrieval timestamps and per-file hashes reused from the accepted acquisition manifest; provenance was VERIFIED_AT_ACQUISITION.
- 10 February files: exact file hashes and embedded manifest entries match Part-32 QA; original per-file NSE receipt/URL/publication timestamp remains UNKNOWN.
- 2 special-session files: exact CSV hashes match Part-31 report-bundle evidence; original NSE receipt/URL/publication timestamp remains UNKNOWN.
- Therefore the panel is accepted only as a **RESEARCH_ONLY structurally reconciled 200-session candidate**. PIT eligible-universe acceptance, cost-aware backtest, V11.4 selector validation and production integration remain NOT ACCEPTED / NOT AUTHORIZED.

## 6. Invariants
₹0 spend; no synthetic rows, forward-fill, guessed mappings, date relabelling, paid APIs, external contact, production changes, Engine A–E changes, selector changes, RANKING_SCORE changes or CORE-672 changes.

## Decision
`PART33_RESEARCH_ONLY_200_SESSION_PANEL_BUILT_AND_STRUCTURALLY_QA_PASS__SOURCE_PROVENANCE_LIMITS_RETAINED__PIT_AND_BACKTEST_NOT_ACCEPTED`