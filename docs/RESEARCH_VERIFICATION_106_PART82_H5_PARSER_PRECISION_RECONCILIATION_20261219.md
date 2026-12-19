# PRECISION-WIRES Research Verification 106 — Part-82
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: Fixed Rolling Backtest — original Run #416 and Run #553 H+5 count discrepancy forensic reconciliation. Read-only artifact audit; no code or production change.

## 1. Mandatory continuity preflight and prior-work reuse
- Re-read current Master Continuity Ledger through Part-81, Part-81 report/QA/manifest, the Daily Historical Rolling Backtest Acceptance Contract, Part-57 metric contract, Part-63 Run #553 exact-Decimal sidecar report, Part-69 target/horizon grid, and original Run #416 nightly report.
- Library search recovered the original Run #416 and Run #553 H+5 mismatch record, Part-35 identity QA and recovered-work verification index. Part-63's prior Run #553 exact-Decimal work is reused; no duplicate sidecar or tests were created.
- Reused exact original GitHub Actions artifacts: Run #416 ID 44744602064 / artifact 14632139339; Run #553 ID 50098090645 / artifact 17138800063. Both ZIPs were independently downloaded and verified in this part.
- No Engine A–E/CORE-672 rerun, 200-session rebuild, NSE collection, workflow dispatch, V2 implementation or production modification.

## 2. Original artifact integrity
| Item | Run #416 | Run #553 |
|---|---|---|
| Workflow run ID | 44744602064 | 50098090645 |
| Artifact ID | 14632139339 | 17138800063 |
| ZIP entries | 25 | 25 |
| ZIP SHA-256 | b12ea634f24af8241ee9a901635dd743195f4b8a3a1511cc2ffe3c3246282082 | b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd |
| Dataset SHA-256 | d6810409dbd800e5146e08a1eb1e8b48207354461876acb62cbb2f656fba51db | bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd |
| Prediction CSV SHA-256 | 8ed2d51044373c300ecc5f64e3103b246217794af849f494d80629c967195256 | 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227 |
| Metrics JSON SHA-256 | 7f6fa6895c736798368411ab9963ea4ef2680ad663ef57f770925958d00a8482 | 51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a |
| Prediction rows | 3,000 | 3,000 |
Both ZIP archives passed integrity testing with 25 entries and no corrupt members.

## 3. H+5 mismatch reproduction and exact cause
Original metric code computes H+5 hits from in-memory `FUT5_HIGH_PCT >= 20`. The metrics JSON was derived from that in-memory numeric value. The row-level CSV contains enough decimal digits to preserve the actual value, e.g. `19.999999999999996`.

A normal `pandas.read_csv()` using the default float parser reads this decimal as `20.0` on the current runtime. That parser conversion creates false threshold hits. `pandas.read_csv(..., float_precision="round_trip")` and exact `decimal.Decimal` parsing preserve the value below 20.

| H+5 comparison | Run #416 | Run #553 |
|---|---:|---:|
| JSON precision × 3,000 rows | 613 | 563 |
| Default pandas CSV parse, `>=20` | 616 | 568 |
| Round-trip float parse, `>=20` | 613 | 563 |
| Exact Decimal CSV parse, `>=20` | 613 | 563 |
| Default-parser false threshold crossings | 3 | 5 |
| Missing selected-key recomputations | 0 | 0 |

### Exact false-positive parser rows
Run #416:
- 2026-09-25 / REPRO
- 2026-10-29 / AVANCE
- 2026-10-29 / ANNAPURNA

Run #553:
- 2026-09-25 / REPRO
- 2026-10-20 / REPL
- 2026-10-26 / KRIDHANINF
- 2026-10-29 / AVANCE
- 2026-10-29 / ANNAPURNA

Independent recomputation from each original artifact's processed OHLC panel yields `19.999999999999996` for every listed key, not 20. Exact Decimal comparison therefore excludes all of them, agreeing with the original metrics JSON. This reproduces the parser-specific discrepancy on both original archives.

## 4. Root-cause decision
- H+5 613-vs-616 on Run #416: RESOLVED — default CSV float parsing rounded three below-threshold values upward on read.
- H+5 563-vs-568 on Run #553: RESOLVED — same parser behavior for five below-threshold values; Part-63 had already independently established exact-Decimal 563 and is reused.
- The CSV bytes themselves retain the decimal digits; do not describe this as CSV file corruption or as a `>=` versus `>` business-rule change.
- Safe consumer rule: use exact Decimal tokens for threshold labels or a verified round-trip float parser; never count threshold hits after default low-precision parsing.
- The H+5 hit-count mismatch alone is no longer an open defect for these two artifacts.

## 5. Remaining parity and performance blockers — not waived
- Part-63 established that Run #553 original JSON precision matches exact-Decimal row-level outcomes for the three target cells. However, its original JSON recall and base-rate denominators disagree with the exported eligible universe; that separate denominator/population parity defect remains FAIL/OPEN.
- Part-57's research-only metric utility focused tests remain historical 4/4 PASS; Part-63's Run #553 exact-Decimal sidecar and 5/5 focused local tests remain prior evidence. They are not re-run here.
- V11.4 remains BLOCKED / NOT_ADMISSIBLE: the symbol-local `shift(-1)` plus rolling partial-window label construction still does not establish exact exchange-wide T+1..T+h session joins and complete maturity. Part-82 does not fix or validate those labels.
- Source publication vintage, dated active membership and historical ISIN continuity remain UNKNOWN/BLOCKED.
- V11.3 cost-aware replay remains NOT_AUTHORIZED / NOT_RUN; G0 assumptions remain pending explicit approval. GCR remains UNKNOWN/BLOCKED.
- No performance rate or prospective 2%–20% mover claim is promoted by this forensic parser finding.

## 6. Part-82 acceptance matrix
- Continuity preflight and prior PASS reuse: PASS.
- Run #416 original ZIP SHA-256: PASS.
- Run #553 original ZIP SHA-256: PASS.
- Run #416 H+5 exact Decimal / JSON count parity: PASS (613).
- Run #553 H+5 exact Decimal / JSON count parity: PASS (563), prior Part-63 evidence independently rechecked.
- Parser root cause reproduced on both artifacts: PASS.
- Original Run #553 recall/base-rate denominator parity: FAIL/OPEN.
- V11.4 forward-session/maturity gate: NOT PASS / BLOCKED.
- V11.3 G0 replay approval: NOT AUTHORIZED.
- Annual fixed rolling backtest acceptance: NOT READY.
- Production release: NOT AUTHORIZED.

## 7. Next bounded high-impact action
Priority 100/100: audit and isolate Run #553 original JSON recall/base-rate denominator population mismatch against the exact eligible-universe export, reusing Part-63's exact-Decimal sidecar and its original input hashes. Identify the JSON producer's denominator source and prove integer denominator conservation without changing the production pipeline. Separately, wait for explicit user authorization before any isolated Forward-Label V2 implementation; do not dispatch workflows.

Decision: PART82_H5_613_VS_616_AND_563_VS_568_MISMATCH_RESOLVED_AS_DEFAULT_PANDAS_FLOAT_PARSER_ROUNDING__RUN416_RUN553_EXACT_DECIMAL_COUNTS_MATCH_JSON__RUN553_RECALL_BASE_RATE_DENOMINATOR_PARITY_STILL_OPEN__V11_4_SESSION_SPINE_BLOCKED__NO_PRODUCTION_CHANGE

₹0 spend. Free official sources only. No synthetic rows, fabricated timestamps, guessed mappings, forward-fill or proxy substitution. No workflow dispatch, code change, or production modification. Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged. UNKNOWN is neither PASS nor FAIL.
