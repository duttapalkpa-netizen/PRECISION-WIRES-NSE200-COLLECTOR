# Research Verification 106 — Part-57
Date: 18-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Continuity preflight
- Re-read the current Master Continuity Ledger through Part-56 (pre-Part-57 blob SHA-1: 8c079fb4a80adf0174f0dbd734b9fc975b661418).
- Re-read Part-56 report, QA and immutable metric CSV; reused Run #553 / ID 50098090645 / attempt 1 / head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd and artifact 17138800063.
- Reused confirmed exact source blob d085f7a2d35a88b4c4eaba65144a429a06961b09 and artifact SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd. No artifact rebuild, 200-session rebuild, NSE collection, CORE-672/Engines A–E rerun or workflow dispatch.

## High-impact research-only implementation
- Added `research/part57_metric_contract.py` (commit 098fe9912d7b705e06728eb9713ba4c5b67ed956). This is an isolated research utility; it is not imported by or wired into production selector/backtest.
- The builder accepts target-level audited integer counts and enforces:
  1. valid-label rows + censored UNKNOWN rows = universe rows;
  2. TP + FP = selected rows;
  3. TP + FN = eligible universe positives;
  4. universe positives <= valid-label rows;
  5. no negative counts or duplicate targets.
- Precision, recall and base rate are derived once from those same counts. CSV and JSON are serialized from the same in-memory canonical rows; integer fields are checked exactly and floating fields to 1e-12.
- H+1's 152 right-censored rows remain separately counted as UNKNOWN; valid H+1 denominator remains 259,174. No censored row is recoded as a negative.
- Added `qa/test_part57_metric_contract.py` (commit 41dfc7cf650068b2733ef083d2a418ef29fe5370), using only Part-56's audited aggregate counts, not fabricated market rows.

## Regression evidence
- Four focused contract tests executed in an isolated Python test run: 4/4 PASS (same-table CSV/JSON serialization; reject denominator mismatch; reject TP/FP mismatch; reject TP/FN mismatch).
- Audited rows reproduced: T5_H1 TP/FP/FN 693/2307/22614; T10_H3 1265/1735/8944; T20_H5 568/2432/1619.
- This validates the research utility against the Part-56 aggregate evidence only. It does NOT validate or rewrite Run #553's original metrics JSON, and it does not establish that the actual backtest pipeline now uses this builder.
- Original Run #553 JSON/CSV parity therefore remains FAIL/OPEN. A new end-to-end run and integration into a research branch remain NOT DONE. No production code changed.

## Acceptance
- Continuity preflight: PASS.
- Research-only canonical metric contract added: PASS.
- Focused contract regression: PASS (4/4 isolated tests).
- Original Run #553 JSON/CSV parity: FAIL/OPEN.
- H+1 censored UNKNOWN handling: PASS / preserved.
- V11.4 validation: NOT VALIDATED.
- Workflow dispatch / NSE collection / production change / spend: none / none / false / ₹0.

## Next bounded action
Integrate this research-only builder into a separate non-production validation path using the exact Run #553 exported CSV inputs; regenerate comparison outputs and require integer-count parity plus denominator parity. Do not patch `pipeline/walk_forward_backtest.py` or production selector until separately reviewed. Do not mark V11.4 validated until a fresh reproducible run and all label/session gates pass.

Protected invariants unchanged: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0. Free sources only; no paid API, external contact, synthetic market rows or fabricated timestamps. UNKNOWN is neither PASS nor FAIL.

Decision: PART57_RESEARCH_ONLY_METRIC_CONTRACT_ADDED__4_OF_4_FOCUSED_REGRESSION_PASS__ORIGINAL_RUN553_JSON_CSV_PARITY_FAIL_OPEN__152_H1_CENSORED_UNKNOWN_PRESERVED__V11_4_NOT_VALIDATED__NO_PRODUCTION_CHANGE
