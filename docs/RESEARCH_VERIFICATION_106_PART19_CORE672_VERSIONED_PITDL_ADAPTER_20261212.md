# Research Verification 106 Part-19 — CORE-672 Versioned PIT-DL Diagnostic Adapter (12-Dec-2026)

## 1. Mandatory Continuity Preflight
- Read Part-18 Master Continuity Ledger (blob `56947212ab1065f6e0afae13a141d2342f3f7b29`) and Part-18 report (blob `85aae592da5ff07382ec214152718cbf65c00faf`) from branch `research/rv106-part18-pitdl-envelope-zero-row-gate-20261212`.
- Re-read Duplicate Work Audit D-01–D-06 (blob `8f6cbd43da854df992a67030b7a25079c0130f37`); its controlling classification says canonical PIT-DL already exists, canonical wire choice is settled, and only versioned adapter plus zero-row envelope tests were open. Part-18 closed the envelope implementation; Part-19 addresses only the adapter.
- Re-read PIT-DL canonical decision (blob `242baab8fbac2213404baf3cfa6ce4413cab6fbe`), canonical schema (blob `c751e6bc56be669c3483fa81373bb2ddd8b35183`), legacy CORE-672 contract (blob `06a267320c8c85591c06a5af00c0d176a559f214`) and Part-18 QA validator (blob `586e4e8a1892ccac9cb27ad287e5fc3786f481ba`).
- Reused the existing PIT-DL nine-case historical test evidence and all previously accepted MII/Bhavcopy evidence; no repeated historical test, archive replay, NSE acquisition, workflow dispatch or production selector run.

## 2. Versioned mapping decision
- Adapter ID: `CORE672-PITDL-ADAPTER/1.0`; target contract: `PIT-DL-CANONICAL/1.0`.
- Exact composite slot identity: `CORE672:S{STEP_ID:02d}:F{FILTER_ID:02d}`; valid domain is STEP_ID 1–56 × FILTER_ID 1–12 = 672 unique slots per symbol/cutoff.
- Explicit diagnostic state mapping: `POSITIVE → PASS`, `NEGATIVE → FAIL`, `UNKNOWN → UNKNOWN`. Original state is also retained verbatim in `legacy_filter_status`; step and legacy filter IDs, RUN_ID, and evidence unit are retained as metadata.
- Every slot is explicitly `hard_gate=false`. Diagnostic evidence completeness is separated from selection gating: canonical QA now accepts a separate explicit `hard_gate_filter_ids` allow-list. Omitted argument preserves legacy behavior for existing callers; an explicit empty list means no diagnostic slot gates selection. Any gate ID outside required evidence IDs fails.
- Source vintage must be supplied explicitly per cutoff. It is not inferred from cutoff, RUN_ID or ASOF_UTC. Source file, valid SHA-256 and valid UTC ASOF timestamp are required; no missing value is fabricated. Threshold/operator remain null because the legacy contract does not provide them.

## 3. Implementation committed (research-only)
- Added `research/core672_pitdl_adapter.py`: deterministic 672-slot map builder, status preservation, composite key, strict range/duplicate/completeness checks, source provenance checks, zero-row rejection, and UTC timestamp validation.
- Added `research/core672_pitdl_adapter_mapping_v1.json`: versioned mapping and explicit non-gating policy.
- Added `qa/test_core672_pitdl_adapter.py`: fixture-only adapter acceptance tests for 672 unique slots, complete conversion, tri-state preservation, missing vintage, duplicate/missing/out-of-range slots, invalid state, unexplained UNKNOWN evidence, bad hash, zero rows and non-UTC timestamp.
- Updated `qa/point_in_time_decision_ledger.py`: separates required evidence completeness from explicitly designated hard-gate IDs while preserving prior default semantics.
- Added `qa/test_core672_pitdl_integration.py`: verifies a diagnostic NEGATIVE does not gate a selected row when the hard-gate list is empty; explicit allow-list promotion does gate; unknown hard-gate IDs fail.

## 4. Bounded logic-mirror verification
- Deterministic local mirror of the adapter contract: 12/12 cases passed (mapping cardinality/uniqueness, full 672 fixture, tri-state mapping, missing vintage, duplicate slot, missing slot, out-of-range slot, invalid state, UNKNOWN evidence mismatch, invalid hash, zero rows, invalid UTC timestamp were covered individually).
- Separate integration mirror: 3/3 cases passed (diagnostic-only NEGATIVE remains non-gating; explicit hard-gate allow-list blocks; unknown hard-gate ID is rejected).
- These are isolated logic-mirror checks, not execution of the committed repository unittest modules. Repository unittest suite: NOT_RUN. No explicit workflow dispatch was issued. GitHub surfaced unrelated run #3182 / ID 48982687653 for persist_imf_emde_panel.yml on the ledger push; it concluded FAILURE with zero jobs and zero artifacts. That workflow is workflow_dispatch-only and the run did not execute any adapter or research test. The prospective watchlist workflow includes NSE acquisition and was not used.
- No real CORE-672 market rows or NSE universe were adapted. All fixtures are synthetic test metadata only, not market data and not admitted to research datasets.

## 5. Acceptance / blockers
- Mandatory Continuity Preflight: PASS.
- Versioned mapping and adapter implementation: COMMITTED / GitHub read-back pending.
- Diagnostic state preservation and non-gating policy: IMPLEMENTED; logic mirror PASS.
- Repository unit tests: NOT_RUN; do not claim repository test PASS.
- Authentic 20-Nov-2026 Active Securities CM and Debt membership: UNKNOWN / BLOCKED — NEW_EVIDENCE_REQUIRED.
- Expected Symbols and real Full-Universe Decision Ledger: NOT BUILT.
- No production selector, ranking, trade, or engine integration.

## 6. Next action
- Bounded task: execute the exact repository unittest modules in a safe offline runner (adapter + integration + existing PIT-DL regression) and record test output/hashes. If tests pass, retain adapter as research-only and wait for authentic dated membership evidence before any real-universe build.
- Do not promote any diagnostic to hard gate without a separately versioned allow-list and explicit approval.

## Invariants
₹0; official/free sources only; no synthetic market data, fabricated timestamps, forward-fill, guessed mapping or look-ahead. No workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR cohort remain unchanged/paused.
