# PRECISION-WIRES Research Verification 106 — Part-81
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: Fixed Rolling Backtest & Continuous Improvement Rule — static implementation-to-contract audit, no-lookahead/session-spine gate, and cost-aware replay approval boundary.

## 1. Mandatory continuity preflight / prior PASS reuse
- Re-read current Master Continuity Ledger through Part-80, Part-80 report/QA/manifest, Part-79 source triage, Part-78 exact 2,767/2,803 join, Part-57 metric contract, Part-89 Forward-Label V2 specification, Part-90 independent review, and the existing Daily Historical Rolling Backtest Performance Acceptance Contract.
- Library search rechecked Part-34 identity crosswalk and Part-35 rename audit; reused exact prior results. No Engine A–E, CORE-672, selector, ranking, Part-78 exact join, 200-session rebuild, or repeated completed PASS.
- Current repository source hashes inspected:
  * pipeline/walk_forward_backtest.py SHA/blob: d085f7a2d35a88b4c4eaba65144a429a06961b09
  * pipeline/v11_3_cost_aware_backtest.py SHA/blob: 32b556717dab70d0b37de69a6e3d98105edd1702
  * research/part57_metric_contract.py SHA/blob: 79dfffd626f3a6c366a863e3bc2278b1900db0d1
  * V11.4 Forward-Label V2 spec SHA/blob: c445b4f115a93d75dc9745790c76d7bbd9a0e145
  * V11.4 independent review SHA/blob: e176345a7e48171e4a46036db945b0ca0850fb42
  * Daily rolling acceptance contract SHA/blob: 92c5f46bda07277f5d0529ab24b17aa307b61dba

## 2. High-impact finding — V11.4 forward-session construction
Static review of the current committed V11.4 script confirms:
- future_outcomes() groups only by SYMBOL and constructs H+1/H+3/H+5 with per-symbol shift(-1) and rolling(h, min_periods=1).
- This does not explicitly join each cutoff to the next h dates on a canonical exchange-wide session spine.
- If a security has a missing middle session, a later observed row can slide into the next per-symbol row position. That can change the intended T+1...T+h window.
- min_periods=1 permits a partial future window to produce a numeric excursion. The main path's global last-five-date cutoff exclusion is not, by itself, proof that every security has all h expected, identity-matched session observations.
- Therefore the committed code does not demonstrate compliance with the V2 specification's exact next-session mapping, missing-middle-session non-compression, and MATURED_VALID-only denominator rules.
- Classification: HIGH-IMPACT / 100 of 100 / CONTRACT-TO-CODE GAP. This is a static source finding, not a fresh runtime backtest or an assertion that every historical metric is wrong. Affected performance claims remain quarantined until row-level repair/reproduction proves otherwise.
- The V2 specification and its 12/12 independent document review are prior PASS at document level only. They do not certify code, data, labels, or performance.

## 3. Source-vintage and cutoff availability
- Existing canonical panel: 502,866 rows, 200 date labels, 01-Feb-2026 through 20-Nov-2026. Reused, not rebuilt.
- Part-79/80 record the panel's original source receipt/publication timestamps as UNKNOWN. Current feature script computes same-date close/volume/delivery-derived features; a valid signal cutoff must therefore be explicitly post-close and the raw source availability/publication vintage must be no later than that cutoff.
- Retrieval time alone cannot establish historical publication availability. Revised data must retain separate vintage records and must not be backdated into earlier cutoffs.
- Dated active/eligible membership and historical per-session ISIN continuity remain UNKNOWN/BLOCKED. A single 20-Nov anchor master cannot establish daily historical membership or continuity.
- Source-vintage, membership, identity and session-spine gates remain NOT PASS; the 2026 annual rolling backtest remains NOT READY.

## 4. V11.3 cost-aware replay — code exists, approval gate remains
Static review of pipeline/v11_3_cost_aware_backtest.py confirms it hard-codes/assumes:
- 0.22 percentage-point total round-trip cost deducted once;
- entry at next global session OPEN;
- stop-loss at -3%;
- target by intraday HIGH touch;
- stop-first on same-bar ambiguity;
- horizon-final-session CLOSE if neither stop nor target hits;
- slippage/market impact not modelled.
The script checks symbol/date uniqueness, next global dates, symbol-row presence and OHLC validity. However, its manifest does not establish per-row source publication/vintage, date-aligned PIT membership, historical ISIN continuity or corporate-action adjustment provenance. Its row SOURCE_FILE is a path; SOURCE_ROW_OR_KEY is a generated symbol/date string, not an independently verified raw source-row locator.
The existing V11.3 research contract states G0 entry/exit/stop/circuit/overlap/sizing assumptions require explicit user approval. No such approval is evidenced in the inspected project records. Thus script existence is not authorization; do not run/accept net-performance metrics or call the replay validated. G0 remains BLOCKED / NOT_AUTHORIZED.

## 5. Metric contract and scorecard separation
- Part-57 research-only metric utility focused regression: 4/4 PASS; reused, not rerun.
- Original Run #553 JSON/CSV parity remains FAIL/OPEN; V11.4 remains NOT_VALIDATED.
- Keep three separate scorecards: V11.4 behavioural labels, V11.3 executable-style replay (only after G0 approval and full validation), and GCR (only after aligned macro/sector/stock vintages and matured outcomes).
- H+1/H+3/H+5 immature outcomes remain censored/UNKNOWN and outside denominators. H+3 state calibration floor remains at least 50 fully matured observations per state. Annual reports must be 2026 first, then 2025, 2024 and earlier; publish each year before advancing, with same-protocol baseline comparisons and validated improvements only.

## 6. Part-81 acceptance matrix
- Continuity preflight / prior PASS reuse: PASS.
- Static V11.4 code-to-V2 session-spine/maturity compliance: NOT PASS / HIGH-IMPACT GAP.
- Canonical source vintage / publication availability: UNKNOWN / BLOCKED.
- Dated active membership / historical ISIN continuity: UNKNOWN / BLOCKED.
- V11.4 forward-label V2 document coverage: PRIOR PASS 12/12, document-level only.
- Part-57 metric contract tests: PRIOR PASS 4/4, reused only.
- Original Run #553 JSON/CSV parity: FAIL/OPEN.
- V11.3 G0 execution approval: BLOCKED / NOT AUTHORIZED.
- 2026 fixed annual rolling backtest: NOT READY; no performance claim.
- Production release: NOT AUTHORIZED.

## 7. Next bounded high-impact action
Priority 100/100: once the user explicitly authorizes isolated research-only V2 implementation, first reproduce the known H+5 613-vs-616 discrepancy from immutable Run #416/Run #553 source artifacts; then implement canonical exchange-session joins, exact h-session maturity states and leakage tests in a non-production research branch only. Before approval, do not modify code or dispatch workflows. In parallel, recover exact Part-34 PIT archive bytes and original source receipts; do not substitute the rejected Part-77 payload. Keep V11.3 G0 execution assumptions pending explicit user approval.

Decision: PART81_STATIC_AUDIT_CONFIRMS_V11_4_SESSION_SPINE_AND_PARTIAL_MATURITY_GAP__SOURCE_VINTAGE_AND_PIT_IDENTITY_BLOCKED__V11_3_G0_NOT_AUTHORIZED__2026_BACKTEST_NOT_READY__NO_PRODUCTION_CHANGE

₹0 spend. Free official sources only. No synthetic rows, fabricated timestamps, guessed mappings, forward-fill or proxy substitution. No workflow dispatch, no production code changes. Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged. UNKNOWN is neither PASS nor FAIL.
