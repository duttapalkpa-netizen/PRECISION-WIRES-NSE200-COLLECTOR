# PRECISION-WIRES V11.3 — Research Verification 108/61
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 Impact
Branch: `research/part61-sidecar-retention-regression-20261225`
Base: Part-60 branch HEAD `21eaa488b0f6afc53f3bfe9e08f74f7124e52da7`

## Decision
`PART61_SIDECAR_RETENTION_PATHS_ADDED_ON_ISOLATED_RESEARCH_BRANCH__SIX_OFFLINE_CONTRACT_TESTS_PASS__NO_WORKFLOW_DISPATCH_OR_PRODUCTION_CHANGE`

## 1. Mandatory continuity / PASS reuse
- Reused Part-60 audit and exact source identities; did not repeat Run #553 artifact replay, Part-31 eight tests, Part-40 exact replay, or Part-41 four focused tests.
- Part-60 found both proposed eligible-universe sidecar paths missing from the prospective audit workflow's artifact upload list.
- Main ledger blob read at preflight: `1af3b12da863740fa92c17f7eb43b1903529a255` on Part-60 branch.
- No new market data, raw NSE data, PIT, ISIN, Engine A–E or CORE-672 processing.

## 2. Remediation performed (research branch only)
- Added `outputs/backtest/walk_forward_eligible_universe_metrics.csv` and `outputs/backtest/walk_forward_eligible_universe_metrics.json` to the existing `prospective-watchlist-audit` upload-artifact path list.
- Preserved the primary `outputs/backtest/walk_forward_metrics.json` artifact.
- Preserved `if: always()` and `if-no-files-found: warn`; no artifact was falsely asserted to exist.
- Added `qa/test_part61_sidecar_artifact_contract.py` with six focused offline contract tests:
  1. Primary metrics JSON and both sidecars are present in artifact upload paths.
  2. Upload step remains always-run and warn-only for missing files.
  3. Existing unrelated producer metadata and legacy metric-map keys remain available after research helper merge.
  4. CSV and JSON sidecars contain the same three target rows (T5_H1, T10_H3, T20_H5).
  5. Censored labels remain UNKNOWN_NOT_NEGATIVE.
  6. Non-finite and selected/universe label-mismatch cases fail closed.

## 3. Offline validation
- Isolated local offline acceptance run: **6 tests PASS, 0 FAIL, 0 ERROR**.
- The first local harness attempt exposed a test-selector parsing issue (the selector started after the upload-step name and therefore excluded the step-level `if: always()`). The test selector was corrected to start at `- name: Upload prospective audit report`; the rerun passed all six tests.
- This is a bounded local contract test, not a GitHub Actions workflow run, artifact-upload/read-back test, full-repository CI run, or production validation.
- No GitHub workflow was dispatched.

## 4. Exact Git evidence
- Branch: `research/part61-sidecar-retention-regression-20261225`.
- Workflow update commit: `e4934ff88805d734c7dd93fec2b9e6f67a310178`; final workflow blob SHA-1: `c03a337af0204a96e619e6b53e506587154cf2e1`.
- Test creation commit: `d417d9390b9f27a44c7ca52377f49eb774875d8f`.
- Test selector correction commit: `cd76b3e050b477803361b4d8ce5084b903d0e18a`; final test blob SHA-1: `d85499c74bffa3ac02e4f70f1ad5038da85bf9df`.
- Reused Part-41 helper blob SHA-1: `88fc1a18fce620f0c9619b6f8bf5be8539c5405d`.
- Reused Part-31 adapter blob SHA-1: `7d11f4a833cc6507aa0591706c63e16b26470c91`.
- Main branch, production pipeline, selector, engines and CORE-672 were not modified.

## 5. Acceptance matrix
| Check | Result |
|---|---|
| Both sidecar paths added to isolated workflow upload list | PASS_STATIC |
| Primary metrics JSON retained | PASS_STATIC |
| Upload always-run / warn-only behavior preserved | PASS_STATIC |
| Six focused offline contract tests | PASS |
| Actual GitHub Actions artifact upload/read-back | NOT_RUN |
| Full repository consumer enumeration | UNKNOWN |
| Strict-schema compatibility for external consumers | UNKNOWN |
| Main/production integration | NOT_DONE |
| PR / merge / workflow dispatch | NOT_DONE |

## 6. Project-wide gates unchanged
- G0 project-specific NSE permission: `BLOCKED_NOT_ESTABLISHED`.
- PIT accepted rows: 0; historical per-session ISIN continuity accepted: 0.
- Original MII annexures/full field dictionary and official per-file receipt provenance: UNKNOWN / NOT_RECOVERED.
- January 2026 Week-2 raw evidence: 0/30 in last repository ledger evidence.
- Matured full-universe H+1/H+3/H+5 and fixed rolling backtest: BLOCKED / NOT_RUN.
- Prospective 2%–20% stock-capture objective: NOT_VALIDATED.
- Run #553 historical metrics remain diagnostics, not prospective performance proof.

## 7. Preservation
No NSE contact/download, endpoint probe, raw MII processing, workflow dispatch, production source modification, merge, or spend. ₹0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2.0 and GCR unchanged. No synthetic data, guessed mappings, fabricated timestamps, forward-fill or look-ahead. UNKNOWN is neither PASS nor FAIL.

Decision: `PART61_SIDECAR_RETENTION_PATHS_ADDED_ON_ISOLATED_RESEARCH_BRANCH__SIX_OFFLINE_CONTRACT_TESTS_PASS__NO_WORKFLOW_DISPATCH_OR_PRODUCTION_CHANGE`.
