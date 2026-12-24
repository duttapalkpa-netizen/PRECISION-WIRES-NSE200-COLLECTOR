# PRECISION-WIRES V11.3 — Part-34 Metric Contract Hardening & Invariant Audit

Date: 24-Dec-2026 (Asia/Kolkata)
Branch: research/part34-metric-contract-hardening
Status: PASS — 16/16 focused contract tests; Part-33 to Part-34 diff limited to one parser guard and test expansion; ranking and behavioral state source blocks unchanged. Research-only; no merge, workflow dispatch or production integration.

## Preflight and continuity
- Re-read the Part-33 Master Continuity Ledger, Part-33 remediation report, QA record, producer source and focused tests before work.
- Part-33 full Run #553 eligible-population replay (3/3 integer vectors and CSV/JSON parity) was reused as accepted evidence, not repeated.
- Part-34 branch created from Part-33 branch. GitHub compare confirms 3 commits ahead, 0 behind, and only two files changed since Part-33: pipeline/walk_forward_backtest.py (one insertion/one deletion) and qa/test_part33_producer_metric_denominator.py (expanded tests).

## P0 defect discovered and corrected
- Part-34 adversarial null-type testing found a real edge case in Part-33 Decimal parsing: pandas.NA caused a TypeError because the expression compared the scalar to an empty string before checking its null status.
- Corrected the guard to check None, then empty strings only when the value is a string, then pandas null values. pandas.NA, NaN and blank strings are now treated as censored UNKNOWN; infinity and malformed decimal text are rejected fail-closed.
- This correction changes no target threshold, outcome label, selected row, denominator, ranking or model feature.

## Independent metric contract tests
- Expanded the focused test suite to 16 cases. Executed the exact helper implementation and exact test source fetched from this Part-34 branch in an isolated Python environment: 16 tests, 16 PASS, 0 FAIL, 0 errors.
- Coverage: canonical eligible denominator; exact Decimal threshold edge cases; duplicate eligible/selected keys; selected-outside-eligible; wrong cutoff; selected label mismatch; selected UNKNOWN; empty selected and empty universe; pandas.NA/NaN handling; infinity and malformed Decimal rejection; CSV/JSON metric-row schema/order/value parity; and count conservation.
- Conservation assertions for each target: valid + UNKNOWN = eligible universe; TP + FP = selected; TP + FN = eligible positives.
- CSV/JSON parity checked from the exact same metric-row objects, preserving target order and all fields; null and floating-point round-trip checked explicitly.

## Invariant audit
- Compared Part-31 baseline source with the Part-34 producer source. The following blocks are byte-identical: STEP_NAMES (56-step definitions), FILTERS (12-filter definitions), _feature_ablation_scores, _state_transition_v4, _transition_features, and the RANKING_SCORE assignment block.
- The only source-code difference introduced in Part-34 relative to Part-33 is the pandas.NA-safe Decimal null guard (one line changed).
- GitHub branch comparison shows no changes to Engine A–E modules, Production Selector files, CORE-672 definitions, +1 PRESSURE_FADE, IPO-PLX V2, or GCR files.
- The raw date-only denominator calculation remains absent; producer still calls the canonical eligible-population metric function.

## Evidence and identities
- Part-33 base ledger blob SHA-1: 32bd5ac47d277a72ea8e901f8641abf3262f18a5.
- Part-33 remediation report blob SHA-1: ddf480f8fb35d3551faf0202f169e15f232ce7ec.
- Part-33 producer source blob SHA-1: 25beb51dfde0e9427fcec5dc5cb3334f90596d0c.
- Part-34 producer source blob SHA-1: c2e4a5033ce6f4f29624ca3d40ad205b82833fae.
- Part-34 test file blob SHA-1: da71a5bfb11cbbf7798bb1b05620f6369d388554.
- Part-34 source commit: b332aede2fb1b52297a9feb58cfa0c52bd8076cb.
- Part-34 test commit: ed01f856aac8d55523d6f14e1a50f954beb16d17.
- Part-33 to Part-34 compare: 3 commits ahead, 0 behind; two files changed; pipeline source one insertion/one deletion.
- Part-33 immutable Run #553 archive and exact replay evidence remain unchanged and are referenced rather than reacquired.

## Boundaries and unresolved gates
- Part-34 focused metric-contract tests: PASS 16/16.
- Part-33 immutable Run #553 full eligible-population replay and exact integer vector match: REUSED PASS (not rerun).
- Full end-to-end feature/ranking/backtest pipeline rerun: NOT_RUN.
- GitHub Actions workflow dispatch: NOT_RUN. No merge, PR merge, production integration or selector/engine changes.
- G0 project-specific NSE permission BLOCKED_NOT_ESTABLISHED; PIT membership and historical ISIN continuity BLOCKED; valid 200-session spine and matured-label gates BLOCKED; Fixed Rolling Backtest BLOCKED/NOT_RUN; prospective 2%–20% stock-capture objective NOT_VALIDATED.
- No NSE access/download, external contact or spend. ₹0.

Decision: PART34_METRIC_CONTRACT_HARDENING_PASS__PANDAS_NA_NULL_GUARD_FIXED__16_OF_16_TESTS_PASS__CSV_JSON_PARITY_PASS__RANKING_AND_ENGINE_INVARIANTS_UNCHANGED__FULL_PIPELINE_NOT_RUN__CORE_OBJECTIVE_NOT_VALIDATED.
