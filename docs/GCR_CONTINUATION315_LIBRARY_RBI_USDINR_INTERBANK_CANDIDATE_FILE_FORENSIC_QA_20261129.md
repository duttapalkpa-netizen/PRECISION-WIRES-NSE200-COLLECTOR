# C315 — Library RBI USD/INR interbank candidate-file intake and forensic QA
Date: 29-Nov-2026 (Asia/Kolkata)
Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`
Status: LIBRARY CANDIDATE TXT INGESTED FOR FORENSIC QA; STRONG SECONDARY CROSS-CHECK; NOT YET VERIFIED AS ORIGINAL RBI DBIE EXPORT; OHLC ACCEPTANCE BLOCKED.

## 1. Continuity preflight and completed-work exclusions
- Re-fetched GitHub Master Continuity Ledger (pre-task blob `87e9175f9d0a48a1931ece2e99f4840aad143b03`), GCR Priority Queue (`3347395ad29014faa40a5e54e002fb1d824ac425`), Historical Task Registry (`6b33f07c96c67c417c9627d4d08d6ee4fd7dfa8c`) and C314 report (`8fee884606ea403aec054141e672a107249c1050`).
- Re-read Library Mother File `PRECISION_WIRES_V11_3_MOTHER_FILE_CONTINUATION_1_53_20261122.md`, page-34 series-identity reconciliation, page-33 navigation evidence, page-29 provenance correction, page-30 FX adjudication and page-42 reference/interbank boundary. Prior records say series existence PASS only, mirror r691 not primary, no official payload accepted.
- Skipped repeat generic RBI/MoSPI search, C289 prior audit, C307 empty XLSX intake, C308 reference-rate boundary, C309 timeliness/lineage, C310/C311 generic definitions, C312 navigation and C313/C314 public-document work. No duplicate Library upload; no production/workflow/country-matrix changes.

## 2. Library files inspected (no re-upload)
### 2.1 TXT candidate
- Library file: `Daily Interbank Forex Rates (USD vis-a-vis INR) (1).txt`
- Library file ID: `file_00000000f4b4821193a69ca2c222f1bc`; size: 348,819 bytes; Library upload timestamp: 2026-11-28 10:54:40 UTC.
- The file itself states `Source : Reserve Bank Of India`, `Forex Rates (United States Dollars)`, `Data available from August 2000`, `Figures in Rs.`, and columns Date, Interbank Open Rate, Interbank High Rate, Interbank Low Rate, Interbank Close Rate, RBI Reference Rate.
- SHA-256 of exact Library bytes: `ac8cbec57bc8c87b2c4cacd5a02f68620e44672f488bd711fd0f81565ca6bf1c`.
- Important provenance boundary: the text header claims RBI as source, but the file contains no RBI download URL, DBIE report/table ID, browser/export receipt, retrieval timestamp or original HTTP metadata. It is therefore a source-claimed candidate file, not independently authenticated original RBI export.

### 2.2 XLSX candidate
- Library file: `Daily Interbank Forex Rates (USD vis-a-vis INR)(1).xlsx`
- Library file ID: `file_00000000bb648211b164e248f8375c0d`; size 5,302 bytes.
- SHA-256: `7d730c669776fdabb6ca63a1b6ce299a9da80bd0ef7599649e9445bb658741ad`.
- Workbook has one sheet `Forex Rates`, 11 rows × 4 columns. It contains source/title/date-heading text only and no rate observations. It is an incomplete/empty export and is not a usable data payload. Do not treat it as duplicate evidence of a full series.

## 3. TXT structural QA — exact bytes preserved
- Parsed 6,330 date rows; zero malformed rows; zero invalid dates; 6,330 unique dates; zero duplicate dates; zero ordering violations.
- Coverage: 08-Aug-2000 through 31-Jul-2026; file is reverse chronological.
- Missing markers are literal `-`, not zero. Per-field missing counts: Open 199; High 193; Low 192; Close 194; RBI Reference 49. There are 6,124 complete OHLC rows; 49 rows have all five fields missing; 141 rows have all four OHLC fields missing while reference rate is present.
- Exact anomaly: 21-Mar-2016 Open is `3,355.7300` while same row High 66.4150, Low 66.5450, Close 66.5350 and Reference 66.5040. This is an obvious extreme outlier in the candidate file. It was not edited or nulled.
- No data cleaning, imputation, date fill, High/Low swap, row deletion, or value correction was performed. Original bytes remain unchanged.

## 4. OHLC semantic/consistency diagnostic — no repair applied
- Under the file's printed header mapping (Open, High, Low, Close), 6,017 of 6,124 complete OHLC rows have High < Low. Only 14 rows satisfy the conventional bar-bound check `Low <= min(Open, Close)` and `High >= max(Open, Close)` using the printed High/Low labels.
- As a diagnostic only, reversing the High and Low value positions would satisfy the conventional bar-bound check for 5,971 of 6,124 rows; 153 rows would still fail, and only one row satisfies both orientations.
- This pattern is strong evidence of a field-order/label mapping problem in the candidate payload, but it does NOT establish the correct mapping. The source-specific OHLC semantics remain unverified. Do not swap columns or admit the series until an RBI-owned export/header/metadata confirms the mapping.
- The remaining 153 failures after hypothetical swap include notable values such as 24-Jul-2026 Close 95.5750 below the apparent low/high range, 06-Nov-2024 Open 85.1650, and several Oct-2024 rows where values are narrowly inverted. These are examples for investigation, not corrected records.

## 5. Independent secondary cross-check (discovery / consistency only)
- Measure of India page describes five daily series as published by RBI DBIE, calls the dataset “RBI DBIE report 691”, gives vintage 09-Oct-2026 and coverage August 2000–June 2026. It says no-quote zero days and one misprint `3,355.73` are left empty, and lists published-value counts: Open 6,108; High 6,115; Low 6,116; Close 6,114; Reference 6,259.
- The candidate TXT contains the same distinctive `3,355.73` anomaly on 21-Mar-2016, which corroborates that it is related to the same series family. This is not proof of original RBI export authenticity.
- The candidate TXT contains 6,330 rows through 31-Jul-2026, while Dataful's earlier snapshot recorded 6,308 rows through 30-Jun-2026 and a later indexed snapshot recorded 6,331 rows through 31-Jul-2026. The candidate is one row below the later secondary snapshot. The exact missing/extra date has not been reconciled.
- Measure of India's per-series counts also differ from the candidate when restricted through 30-Jun-2026 by one value in each series after accounting for the 21-Mar-2016 misprint. This is a one-record reconciliation gap, not an accepted correction.
- Secondary source: https://measure.thisindianlife.today/data/external-rupee-interbank-daily/ (lines 6–13, 18–23, 28–42); Dataful: https://dataful.in/datasets/17545/.
- These are third-party compiled snapshots, not RBI primary export bytes. Do not use them to set RBI source provenance or infer official OHLC definitions.

## 6. C315 adjudication
| Gate | Result | Status |
|---|---|---|
| Library candidate TXT present and readable | Yes; 348,819 bytes | INTAKE PASS |
| TXT byte integrity recorded | SHA-256 recorded | PASS — local integrity only |
| Date/schema structural QA | 6,330 rows, 0 parse errors, 0 duplicates | PASS — structural only |
| Original RBI download provenance | URL/report ID/retrieval metadata absent | NOT_VERIFIED |
| Companion XLSX usable | 11×4 shell; no rate observations | REJECT_INCOMPLETE |
| High/Low label consistency | 6,017/6,124 rows High < Low | BLOCKED |
| Extreme 3,355.73 outlier | Present; independently mentioned by secondary compilation | BLOCKED / REVIEW |
| Secondary snapshot reconciliation | One-row discrepancy vs later 6,331 snapshot | UNRECONCILED |
| Official OHLC semantics and observation window | No RBI-specific metadata | NOT_ESTABLISHED |
| GCR admission | No authenticated official export / semantics | NOT_ADMITTED |

## 7. Decision and next admissible action
C315 advances the project from “no candidate raw bytes located” to “a complete-looking Library TXT candidate is available and structurally parsed.” It does NOT close the official-source gate. Keep the TXT and XLSX originals unchanged. Do not repair High/Low, clear the 3,355.73 outlier, infer missing dates, use Measure of India/Dataful as primary, or admit this file into GCR.

C316 should seek the exact original RBI DBIE report 691 / Daily Interbank Forex Rates export proof: official RBI page capture or browser address, report title/table identifier, visible field labels and order, coverage/units, download date/time and untouched original downloaded bytes. Reconcile the one-row difference and the 153 residual OHLC-bound failures only against that RBI-owned export. If original RBI report evidence cannot be obtained, preserve NOT_VERIFIED / NOT_ADMITTED; do not re-run the same secondary search.

₹0; free official sources only; no external contact; no automation permission inferred; UNKNOWN never PASS. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow run, raw-data modification, PR merge or production integration.
