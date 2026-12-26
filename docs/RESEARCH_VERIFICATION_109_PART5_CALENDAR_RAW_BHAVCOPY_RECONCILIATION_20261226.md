# PRECISION-WIRES V11.3 — Research Verification 109, Part-5
Date: 26-Dec-2026
Branch: `research/part109-3-explicit-session-spine-fix-20261226`
Priority: 100/100 — explicit session calendar × canonical raw Security Bhavcopy reconciliation
Decision: `PART109_5_CALENDAR_MANIFEST_DATESET_MATCH_200_OF_200__RAW_BHAVCOPY_BYTES_SHA256_DATE1_200_OF_200__12_SOURCE_RECEIPTS_UNKNOWN__PIT_ISIN_BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight
- Re-read the current GitHub Master Continuity Ledger and Part-109/4 report; reused prior PASS artifacts and did not repeat the Part-109/3 label-builder regression or Part-109/4 calendar-spine structural tests.
- Part-109/5 scope: reconcile the explicit 200-session spine against the canonical raw Security Bhavcopy manifest and incorporate the already-completed Part-94 / Part-65 / Part-108 recovery evidence.
- No new NSE acquisition, external contact, paid API, workflow dispatch, production edit, merge or spend.

## 2. Exact date-set reconciliation
- Part-109/4 explicit session spine: 200 rows, 200 unique ascending dates, blob SHA-1 `d4b11e959f93539eaf760a7c3dac1032afde9367`.
- Canonical manifest: `PRECISION_WIRES_RESEARCH_ONLY_CANONICAL_200_SESSION_SHA256_MANIFEST_20261216.json`, SHA-256 `ad31c8b18cb3261211e0a7809e558d57159fbae5a68f4eb5746e05a963e1723d`, 200 entries, 200 unique dates.
- Date intersection: **200/200**. Manifest dates missing from spine: 0. Spine dates missing from manifest: 0.
- First date 2026-02-01; last date 2026-11-20.
- Result: exact calendar-to-manifest date-set match PASS. No date substitution, relabelling or synthetic sessions.

## 3. Corrected raw Security Bhavcopy evidence
Part-109/4's sentence implying only 188 raw dates remained was stale and scoped to an earlier single-archive snapshot. The later existing evidence is:
- Part-94: 198/200 canonical files verified across Run #398 and retained archive-5; byte-size, SHA-256 and embedded DATE1 matched for all 198; zero mismatches.
- Part-65 follow-up (25-Dec-2026), corroborated by Part-108 recovery report: the two remaining Library payloads were independently materialized/checked and match the canonical manifest's exact byte counts, SHA-256 and single-date DATE1. No duplicate SYMBOL+SERIES keys in either file.
- Consolidated result: **200/200 raw Security Bhavcopy byte-size + SHA-256 + embedded DATE1 checks**, 0 byte mismatches, 0 hash mismatches, 0 DATE1 mismatches.
- The final two files:
  - 2026-02-01: 349,303 bytes; SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`; 3,079 rows; DATE1 01-Feb-2026 only.
  - 2026-11-08: 387,893 bytes; SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`; 3,474 rows; DATE1 08-Nov-2026 only.
- The two Sunday dates are valid exchange sessions: Union Budget live trading (NSE/CMTR/72349) and Diwali Muhurat (NSE/CMTR/76941).

## 4. Provenance boundary — do not overstate "official NSE"
The 200-file integrity result does not mean all 200 files have independently retained original NSE download receipts:
- 188 files: NSE source URL and retrieval timestamp retained in accepted acquisition manifest (verified at acquisition).
- 10 February files: exact raw bytes/hash/date are checked against retained archive-5 manifest, but original NSE receipt/URL/publication timestamp remains UNKNOWN.
- 2 special-session files: user-supplied Library report-bundle provenance; original NSE receipt/URL/publication timestamp remains UNKNOWN.
- Therefore 12/200 original source-receipt / publication-provenance records remain UNKNOWN. Matching hashes establish byte identity against retained manifest expectations, not independent proof of the original download route.
- The combined Security Bhavcopy files contain no ISIN column and are not a substitute for date-specific Security Master or PIT universe membership.

## 5. Gate status after Part-109/5
| Gate | Status |
|---|---|
| Explicit calendar spine ↔ canonical manifest date set | PASS 200/200 |
| Raw Security Bhavcopy bytes + SHA-256 + DATE1 | PASS 200/200 |
| Original NSE receipt / publication provenance | PARTIAL; 12 UNKNOWN |
| PIT accepted rows | 0 |
| Historical ISIN continuity | BLOCKED |
| MII variant / PIT semantics | BLOCKED / UNKNOWN |
| Fixed Rolling Backtest | NOT_READY / BLOCKED |
| Matured H+1 / H+3 / H+5 | NOT_VALIDATED |
| 2%–20% target capture | NOT_VALIDATED |
| Final Acceptance | BLOCKED |

## 6. Next bounded highest-impact work
- Do not repeat raw Security Bhavcopy acquisition or 200-file hash audit; that byte-integrity gate is now PASS 200/200.
- Next highest-impact blocker is PIT/ISIN identity resolution using only already-retained official/public artifacts. The Bhavcopy file has no ISIN column; do not infer identity from symbol alone. Keep unresolved historical mappings UNKNOWN/BLOCKED.
- Reconcile the retained MII evidence and Security Master / corporate-action identity sources with exact date/vintage, ISIN, symbol, series and source provenance. Do not use the Bhavcopy as an MII substitute.
- Do not run Fixed Rolling Backtest or publish matured stock-capture metrics until PIT universe, ISIN continuity, MII semantics and exact session rows are independently accepted.

## 7. Invariants
- ₹0 spend. No new NSE acquisition, external contact, paid API, workflow dispatch, synthetic data, date relabelling, forward-fill or guessed mapping.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 × 12), IPO-PLX V2 and separate GCR remain unchanged.
- UNKNOWN is neither PASS nor FAIL.
