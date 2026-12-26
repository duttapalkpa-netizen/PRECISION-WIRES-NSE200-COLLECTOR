# PRECISION-WIRES V11.3 — Research Verification 109, Part-17
**Date:** 26-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — minimum-cohort provenance and PIT admission stopline

**Decision:** PART17_LEDGER_PREFLIGHT_PASS__NO_ORIGINAL_RECEIPTS_FOUND_IN_LIBRARY_SEARCH__TWO_ANCHOR_IDENTITY_PRESENCE_PASS_REUSED__OFFICIAL_POPULATION_PROVENANCE_UNKNOWN__PIT_BLOCKED__NO_BACKTEST

## 1. Mandatory ledger preflight and no-repeat
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; branch: `main`.
- Master Continuity Ledger read-back blob SHA-1 before Part-17: `2f577a2b6b00220183f1ed3165ea88aefa68ee67`.
- Latest preflight commit: `47b3fc9e04f6b500169a9cab65ca52c2f45992ea`.
- Re-read Part-16 report and QA, Part-98 provenance audit, and relevant Library source evidence.
- Prior PASS work is reused only. No payload download, decompression, SHA-256 recomputation, schema rerun, raw parsing or identity re-join was performed.

## 2. New bounded evidence search
Searched the user's Library for:
- Original NSE All Reports browser/download receipts and response metadata for the four Part-91 payloads (19-Nov and 20-Nov-2026; both empirical variants).
- Per-row report display-label evidence or unique download response binding.
- Official MII ISO-tag/field codebook for `PrtdToTrad` and `DelFlg`.

**Result:** No original per-payload receipt, contemporaneous browser/download record, response metadata or official MII field-value codebook was returned by this bounded Library search. This is a search result only; it does not prove the user never retained such evidence elsewhere, nor that NSE did not publish it.

The official dual-label ambiguity remains controlling: NSE/MSD/67344 documents two MII populations (NSE Listed only; NSE Listed + BSE Exclusive) sharing the date-based basename. The file population cannot be reconstructed from size, row count, filename, or raw field distributions.

## 3. Minimum cohort — evidence carried forward
The smallest previously evidenced identity cohort remains the two anchors below. Part-91 QA is reused; no new raw processing is claimed.

| Symbol | ISIN | EQ identity row | Prior integrity evidence | Population binding | PIT disposition |
|---|---|---|---|---|---|
| SHUKRAMED | INE551C01044 | PASS_REUSED in 4/4 payloads | PASS_REUSED | UNKNOWN | BLOCKED — not admitted |
| BRAHMVIRAT | INE467D01017 | PASS_REUSED in 4/4 payloads | PASS_REUSED | UNKNOWN | BLOCKED — not admitted |

For BRAHMVIRAT, BE remains a separate series; no BE-to-EQ coercion. Identity tuple presence does not establish active/eligible membership, normal-market tradability, venue permission or historical continuity.

### Reused raw-payload provenance
| Date | Empirical variant | Bytes | Rows | SHA-256 | Prior QA |
|---|---|---:|---:|---|---|
| 2026-11-19 | smaller | 1,284,829 | 38,487 | `75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136` | PASS_REUSED |
| 2026-11-19 | larger | 1,563,770 | 48,144 | `d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def` | PASS_REUSED |
| 2026-11-20 | smaller | 1,284,571 | 38,495 | `1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d` | PASS_REUSED |
| 2026-11-20 | larger | 1,564,844 | 48,153 | `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d` | PASS_REUSED |

These are prior Part-91 values, not newly computed in Part-17. The empirical smaller/larger labels are not official report-population labels.

## 4. Acceptance register
| Work item | Status | Evidence / boundary |
|---|---|---|
| GitHub Ledger preflight | PASS | Current main blob read-back above |
| No-repeat / prior payload QA reuse | PASS | Part-91 and Part-16 evidence reused |
| Two-anchor EQ+ISIN identity presence | PASS_REUSED | SHUKRAMED and BRAHMVIRAT in 4/4 prior payload QA |
| Original per-payload All Reports receipt found in searched Library | NOT_FOUND_IN_BOUNDED_SEARCH | No receipt/response record returned |
| Exact official population for four payloads | UNKNOWN | Dual official labels share basename; no per-file receipt |
| `PrtdToTrad=0/1` MII meaning | UNKNOWN | No MII-specific official codebook found |
| MII `DelFlg=Y/N` meaning | UNKNOWN | Legacy security.txt definition is not transferable |
| Minimum-cohort date-by-population PIT admission | BLOCKED | Identity presence is not population/eligibility proof |
| Full-universe PIT accepted rows | 0 | No promotion |
| Historical per-session ISIN continuity accepted | 0 | No promotion |
| Full PIT Decision Ledger | BLOCKED / NOT BUILT | Mandatory provenance/field gates unresolved |
| G0 / data-use admissibility | BLOCKED_NOT_ESTABLISHED | No new permission claim |
| Fixed Rolling Backtest | NOT RUN | No user approval; mandatory gates unresolved |

## 5. Exact evidence needed to unblock the minimum cohort
For each original 19/20-Nov payload, provide the contemporaneous NSE All Reports receipt or browser/download evidence that identifies the exact display label/population and binds it to the retained file (or equivalent official response metadata). Also required before PIT interpretation: an official MII-specific field definition for unresolved `PrtdToTrad` values and `DelFlg`. Do not infer either from legacy security.txt, file size, row counts or observed distributions.

If the original receipt was never retained, keep the population UNKNOWN and PIT BLOCKED; do not recreate or fabricate a receipt. No institutional application or external contact is initiated.

## 6. Scope, cost and invariants
- ₹0; no paid API, no external contact, no member-extranet access, no guessed endpoint, no synthetic data, no fabricated timestamp, no forward-fill and no look-ahead.
- No raw download or reprocessing; no SHA-256 recomputation; no backtest; no workflow dispatch; no production edit; no merge.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.
