# PRECISION-WIRES V11.3 — Research Verification 107, Part-9
**Date:** 20-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Scope:** Independent GitHub read-back integrity audit of the existing Part-88 Run #553 dual-population shadow. No Engine A–E or CORE-672 rebuild.

## Decision
`PART9_PART88_SEVEN_FILE_GITHUB_BLOB_READBACK_MATCH__SHA256_RECOMPUTE_NOT_PERFORMED__METRIC_ACCEPTANCE_STILL_BLOCKED`

## 1. Mandatory continuity and Library preflight
- Re-read the main Master Continuity Acceptance Ledger through Part-8 Addendum and the Part-8 report.
- Reused Part-88 branch and its report, code, tests, CSV, JSON, QA and manifest; no prior PASS work was rebuilt.
- Targeted Library search for the January 2026 Week-2 30 original raw sessions, PIT MII evidence and immutable Run #416/#553 reconciliation artifacts surfaced no qualifying raw payload or PIT vintage evidence. The 30-session raw gate remains 0/30.
- Part-88 files are on isolated branch `audit/part88-dual-population-shadow`; they are not evidence of a merge into main.

## 2. Exact GitHub read-back
Fetched all seven Part-88 files directly from the named isolated branch and compared each returned Git blob SHA-1 with the Part-88 manifest's recorded `source_files_git_blob_sha1` and output Git blob SHA-1 values.

| File | Git blob SHA-1 | Manifest match |
|---|---|---|
| Part-88 report | `22629ffb7f67524a94292cf516217ec49646ea0e` | PASS |
| Python sidecar | `ed54022d2ef181554fe8f132bc2e0b3ec76a9d9f` | PASS |
| Unit tests | `1ecac19dc52093ed1a805a36ce8cd0f4baf6c594` | PASS |
| CSV output | `9f38fd73f1a8325e00ee8d64e1c31ea34fbbebe6` | PASS |
| JSON output | `4941c20cc65b2d1f3edbcb01bc7c5a15fe696b86` | PASS |
| QA JSON | `aebd174f6d5f9d72e44a201d3e629a9f586ef1a3` | PASS |
| Manifest JSON | `048d4a8bc740a068d04c1ac26ac9d4f4d593cc5c` | PASS |

Result: **7/7 exact Git blob identity matches**. The two prior CSV/JSON read-back mismatches are therefore resolved at the Git blob/content identity level for the isolated branch. The Git blob SHA-1 is not the same thing as the artifact's raw-file SHA-256. This Part did not independently recompute the CSV/JSON raw-byte SHA-256 from downloaded bytes; the manifest's CSV/JSON SHA-256 values remain carried forward, not independently revalidated here.

## 3. Metric and method boundary
Part-88's six-row sidecar arithmetic and serialization evidence is retained as a research-only shadow:
- RAW_DATE_ONLY rows 265,522; ELIGIBLE_UNIVERSE rows 259,326; excluded rows 6,196.
- Selected TP: 693 (+5 H+1), 1,265 (+10 H+3), 563 (+20 H+5); selected rows 3,000 per target.
- Precision arithmetic: 23.10%, 42.1667%, 18.7667%, respectively. These are historical sidecar precision calculations, **not accepted predictive performance or prospective mover accuracy**.
- Eligible-universe Recall values in Part-88 are 2.9734%, 12.3910%, 27.0283% (approximate); they are not accepted because the underlying label/session-spine and PIT-universe gates remain unresolved.
- Raw H+3/H+5 valid/censored partition is UNKNOWN. The sidecar's non-null eligible H+3/H+5 rows do not prove exact-session maturity: source label logic still uses per-symbol shift/partial rolling and the canonical session spine has only 188 distinct observed DATE1 sessions among 200 date labels.
- H+5 JSON/CSV 613-vs-616 discrepancy from other historical run evidence remains a separate open reconciliation; Part-88's own CSV/JSON parity does not resolve it.

## 4. Acceptance status
| Gate | Result |
|---|---|
| Part-88 seven-file Git blob read-back | PASS 7/7 |
| Manifest source/output Git blob identities | PASS 7/7 |
| Raw CSV/JSON SHA-256 recomputation | NOT PERFORMED |
| Part-88 sidecar unit tests | Previously recorded 5/5 PASS; not rerun |
| GitHub Actions CI | NOT RUN |
| Session-spine semantics | BLOCKED |
| PIT membership / ISIN continuity | NOT ESTABLISHED |
| Exact matured H+1/H+3/H+5 labels | NOT ACCEPTED |
| January-2026 Week-2 raw session set | 0/30 |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%–20% mover performance | UNKNOWN / NOT ACCEPTED |

## 5. Next highest-impact work
1. Recover actual date-selected official NSE All Reports responses and the 30 frozen original daily files with receipts; establish date-aligned PIT MII/identity evidence.
2. Correct and independently test exact exchange-wide session-spine label construction only after the required raw evidence and explicit research-only implementation scope are satisfied.
3. Reconcile H+5 metrics JSON/CSV using the exact immutable run artifacts when available.
4. Run January Week-2 only after all raw-session, source-vintage, PIT, identity, label maturity, leakage and metric-parity gates PASS.

## 6. Invariants
₹0 spend; official/free sources only; no external contact, paid API, guessed URL, mirror substitution, synthetic row, fabricated timestamp, guessed mapping, forward-fill or date relabelling. No workflow dispatch, merge, production change, selector/ranking change, Engine A–E or CORE-672 rebuild. UNKNOWN is neither PASS nor FAIL.
