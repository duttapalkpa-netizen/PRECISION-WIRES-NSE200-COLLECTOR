# Research Verification 108 — Part-82 Canonical Eligible-Universe Adapter Runtime & Run #553 Replay
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Decision: PART82_EXACT_SOURCE_TESTS_8_OF_8_PASS__RUN553_ELIGIBLE_UNIVERSE_REPLAY_PASS__ORIGINAL_PRODUCER_DENOMINATOR_DEFECT_OPEN__EMPIRICAL_ACCEPTANCE_BLOCKED

## 1. Mandatory continuity preflight and reuse
- Read the main-branch Master Continuity Ledger (pre-update blob SHA-1: 2e97705ade56d8f0ba1cba3c86c46711b7291153) and Part-31 report/QA on research/part31-canonical-metrics.
- Reused Part-30 producer denominator finding, Part-31 adapter/tests, Part-57 metric contract, Part-58 validator and existing Run #416/#553 exact-Decimal reconciliation. No prior artifact ZIP was downloaded twice or aggregate counts rebuilt unnecessarily.
- Part-81's separate cost-unit CI job (Run 51806952783) is prior PASS evidence only; it is not counted as this adapter's CI.
- Created isolated branch research/part82-canonical-metric-tests-20261225 from research/part31-canonical-metrics. No main-branch or production source change.

## 2. Exact source identity and unit tests
- Adapter: research/part31_eligible_universe_adapter.py; exact Git blob SHA-1 7d11f4a833cc6507aa0591706c63e16b26470c91.
- Test file: qa/test_part31_eligible_universe_adapter.py; exact Git blob SHA-1 49bbcfd25d29b2240d4b807bc3e83ef079f0ffc7.
- Both exact source files were materialized byte-for-byte; recomputed Git blob SHA-1 matched repository values.
- Python 3.13.5 local isolated runtime command: python -m unittest qa/test_part31_eligible_universe_adapter.py -v.
- Result: 8/8 PASS, 0 failures, 0 errors. Covered same-population denominators/CSV-JSON serialization, Decimal threshold precision, duplicate universe/selected keys, outside-universe selection, selected-label mismatch, missing selected labels and zero-denominator handling.
- This is local exact-source runtime PASS, not GitHub Actions CI. Fixtures are small unit fixtures, not market observations.

## 3. Immutable Run #553 artifact verification
- GitHub Actions Run #553: 50098090645; artifact ID 17138800063; 25 ZIP members.
- Artifact ZIP SHA-256 independently recomputed: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd; matches the retained artifact digest.
- Eligible-universe source: outputs/backtest/walk_forward_universe_probabilities.csv; 259,326 rows; SHA-256 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af.
- Selected prediction source: outputs/backtest/walk_forward_predictions.csv; 3,000 rows; SHA-256 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227.
- The adapter verified unique CUT_OFF+SYMBOL keys, selected subset membership, selected/universe label parity and exact Decimal threshold comparisons across the complete eligible population.

## 4. Recomputed eligible-universe metrics
All values below are a research-only row-level recomputation from this Run #553 artifact; they are not accepted stock-selection performance because source-vintage, PIT/ISIN and exact maturity gates remain blocked.

| Target | Horizon | Universe rows | Valid labels | Censored UNKNOWN | Universe positives | Selected | TP | FP | FN | Precision | Recall | Eligible base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% | H+1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.10% | 2.9734% | 8.9928% |
| +10% | H+3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| +20% | H+5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.7667% | 27.0283% | 0.8032% |

- Integer conservation holds for each target: TP+FP=selected; TP+FN=eligible positives.
- H+5 TP=563 agrees with the prior exact-Decimal reconciliation; the default-float false crossings are not counted.
- Adapter CSV SHA-256: 560df1dde6c803d704e507b6c36caf1396357c0935c724177ad1673b3387abdc.
- Adapter JSON SHA-256: bb1e31e2ce38fb581df20206e004178aa5c0c5403bbd9e0408eb8dfb4d03d9c2.
- CSV and JSON were serialized from the same canonical metric rows and round-trip checked.

## 5. Original producer denominator defect — isolated, not repaired
- Run #553 original metrics JSON reports raw-population base rates: T5_H1 9.19999%, T10_H3 4.11115%, T20_H5 0.83873%.
- Canonical eligible-universe adapter recomputes: 8.99280%, 3.93674%, 0.80324%.
- Original JSON recall values (2.83691%, 11.58849%, 25.28065%) likewise differ from eligible-population recall (2.97336%, 12.39103%, 27.02832%).
- Precision/TP counts remain 23.10%/693, 42.1667%/1,265 and 18.7667%/563.
- This proves the population mismatch on the retained artifact and supplies corrected research-only denominators. The original producer code and original JSON remain unchanged; producer integration is NOT_AUTHORIZED and the defect remains OPEN until separately approved, implemented and end-to-end validated.

## 6. Acceptance boundary
- Part-31 adapter exact-source unit tests: PASS 8/8 (local runtime).
- Run #553 eligible-universe row-level adapter replay: PASS for structural, key, label-parity and metric-conservation checks.
- Original Run #553 producer denominator parity: FAIL/OPEN.
- Project-specific NSE downstream-use permission G0: BLOCKED_NOT_ESTABLISHED.
- Official NSE raw-session acceptance and source publication vintage: BLOCKED / NOT_VERIFIED.
- PIT active/eligible membership and historical per-session SYMBOL+SERIES+ISIN continuity: BLOCKED.
- Exact exchange-wide session spine and matured H+1/H+3/H+5 acceptance: BLOCKED / NOT_RUN. Blank-label count is not proof of valid maturity.
- Fixed rolling backtest and 2%–20% stock-capture objective: BLOCKED / NOT_VALIDATED. No stock picks or prospective performance claim is produced.
- Run #553's 200-date / 100-cutoff diagnostic panel is not substituted for the frozen January-2026 Week-2 30-session official raw-file scope.

## 7. Invariants
₹0 spend. No NSE contact/download, endpoint probe, scraping, raw MII processing or external data access. No synthetic market data, guessed mappings, fabricated timestamps, forward-fill, date substitution or look-ahead. No production change, merge or producer integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.

## 8. Next mandatory action
Priority 100/100: preserve this corrected row-level denominator result, then continue only on an already-authorized source-vintage/PIT/ISIN/session-maturity evidence path. Do not change the original producer until explicit approval; do not run a market replay or promote the figures to accepted performance before all permission, official raw-data, PIT, identity, source-vintage and maturity gates PASS.
