# PRECISION-WIRES V11.3 — Research Verification 107, Part-30
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule — January 2026 Week-2, generalized to sequential eligible windows  
**Scope:** Sequential rolling-window triage and admissibility review after the user confirmed no January Week-2 raw files or written downstream permission. No market-data processing, backtest, code/test/workflow action or external contact.

## Decision
`PART30_SEQUENTIAL_WINDOW_TRIAGE_COMPLETE__JAN2026_W3_W4_NOT_EVIDENCED_IN_BOUNDED_SEARCH__FEB2026_W1_RAW_HASH_DATE_QA_5_OF_5_BUT_PROVENANCE_PERMISSION_AND_WARMUP_GATES_BLOCK__NO_BACKTEST`

## 1. Mandatory continuity preflight and PASS reuse
- Re-fetched current Master Continuity Acceptance Ledger (pre-Part-30 blob `d5c17e5b802908d4846051a095955e230cd01eec`) and reused Part-28 evidence-gap checklist and Part-29 official policy review.
- Reused Library canonical 200-session SHA-256 manifest and Part-94 raw-session recovery evidence. Did not rebuild Engine A–E, CORE-672, canonical 200-session panel, raw archives, or prior PASS QA.
- Bounded Library search for January Week-3 (19–23 Jan), January Week-4 (26–30 Jan), and February Week-1 raw session evidence did not surface an admissible January raw package. This is a bounded search result, not proof that no such file exists anywhere.
- Library evidence confirms five retained February Week-1 raw files (02–06 Feb) with individual Part-32 raw QA PASS and Part-94 exact byte/SHA-256/embedded DATE1 matches. Their original NSE receipt/URL/publication timestamp is explicitly UNKNOWN in the canonical manifest.

## 2. Sequential candidate-window triage
| Sequence | Candidate window | Evidence found | Warm-up / admission | Decision |
|---|---|---|---|---|
| 1 | 19–23 Jan 2026 (Week-3) | No exact admissible raw package surfaced in bounded Library search | 20-session warm-up and PIT membership not evidenced; permission unresolved | SKIP / NOT ADMISSIBLE |
| 2 | 26–30 Jan 2026 (Week-4) | No exact admissible raw package surfaced in bounded Library search | 20-session warm-up and PIT membership not evidenced; permission unresolved | SKIP / NOT ADMISSIBLE |
| 3 | 02–06 Feb 2026 (Week-1) | 5/5 retained raw files have byte/SHA-256/DATE1 QA PASS | Original receipt/URL/publication vintage UNKNOWN; canonical 200-session archive begins 01-Feb-2026 and contains no evidenced 20-session pre-window warm-up for this week; PIT identity not admitted; permission unresolved | SKIP / NOT ADMISSIBLE |
| 4 | First later window after a fully verified 20-session warm-up | Canonical dataset contains later sessions, but exact session spine, source provenance, PIT and permission gates must be checked | Candidate only; do not assign dates until manifest/calendar parity is proven | HOLD |
| 5 | Subsequent rolling windows | To be enumerated only from an accepted session spine and same fixed rules | Each window independently requires full maturity and no-lookahead | HOLD |

**Important:** shifting the date does not resolve the universal NSE website data-use restriction. The Feb-Week-1 raw-file hash/date QA is evidence of byte integrity only; it is not permission to use the files for simulation or backtesting. It also does not supply the missing 20-session warm-up or PIT universe evidence.

## 3. February Week-1 raw evidence — bounded finding
The retained canonical manifest lists:
- 2026-02-02: `sec_bhavdata_full_02022026.csv`, 352,360 bytes, SHA-256 `bb4f282a5b59034d6c767526fa4717af22eca6203dac8f2e2587c75afa7350bd`, Part-32 individual QA PASS.
- 2026-02-03: `sec_bhavdata_full_03022026.csv`, 357,071 bytes, SHA-256 `9212a0a4ffaee43a49b24b4d6ba3de432c150270715d5cfae7e87003988c6146`, Part-32 individual QA PASS.
- 2026-02-04: `sec_bhavdata_full_04022026.csv`, 353,946 bytes, SHA-256 `beb729e3e9f9c7da7b550586982ca9dca43f2df7d050f6480342a41ebb3f8e30`, Part-32 individual QA PASS.
- 2026-02-05: `sec_bhavdata_full_05022026.csv`, 350,963 bytes, SHA-256 `3e0a4556e27e16fc1144fcfc804ef35f99cae533f891e50cd56a1c97c4adab75`, Part-32 individual QA PASS.
- 2026-02-06: `sec_bhavdata_full_06022026.csv`, 348,962 bytes, SHA-256 `c66ebacf6d5c719b22ed1850fdac9fad395286a77fba7103f44802b70ba56e0c`, Part-32 individual QA PASS.

The 02-Feb digest above is recorded as `bb4f282a5b59034d6c767526fa4717af22eca6203dac8f2e2587c75afa7350bd` in the canonical manifest. All five were recovered and checked in Part-94. Their provenance field says original NSE receipt/URL/publication timestamp UNKNOWN. Do not treat the archive manifest as an original source receipt.

## 4. Gate status for the next possible window
| Gate | Status |
|---|---|
| Sequential window search/triage | COMPLETE (bounded) |
| January Week-3 / Week-4 raw admission | NOT EVIDENCED |
| February Week-1 raw byte/SHA-256/DATE1 | PASS 5/5 (reused Part-32/94 evidence only) |
| February Week-1 original source receipt/vintage | UNKNOWN |
| Fixed 20-session warm-up before Feb Week-1 | NOT EVIDENCED |
| Cutoff-aligned PIT MII / SYMBOL+SERIES+ISIN | UNKNOWN |
| NSE downstream simulation/backtest permission | UNRESOLVED / BLOCKED |
| Exact-session H+1/H+3/H+5 maturity | NOT VERIFIED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| 2%–20% results | UNKNOWN / NOT COMPUTED |

## 5. Continuous rolling-backtest operating rule
1. Do not insist on January Week-2. Enumerate candidate weeks chronologically.
2. A week is eligible only if it has 20 admissible warm-up sessions, five signal cutoffs, and enough exact forward sessions to mature H+1/H+3/H+5.
3. For each window, require source permission, original provenance/vintage, raw hashes, embedded DATE1, official session spine, PIT identity and no-lookahead before calculation.
4. If a week fails a mandatory gate, mark SKIPPED/BLOCKED with the exact reason and move to the next chronological candidate. Do not manufacture data or reuse an unqualified source.
5. Preserve every completed window's successes, failures, missed movers and false positives in a versioned error register; improve only research rules under isolated QA. Never retune on the same evaluation window.
6. Aggregate metrics only across separately accepted windows; report per-window and pooled denominators distinctly.

## 6. What can unblock actual backtests
- An applicable, already-held written permission/license or a demonstrably permitted official dataset whose terms allow historical simulation/backtesting and the intended automation; OR
- A non-NSE official/free source with explicit permission for this use and complete Indian-equity coverage, plus all required raw/PIT/warm-up/forward data.

No such alternative source or permission is established in the current evidence. Do not imply that a different week bypasses the same data-use restriction.

## 7. No-action log and invariants
- No NSE request/download/scraping/endpoint probe, no raw data processing and no backtest.
- No tests, code edits, workflow dispatch, merge, deployment, external contact or spend.
- ₹0; no paid APIs; no synthetic rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill, proxy labels or cross-window substitution.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- UNKNOWN is neither PASS nor FAIL.

## 8. Final status
Part-30 window triage and evidence reconciliation: COMPLETE. No rolling backtest was run and no performance result is claimed. January Week-3/Week-4 not evidenced in bounded search; February Week-1 raw integrity PASS 5/5 but provenance, warm-up, PIT and permission gates block use. Continue chronologically only when a candidate window meets all mandatory gates.
