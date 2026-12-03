# GCR Overlay 35-Factor Registry & H+1/H+3/H+5 Backtest — Design-to-Research Gap Audit
Date: 2026-12-03 (Asia/Kolkata)
Source: Library PDF "Global Capital Rotation Overlay — 35-Factor Registry ও H+1 H+3 H+5 Backtest Design.pdf" (v0.1, 11 pages, dated 2026-12-03).
Scope: research-only design reconciliation. This report does not claim data ingestion, backtest execution, performance, or production integration.

## 1. Source document's own status
The PDF explicitly states on page 1 that it is a design/source contract, that no raw data has yet been loaded and no backtest has been run, and that endpoint/release-lag fields must be verified from official sources at first ingestion. Its acceptance criteria are therefore prospective, not evidence of completed implementation.

## 2. Document requirements to preserve
A. Registry: immutable F01-F35 identifiers; group/name; unit/scale; primary and secondary official sources; dataset/endpoint; native frequency; observation date/timezone; release lag; available_at; append-only vintage policy; transform; predeclared sign; missing policy (bounded forward-fill then NaN+flag, never backfill); quality checks; license note; VERIFIED/TO_VERIFY/BLOCKED status.
B. Raw provenance: raw/{source}/{dataset}/{vintage_date}/{file} plus manifest fields url, fetch_ts, sha256, bytes, http_status, parser_version. Raw bytes must never be edited.
C. PIT: signal at India close 15:30 IST may use only observations available by then; vintage as published at that historical time; distinct US and NSE calendars; H in NSE trading days; US Treasury close available from India D+1 morning; NSDL daily FPI only from T+1; AMFI monthly only after publication; no look-ahead.
D. Horizons and execution: H+1, H+3, H+5 Nifty 50 TRI and NSE sector indices; sector excess over Nifty and stock excess over sector; signal at t close, entry t+1 open; same-close only sensitivity.
E. Scoring: factor transforms incl rolling 252-day z-score and ±3 winsorisation; sign-adjusted group means; seven-group equally weighted baseline; optimised weights only inside walk-forward; regime tags using US real-yield and DXY terciles plus FPI 20-day trend.
F. Validation: expanding walk-forward, training >=5 years, six-month test blocks, >=5-session purge/embargo; Spearman IC per factor and horizon, hit-rate, quintile spread, regime IC; Newey-West HAC lag >= H; cost-aware return, max drawdown, turnover; 35x3=105 tests, BH FDR q=0.10 and Deflated Sharpe; Nifty buy/hold, >=1000 permutation random signals, and FPI-only baselines.
G. Ablation/transmission: seven leave-one-group-out and seven single-group runs; F03, F16/F17 and F32 stress removals; +1-day availability-lag sensitivity; specified subperiods; macro→sector lag 0–5 with beta/lead-lag; sector→stock only after Stage 1 FDR pass, membership weights, liquidity, F31 delivery, F20 sector FPI allocation and point-in-time constituents.
H. Operations/acceptance: freshness HOLD on stale data; F16/F26 reconciliation; schema/header/unit drift stop; idempotent hash reproducibility; missingness/gap/fill report; native frequency/calendar checks; all 35 fully populated with no TO_VERIFY; complete manifest/checksum; zero available_at violations; positive OOS FDR-adjusted and cost-adjusted evidence in at least one horizon (otherwise negative result); publish ablation/subperiod results.

## 3. Reconciled implementation status from available continuity evidence
- 35-factor coverage is not proven. Earlier project audit recorded 35 groups mapped, 0/35 fully covered, 31 partial, and 4 not connected (F21/F30/F33/F34). A separate record notes source-to-field closure remains incomplete.
- Prior GCR records explicitly leave synchronized historical panel, relative-attraction validation, sector-to-stock transmission, and H+1/H+3/H+5 event study / production-parity rolling backtest NOT DONE or UNKNOWN.
- Official source semantics work exists for FPI/DII and global-to-India crosswalk, but documentation is not equivalent to raw historical vintage ingestion or model-ready implementation.
- The continuity ledger (last reconciled 2026-11-23) records Macro-Geo P0 at 6/8, USD/INR and final FPI/DII daily history gaps, strict Hard Gate BLOCKED, and candidate_release_allowed=false.
- Ledger's later nightly review states GCR UNKNOWN/BLOCKED; no accepted GCR market-response panel. The existing V11.3 cost-aware replay is separately NOT_AUTHORIZED; do not conflate it with this research-only overlay study.
- The PDF's page 10 source updates add important version/timing constraints: Treasury real/par series start-date limits; FBIL/RBI splice; NSDL provisional vs custodian vintages; NSE legacy bhavcopy→UDiFF parser support; AMFI SIP gross vs net distinction; EIA WPSR timing; World Bank vintage archives; RBI weekly reserves still TO_VERIFY. These require explicit registry fields and gates, not assumptions.
- Current Peru country/product work is independent of the 35-factor overlay and does not satisfy any factor/backtest acceptance item.

## 4. Gap conclusion
No defensible claim can be made that the PDF has been fully applied. Registry/source closure is PARTIAL; full point-in-time vintage panel is NOT_ACCEPTED; H+1/H+3/H+5 overlay backtest is NOT_RUN/UNKNOWN; ablation, FDR/HAC, cost model, sector-to-stock transmission and full operational acceptance are NOT_ACCEPTED. No performance claim or completion percentage is assigned.

## 5. Added research work order (research-only; ordered, fail-closed)
1. Create canonical F01-F35 registry CSV/Parquet and schema validator with every required field. Preserve IDs and any prior project factor definitions; reconcile the PDF's proposed factors against the existing master list before changing names or semantics.
2. For each factor, capture official primary/secondary source evidence, endpoint, terms/license, native frequency, units, timezone, release lag, available_at, vintage and start/end coverage. Unresolved fields remain TO_VERIFY/BLOCKED and block that factor's ingestion.
3. Build append-only raw archive and manifest with SHA-256, byte count, fetch timestamp, HTTP status and parser version. No synthetic rows, inferred timestamps, proxy promotion or raw edits.
4. Implement PIT alignment and source-specific vintage rules, separate NSE/US calendars, bounded forward-fill only where explicitly allowed, NaN+flag thereafter, never backfill. Add zero-violation look-ahead tests.
5. Build synchronized daily factor/sector/stock panel only from accepted permitted official inputs. Missing factors remain UNKNOWN; do not silently shrink or renormalize the seven-group baseline without a predeclared rule.
6. Once panel and labels pass, run H+1/H+3/H+5 expanding walk-forward with >=5-year train, six-month test, purge/embargo >=5 sessions, t-close signal and t+1-open entry. Keep same-close as sensitivity only.
7. Report per-factor/per-horizon IC, hit-rate, quintile spread, regime IC; HAC standard errors; BH q=0.10 across all 105 tests; Deflated Sharpe; costs, drawdown and turnover; compare Nifty buy/hold, >=1000 permutation signals and FPI-only baseline.
8. Run all ablations, lag sensitivity and specified historical subperiods. Then Stage 1 macro-to-sector. Stage 2 sector-to-stock remains blocked unless Stage 1 passes FDR and point-in-time membership/liquidity/delivery/sector-FPI inputs are valid.
9. Add operational tests: freshness HOLD, F16/F26 reconciliation, schema drift stop, idempotency, missingness, frequency/vintage, holiday/calendar validation. Produce evidence bundle and acceptance report.
10. Only after all PDF acceptance criteria are met may the overlay be called accepted. Negative/insignificant results must remain negative; no forced positive claim.

## 6. Non-negotiable boundaries
₹0 spend; free official sources only; no external contact without explicit approval; no unauthorized scraping; no synthetic data; UNKNOWN neither PASS nor FAIL. Research-only: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A-E and IPO-PLX V2.0 unchanged. No PR merge, production integration, automatic trade trigger or candidate-release permission. Keep workflow bounded to <=10 minutes where feasible; split work into small auditable tasks.

## 7. Acceptance snapshot
35-factor full VERIFIED: NOT ACCEPTED.
Raw archive/manifests: NOT ACCEPTED.
PIT historical panel: NOT ACCEPTED.
H+1/H+3/H+5 backtest: NOT RUN / UNKNOWN.
FDR/HAC/Deflated Sharpe/cost metrics: NOT RUN / UNKNOWN.
Ablation/subperiod: NOT ACCEPTED.
Sector-to-stock transmission: BLOCKED.
Operational acceptance: NOT ACCEPTED.
Overall GCR: NOT COMPLETE / NOT CERTIFIED.
