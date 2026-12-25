# RV131 — UDiFF CSV.GZ Conformance & Isolated Regression Tests (11-Dec-2026)

## Scope
Research-only review of the NSE UDiFF format workbook saved in Library as **UDiFF Trade and Bhavcopy File Formats - 30 Jun 2026.xlsx** and the current strict CM validator. No data acquisition, production integration, or broad workflow dispatch.

## Source-backed format findings
The workbook's **File Nomenclature** sheet specifies BhavCopy member names ending in `.csv.gz`, including:
- `BhavCopy_NSE_CM_0_0_0_YYYYMMDD_F_0000.csv.gz`
- Equivalent segment naming examples for FO, CD and CO.
It identifies the website source for CM BhavCopy as the NSE All Reports page.

The workbook's **Bhavcopy File Format** sheet specifies 34 ordered ISO-tag columns. The validator's `EXPECTED_HEADERS` list was checked against the 34 tags and retains the documented order:
`TradDt, BizDt, Sgmt, Src, FinInstrmTp, FinInstrmId, ISIN, TckrSymb, SctySrs, XpryDt, FininstrmActlXpryDt, StrkPric, OptnTp, FinInstrmNm, OpnPric, HghPric, LwPric, ClsPric, LastPric, PrvsClsgPric, UndrlygPric, SttlmPric, OpnIntrst, ChngInOpnIntrst, TtlTradgVol, TtlTrfVal, TtlNbOfTxsExctd, SsnId, NewBrdLotQty, Rmks, Rsvd1, Rsvd2, Rsvd3, Rsvd4`.

For CM, the workbook marks 22 fields as populated/required, including `FinInstrmNm` and `SttlmPric`. The CM required-field list now enforces both; `SttlmPric` is also included in non-negative numeric validation. Fields shown as blank for CM in the workbook are not newly made mandatory.

## Validator changes
- Member-name matcher accepts the documented `.csv.gz` extension and retains `.csv` compatibility for the previously observed sample.
- ZIP members ending in `.csv.gz` are gzip-decompressed before UTF-8/CSV/schema validation.
- Invalid gzip payloads fail closed with `invalid_gzip_member`.
- Plain `.csv` compatibility members are explicitly surfaced as warnings, not silently treated as the documented compressed member format.
- CM-required fields include `FinInstrmNm` and `SttlmPric`; settlement price is checked as a non-negative numeric field.
- Requested-date gate from RV130 remains active.

## Regression verification
- Added tests for documented gzip member PASS, malformed gzip FAIL, missing CM instrument name FAIL, and missing CM settlement price FAIL.
- Corrected the positive fixture to populate the two newly enforced CM fields.
- Retrieved current validator and test source from GitHub and executed the isolated test logic locally: **18 tests, 18 passed, 0 failed, 0 errors, 0.005 seconds**.
- A dedicated 3-minute GitHub Actions test workflow was added at `.github/workflows/nse_udiff_validator_tests.yml`, with a research-only path trigger. GitHub Actions run #6 (run ID `48722150334`) completed SUCCESS; its job log confirms **18 tests ran, 18 passed, 0 failed** in 0.009 seconds.
- Added the dedicated workflow path to the main collector's `paths-ignore` list, alongside the UDiFF research code and test path. GitHub read-back confirms the isolation entries.

## Raw sample / packaging limitation
The exact user-mentioned `Bhavcopy.zip` raw archive was not found in the accessible Library listing during this pass. The workbook establishes the inner BhavCopy member's `.csv.gz` naming, while the NSE website labels the downloadable report as a ZIP. Whether the particular downloadable ZIP wraps one or more `.csv.gz` members, and whether it includes other auxiliary members, remains **UNVERIFIED** until the original archive bytes are accessible. Do not mark the 12 target sessions or any raw sample PASS based on this format workbook alone.

## Current decision
- 34-column header sequence against workbook: PASS (spec comparison).
- CM mandatory-field matrix additions: PASS (spec comparison and regression tests).
- Documented `.csv.gz` parsing path: PASS (synthetic unit fixture only; not a real NSE archive).
- Regression tests: 18/18 local PASS.
- Dedicated GitHub Actions CI: PASS (run #6, 18/18 tests).
- Actual `Bhavcopy.zip` archive and 12 target-session raw files: NOT FOUND / NOT_ACQUIRED in accessible Library.
- 12-session QA: NOT_STARTED.
- Canonical 200-session panel: BLOCKED.

## Guardrails
₹0. No downloads, API probing, automation, third-party mirrors, external contact, synthetic research rows, forward-fill, guessed mappings, fabricated timestamps, or look-ahead. No production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 or GCR changes.
