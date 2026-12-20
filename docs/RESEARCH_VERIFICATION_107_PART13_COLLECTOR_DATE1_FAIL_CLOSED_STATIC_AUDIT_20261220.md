# PRECISION-WIRES V11.3 — Research Verification 107, Part-13
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Read-only static audit of NSE raw collector, raw-file validators, session builder and dataset QA. This is a code-contract audit only; no NSE data was requested, downloaded, processed or used in a simulation.

## Decision
`PART13_COLLECTOR_DATE1_VALIDATION_HAS_FAIL_OPEN_PATHS__KNOWN_SESSION_SPINE_DEFECT_RECONFIRMED__NO_CODE_OR_WORKFLOW_CHANGE__JAN2026_BACKTEST_BLOCKED`

## 1. Continuity preflight and PASS reuse
- Re-read the latest Master Continuity Ledger, Part-12 report/QA, Part-10 exact-session label contract and Part-11 Run #416 parser reconciliation from GitHub.
- Targeted Library search found prior Part-27 raw archive DATE1 root-cause audit, Part-81 static backtest audit and Part-94 raw-session recovery. Reused their established findings; did not repeat the 188/200 holiday audit, Part-11 613-hit parser reconciliation, Engine A–E or CORE-672 work.
- Part-12 permission gate remains unresolved. Current official NSE Terms of Use was rechecked: it prohibits systematic/automated data collection and use of website content for gaming, virtual trading or simulation. No permission request/contact was made; no collection or backtest was run.
- The January-2026 Week-2 frozen 30-session scope remains unchanged.

## 2. New high-impact refinement — collector DATE1 fail-open path
Current default-branch source identities:
- `collector/nse_download.py`: Git blob SHA-1 `1450b0ad5f577187c426f4be42cf9e65fce1d816`.
- `collector/build_200_sessions.py`: Git blob SHA-1 `a5677a5f3d8a32f20e2e97a6593269f1127eb1d8`.
- `qa/validate_dataset.py`: Git blob SHA-1 `35bc5d1961fe726ccb005751f4de1ce4d3b20ae5`.
- `pipeline/walk_forward_backtest.py`: Git blob SHA-1 `d085f7a2d35a88b4c4eaba65144a429a06961b09`.

Static observations from `collector/nse_download.py`:
1. `normalize_udiff()` only rejects a date mismatch when `expected_date` is set **and** `source_dates` is non-empty. If source date fields are all absent/unparseable, the mismatch guard does not reject the payload.
2. After that guard, blank `DATE1` values are replaced with the requested filename stamp: `df["DATE1"].astype(str).replace({"": stamp})`. This manufactures a requested-date label where the source supplied no usable date evidence.
3. `validate_full_delivery(content, expected_stamp)` accepts an `expected_stamp` argument but never reads or compares a source DATE1/date column to it. It validates a 100-row sample of schema and selected numeric/delivery fields only.
4. `validate_legacy()` validates selected columns and positive close values but does not require or reconcile a source trade-date field.
5. Cached files are accepted through `validate_legacy(target.read_bytes())`, again without checking filename date against embedded DATE1.

Static observations from `collector/build_200_sessions.py`:
- The processed `DATE` is assigned from the filename stamp, not independently derived and checked against the raw file's embedded `DATE1`.
- Rows are then deduplicated on `SYMBOL+DATE`; this can hide repeated prior-session payloads under different requested filenames rather than preserving the date conflict as UNKNOWN/FAIL.

Static observations from `qa/validate_dataset.py`:
- QA counts `sessions.txt` lines and raw filenames; it checks duplicate `SYMBOL+DATE` and basic OHLC/delivery constraints.
- It does not reconcile every requested date to raw embedded DATE1, require unique valid exchange sessions, or prove holiday/special-session semantics. A structural PASS therefore cannot prove date-semantic PASS.

**Interpretation:** This refines the already-known Part-27 root cause; it is not a new independent discovery that the collector lacks DATE1 validation. The new precise bypass is that missing/unparseable source dates can pass the UDiFF path and then be replaced by the requested stamp. No payload was used to demonstrate the bypass; it is established by static control-flow inspection only.

## 3. Automated-collection compliance gate
The same collector source contains a `requests.Session`, bootstrap requests to NSE pages, a date loop over a configurable lookback, generated archive URL templates, retry logic and direct GETs. This is an automated collection mechanism in code. It was **not executed** in Part-13. In light of the current NSE Terms of Use, do not dispatch workflows or run this collector against NSE website endpoints unless appropriate authorization/use permission is established. The existing project invariant against external contact remains in force; no contact was made.

## 4. Forward-label defect — reuse, not duplicate work
The already-known `future_outcomes()` defect remains in source blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`:
- Per-symbol `shift(-1)` plus `rolling(h, min_periods=1)` is not an exchange-wide exact T+1…T+h join.
- A missing middle symbol-session can compress the horizon; partial future windows can yield numeric labels.
- Future-close outcome is the maximum future close, not the separately specified terminal T+h close.
- This is carried forward from Part-10/Part-81/Part-27 prior work; no reimplementation or new runtime replay.

## 5. Required fail-closed acceptance contract (specification only)
Before any future code patch or simulation:
1. Require source trade-date field(s) for every raw payload; missing, blank, mixed or unparseable dates => reject/UNKNOWN, never substitute filename stamp.
2. Require every source DATE1/TradDt value to equal the requested date; a date mismatch or multiple source dates => hard reject.
3. Bind filename date, manifest date, embedded source date and exchange calendar session to one exact identity; duplicate prior-session bytes under a holiday label must remain a semantic failure.
4. Cached-file reuse must re-run exact date/hash/schema checks, not the weak legacy validator.
5. Builder must derive its date only after source-date parity passes; it must not overwrite source identity with filename date.
6. QA must reconcile every raw file, manifest entry, source date, unique exchange session, holiday/special-session calendar and processed DATE; enforce population conservation and explicit UNKNOWN.
7. Forward labels must map to exact next exchange sessions; missing symbol-session evidence => UNKNOWN/CENSORED; H+1/H+3/H+5 require complete horizons; high-touch and terminal-close outcomes remain separate.
8. Training labels must be fully matured strictly before cutoff; cutoff-available PIT SYMBOL+SERIES+ISIN and source-vintage gates must pass.
9. Keep CSV/JSON counts and thresholds Decimal/round-trip consistent, including Part-11's 613 H+5 resolution.
10. Synthetic fixtures may be used only in isolated network-free unit tests; never as research observations or backtest data.

No implementation or test was authorized/performed in Part-13. These are acceptance requirements, not a claim of code repair.

## 6. Status
| Gate | Part-13 status |
|---|---|
| GitHub continuity + Part-12/10/11 read-back | PASS |
| Library prior-audit search | PASS; prior work reused |
| Collector source static review | COMPLETED |
| DATE1 fail-closed enforcement | NOT PASS / STATIC GAP |
| Builder filename-vs-source date parity | NOT PASS / STATIC GAP |
| Dataset semantic-session QA | NOT PASS / STATIC GAP |
| Exchange-wide exact-session forward labels | NOT PASS / KNOWN OPEN |
| NSE automated-collection permission | UNRESOLVED; collector NOT RUN |
| Jan-2026 raw originals | 0/30 |
| PIT MII/ISIN continuity | NOT ESTABLISHED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%-20% mover accuracy | UNKNOWN / NOT ACCEPTED |

## 7. Part-13 conclusion and next permitted work
**Conclusion:** Part-13 identifies a concrete fail-open date-validation path that could relabel undated UDiFF rows using the requested filename date. It also confirms that the builder and QA do not independently close the source-date/unique-session gap. No data was collected, no source file changed, and no test/backtest ran.

**Next high-impact step:** prepare a separately reviewed, network-free unit-test specification/patch plan for fail-closed date validation and exact-session labels, but do not modify the production collector or run any NSE acquisition until the permission gate is resolved and implementation is separately authorized.

## 8. Invariants
₹0 spend; no paid API, external contact, NSE request/download, workflow dispatch, merge or production integration. No guessed URLs, synthetic research rows, fabricated timestamps, filename-date substitution, forward-fill or proxy substitution. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.

## Sources
- Official NSE Terms of Use: https://www.nse.in/static/nse-terms-of-use
- Prior Part-27 raw archive DATE1 audit; Part-81 static backtest audit; Part-10 exact-session label contract; Part-11 Run #416 reconciliation; Part-12 permission gate (all re-read/reused).
