# V11.3(A) Source-to-Acceptance Crosswalk — Part-23
Date: 2026-12-15 (Asia/Kolkata)
Scope: documentation-only, read-only source audit of Engine A evidence lineage.
No production code, selector, ranking, thresholds, CORE-672, Engine A–E logic, data, or workflows were changed or run.

## Continuity boundary
The supplied Part-22 screenshot records Mandatory Continuity Preflight PASS, Engine Ownership Audit PASS, Duplicate Work Classification PASS, V11.3(A) Code Existence VERIFIED, Engine A Performance Acceptance NOT ACCEPTED, and Repository unittest NOT RUN. It identifies the next task as a source-to-acceptance crosswalk for ENERGY, LEAD_TIME, Historical 20% DNA, and matured 20% H+5 outcome. The screenshot's Part-22 commit/ledger read-back is not independently reconciled to the currently readable default-branch ledger in this audit; the default-branch ledger still says last reconciled 2026-12-05. No attempt was made to overwrite that ledger or repeat Part-22 work.

## Crosswalk findings

| Acceptance item | Current source lineage found | Evidence status | Acceptance result |
|---|---|---|---|
| ENERGY | `pipeline/walk_forward_backtest.py` derives ENERGY from RET5, RS5 and RVOL20; `pipeline/v11_3_abcd_e.py` consumes the resulting value. | Formula exists in source. | Code existence verified; source-vintage/row-level reproduction not performed. |
| LEAD_TIME | `pipeline/v11_3_abcd_e.py` calculates `clip(50 + (RVOL20-1)*15 + (CLOSE/EMA20-1)*500, 0, 100)`. Engine A flag is `ENERGY >= 60 and LEAD_TIME >= 60`. | Formula and threshold found in source. | Code existence verified; no independent numerical recomputation or performance acceptance. |
| Historical 20% DNA | Walk-forward diagnostic mapping references `row.get("DNA_SCORE", np.nan)` for `HISTORICAL_20DNA`. No producer/calculation for `DNA_SCORE` was located in the inspected source. | Consumer reference only; producer not evidenced. | UNKNOWN / NOT ACCEPTED. |
| 20% H+5 matured outcome | Walk-forward labels are built by `shift(-1).rolling(h, min_periods=1).max()` over each symbol's HIGH_PRICE series. | Source formula inspected. | NOT ACCEPTED: rolling is trailing after shift, so it is not a clean forward T+1..T+h window; min_periods=1 also permits partial windows. A matured H+5 claim cannot be accepted from this implementation. |

## CORE-672 diagnostic limitation
`pipeline/diagnostics_672.py` defines 56 steps × 12 filters, but for most steps it feeds the same row-level `base = nanmean(ENERGY, LEAD_TIME, scaled RVOL20)` into the state classifier. The explicit 672-column shape therefore exists, but the inspected implementation does not demonstrate 672 independent, step-specific evidence calculations. Catalyst/live categories are explicitly UNKNOWN in this generator. This is a diagnostic implementation limitation, not a reason to rebuild CORE-672 in this part.

## Decision
- Part-22 completed PASS/VERIFIED items remain preserved and were not repeated.
- ENERGY and LEAD_TIME: source formulas located; numerical/row-level reproduction remains NOT RUN.
- Historical 20% DNA: UNKNOWN because the inspected source only reads `DNA_SCORE` and no producer was located.
- 20% H+5 matured outcome: NOT ACCEPTED pending a separately reviewed forward-window label correction and exact cutoff maturity audit.
- Engine A Performance Acceptance: NOT ACCEPTED.
- Repository unit tests: NOT RUN.
- No PR merge, production integration, selector/ranking change, data fabrication, external contact, paid source, or workflow dispatch.

## Next bounded action
On a separately scoped research-only change, validate a true forward H+5 window on retained eligible rows, exclude immature cutoffs (do not use partial windows), establish a traceable Historical 20% DNA producer or retain UNKNOWN, then run only the targeted offline regression tests and reconcile row-level denominators. Preserve the current production selector and all frozen invariants.
