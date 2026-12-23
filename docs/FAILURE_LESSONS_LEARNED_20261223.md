# PRECISION-WIRES — Failure Lessons Learned Register
Date: 2026-12-23 (Asia/Kolkata)
Mode: observation-only; no production changes

## PW-LSN-20261223-001 — Future-effective permission fixture/schema precedence mismatch
- Date/cutoff: 2026-12-23; offline test runs 51374811344 and 51374749321.
- Expected: a valid-schema future-effective permission record should return NOT_YET_EFFECTIVE.
- Observed: evaluator returned SCHEMA_UNSUPPORTED; test_permission_gate.py::test_09_future_permission_denies failed in both runs.
- Confidence: VERIFIED for the repeated assertion failure; SUPPORTED for the hypothesis that fixture schema/version or validation ordering is wrong.
- Affected layer: permission-gate evaluator test/fixture, not selector.
- Dataset/config/code SHA-256: not available in workflow logs; workflow head SHA 56a0dfb8ce76c1cdd3c8375a83aaf89642ee45b5.
- Test: validate fixture schema independently, then check temporal reason precedence using a valid future-dated record.
- Acceptance: valid schema + future effective date yields NOT_YET_EFFECTIVE; malformed/unsupported schema still denies; zero network and output side effects for DENY.
- Expected artifact: qa/results/part15_permission_gate_regression_20261224.json.
- Status: OPEN / NOT_FIXED; no code changed.

## PW-LSN-20261223-002 — Direct collector test path absent from workflow checkout
- Date/cutoff: 2026-12-23; offline test runs 51374811344 and 51374749321.
- Expected: direct invocation reaches collector guard and exits 77 before output/network.
- Observed: collector/nse_backfill_57.py was absent from checkout; Python exited 2, so the guard was not tested.
- Confidence: VERIFIED for missing path in that checkout; root remediation UNKNOWN pending branch/scope review.
- Affected layer: offline test checkout/coverage, not selector.
- Dataset/config/code SHA-256: not available in workflow logs; workflow head SHA 56a0dfb8ce76c1cdd3c8375a83aaf89642ee45b5.
- Test: resolve exact branch/file mapping and rerun offline-only test after authorization.
- Acceptance: test reaches the intended collector guard and exits 77 before network/output, or is explicitly marked NOT_APPLICABLE with documented scope.
- Expected artifact: qa/results/part15_direct_collector_checkout_parity_20261224.json.
- Status: OPEN / NOT_FIXED; no code changed.

## Carry-forward existing lessons
- Forward-label/session-spine, PIT identity, missing decision trace and post-cutoff news lessons remain OPEN/BLOCKED as recorded in prior registers.
- No duplicate lesson created for those existing issue families.
- No success pattern is promoted to a predictive rule; matured independently reconciled candidate outcomes are not available.
