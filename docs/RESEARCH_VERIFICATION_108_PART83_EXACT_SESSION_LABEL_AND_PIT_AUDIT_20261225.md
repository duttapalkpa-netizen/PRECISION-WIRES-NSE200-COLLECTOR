# PRECISION-WIRES V11.3 — Research Verification 108, Part-83
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Scope: Run #553 immutable processed-panel audit of exact exchange-session maturity, H+1/H+3/H+5 label construction, ISIN crosswalk and source provenance.
Decision: PART83_RUN553_H3_H5_FORWARD_LABEL_IMPLEMENTATION_FAIL__EXACT_SESSION_RECOMPUTATION_COMPLETED__PIT_ISIN_AND_RAW_SOURCE_PROVENANCE_BLOCKED__NO_PRODUCTION_CHANGE

## 1. Mandatory continuity preflight and prior PASS reuse
- Re-read main Master Continuity Ledger before work; pre-Part-83 ledger blob SHA-1: ef8099254a2545a4e2c2b308a10a34436d8ce1b4.
- Reused Part-81 static session-spine concern, Part-82 Run #553 artifact SHA-256 and canonical eligible-universe adapter results. No repeat of Part-82 unit tests or duplicate ZIP download.
- Isolated branch: research/part83-session-spine-label-audit-20261225, created from main. No production branch change.

## 2. Immutable source and artifact identity
- GitHub Actions Run #553: 50098090645; artifact ID 17138800063; artifact ZIP SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd.
- Processed panel data/processed/nse_eq_200_sessions.csv: 510,916 rows; SHA-256 bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd.
- Symbol-session coverage data/processed/symbol_session_coverage.csv: 3,030 rows; SHA-256 0b69ec78d8a1d3dc679734784bc7f3e0a94aa703f53b8c7fa971f6099e61eb7d.
- Reference master data/reference/security_master.csv: 2,656 rows; SHA-256 0ff02bb5c2716d687c65fe9fb47aded4303f187a7a7bda598f0a7ecbaa5d3ad1.
- Eligible probability universe outputs/backtest/walk_forward_universe_probabilities.csv: 259,326 rows; SHA-256 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af.
- Selected predictions outputs/backtest/walk_forward_predictions.csv: 3,000 rows; SHA-256 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227.
- The panel contains 200 distinct dates from 2026-03-13 through 2026-12-17, 3,030 symbols, one EQ series, and zero duplicate SYMBOL+SERIES+DATE keys. Universe uses 100 cutoffs from 2026-07-24 through 2026-12-10.

## 3. Critical code-to-contract defect reproduced
- The exact Run #553 head commit bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd resolves pipeline/walk_forward_backtest.py to blob SHA-1 d085f7a2d35a88b4c4eaba65144a429a06961b09.
- The committed future_outcomes() uses g["HIGH_PRICE"].transform(lambda x: x.shift(-1).rolling(h, min_periods=1).max()) for h in [1,3,5].
- rolling(h) is a trailing window after shift(-1), not an exact forward T+1...T+h window. For h=3 and h=5 it includes prior/current observations and does not represent the contractual next 3/5 exchange sessions. min_periods=1 also admits partial rows.
- The exact committed formula was independently re-applied to the immutable processed panel and matched the Run #553 artifact's FUT1/FUT3/FUT5 labels on every comparable row: H+1 259,174/259,174; H+3 259,326/259,326; H+5 259,326/259,326. The artifact labels therefore reproduce the audited source implementation; the issue is not a parser discrepancy.

## 4. Exact exchange-wide session-spine maturity audit
For each (CUT_OFF, SYMBOL), the audit looked up the next h dates from the panel's 200-date exchange-wide spine and required the symbol to have a valid HIGH_PRICE on every one of those exact dates.

| Horizon | Universe rows | Exact fully observed rows | Censored / incomplete | Existing numeric labels | Numeric labels without full maturity | Existing labels differing from exact forward-window result among fully observed rows |
|---|---:|---:|---:|---:|---:|---:|
| H+1 | 259,326 | 258,728 | 598 | 259,174 | 446 | 0 |
| H+3 | 259,326 | 257,657 | 1,669 | 259,326 | 1,669 | 215,455 |
| H+5 | 259,326 | 256,731 | 2,595 | 259,326 | 2,595 | 233,159 |

- H+1 existing values agree with the exact next-session result when the exact next session exists; 446 rows nevertheless carry a numeric label despite no exact next-session row, while 152 rows are null.
- H+3 and H+5 labels are invalid even where all exact future sessions exist: the trailing-window formula differs from the required forward-window result on 215,455 H+3 rows and 233,159 H+5 rows.
- These counts are not performance rates. They are implementation/maturity diagnostics.

## 5. Corrected exact-session research-only metrics
The same 3,000 selected keys were evaluated against correctly recomputed maximum HIGH_PRICE over the exact next h exchange sessions. Only fully observed exact-session rows enter denominators; missing sessions remain UNKNOWN/CENSORED.

| Target | Eligible MATURED_VALID | Censored UNKNOWN | Universe positives | Selected valid | Selected censored | TP | FP | FN | Precision | Recall | Base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 258,728 | 598 | 23,237 | 2,997 | 3 | 692 | 2,305 | 22,545 | 23.09% | 2.9780% | 8.9812% |
| +10% H+3 | 257,657 | 1,669 | 16,765 | 2,978 | 22 | 426 | 2,552 | 16,339 | 14.30% | 2.5410% | 6.5067% |
| +20% H+5 | 256,731 | 2,595 | 5,247 | 2,968 | 32 | 170 | 2,798 | 5,077 | 5.73% | 3.2399% | 2.0438% |

- Conservation: TP+FP equals selected MATURED_VALID rows; TP+FN equals eligible positives for each target.
- These metrics are corrected diagnostics on the retained processed panel only. They are not accepted empirical performance because source receipts/vintages, original daily raw files, PIT membership and per-session ISIN continuity are not proven.
- CSV: qa/results/part83_exact_session_corrected_metrics_20261225.csv; SHA-256 9df55de73222013138cc39bf247060ebb6ad904dc082633c68323c9c87320253.
- JSON: qa/results/part83_exact_session_corrected_metrics_20261225.json; SHA-256 f5660efb969aac7ac30afe7cb17cff4cfcd2084d2fb846eeb365505b32917e1c.

## 6. PIT / ISIN / listing-date / raw-source provenance boundary
- Panel rows have no ISIN field. Every panel row's LISTING_DATE_SOURCE is FIRST_OBSERVED_SESSION_PROXY; this is not an official listing date and cannot establish historical PIT membership.
- Coverage file: 3,030 symbols; 433 have blank ISIN. Its listing date source is proxy for all 3,030.
- Security master: 2,656 symbols; all 2,656 LISTING_DATE values are blank.
- Coverage-to-master SYMBOL join: 2,597 matched; 433 coverage-only; 59 master-only; 0 ISIN disagreements among the 2,597 matched. This is an anchor crosswalk only, not date-aligned per-session ISIN continuity.
- Per-symbol session coverage: 1,063 of 3,030 symbols have fewer than 200 observations; minimum 1 and maximum 200.
- The ZIP contains a QA report claiming 200 raw files, but the ZIP itself contains only the processed panel, coverage table, reference master and aggregate outputs; the 200 original daily raw source files, source receipts, publication timestamps and per-file hashes are not included. The QA assertion is not substituted for inspectable original raw evidence.
- Project-specific NSE downstream-use permission G0 remains BLOCKED_NOT_ESTABLISHED.

## 7. Acceptance matrix
- Run #553 artifact ZIP SHA-256: PASS (reused verified digest).
- Processed panel / coverage / master / output hashes: PASS (computed from exact ZIP members).
- Source-code formula parity with artifact labels: PASS (reproduction of the implementation, not correctness).
- H+1 exact-next-session labels on full rows: PASS; 446 premature numeric labels and 152 null/censored rows remain excluded.
- H+3 forward-window contract: FAIL.
- H+5 forward-window contract: FAIL.
- Exact exchange-wide session maturity: NOT PASS for all observations; incomplete rows censored.
- PIT membership / historical ISIN continuity: BLOCKED.
- Official raw NSE source bytes / receipt / publication vintage: BLOCKED / NOT_VERIFIED.
- G0 downstream-use permission: BLOCKED_NOT_ESTABLISHED.
- Accepted Fixed Rolling Backtest / prospective 2%–20% stock capture: NOT_VALIDATED.
- Production release: NOT_AUTHORIZED.

## 8. Invariants and next action
₹0 spend. No NSE contact, acquisition, scraping, endpoint probing, raw MII processing, or new market-data backtest. No synthetic market observations, guessed mappings, fabricated timestamps, forward-fill, date substitution or look-ahead. No production code change, merge or workflow dispatch. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
Next 100/100 action: after separate explicit authorization, implement an isolated research-only exact exchange-session forward-label builder with per-row full-maturity censoring, regression tests for H+1/H+3/H+5, and no-lookahead assertions; then validate on immutable retained rows. Do not integrate into production or promote performance until G0, original raw source/vintage, PIT and per-session ISIN gates pass.


## 9. Part-83 implementation addendum — exact Decimal builder and full-panel run (25-Dec-2026)
- Added isolated research-only `research/part83_exact_session_forward_labels.py`. It builds exact next-session labels from the exchange-wide date spine, keys by SYMBOL+SERIES, uses Decimal price/threshold arithmetic, excludes the cutoff date, and marks any missing expected future session as UNKNOWN_CENSORED. It does not collect data, rank securities, or import production selectors.
- Added `qa/test_part83_exact_session_forward_labels.py`: 9/9 local unit tests PASS. Coverage: exact forward max excludes cutoff, no-lookahead invariance, missing middle-session non-compression, insufficient tail censoring, duplicate panel/cutoff rejection, SERIES isolation, explicit SERIES requirement for multi-series symbols, and missing cutoff fail-closed.
- Ran the builder on the full retained Run #553 processed panel and 259,326 cutoff/symbol keys. Output: 777,978 horizon rows in approximately 7.08 seconds. Every label uses exact Decimal arithmetic; only MATURED_VALID rows enter denominators.
- Decimal exactness supersedes the earlier Part-83 preliminary float-comparison values. Final exact metrics are:
  * +5% H+1: matured 258,728; censored 598; positives 23,267; selected valid/censored 2,997/3; TP/FP/FN 695/2,302/22,572; precision 23.1899%; recall 2.9871%; base rate 8.9928%.
  * +10% H+3: matured 257,657; censored 1,669; positives 16,786; selected valid/censored 2,978/22; TP/FP/FN 426/2,552/16,360; precision 14.3049%; recall 2.5378%; base rate 6.5149%.
  * +20% H+5: matured 256,731; censored 2,595; positives 5,247; selected valid/censored 2,968/32; TP/FP/FN 170/2,798/5,077; precision 5.7278%; recall 3.2399%; base rate 2.0438%.
- Exact Decimal output hashes: CSV SHA-256 `d62140b61c943e641753163033393426cf4d2dc1e1621a4b8ff90d57ea7ae79b`; JSON SHA-256 `b9b20f3aad7c0ad6f71fb24dcfe40ac67dee9f7b845d978b372043c744ab36b6`.
- Persisted code/test branch files: `research/part83_exact_session_forward_labels.py` blob `4d07a7e6f27aa24ebdd6fad8aca2a4410d52f82b`; `qa/test_part83_exact_session_forward_labels.py` blob `9519af318f9776cf5874463a1099cac5ac330124`.
- Exact-metric CSV/JSON final branch blobs `ef1fc15369221efb83ab687a7793079fd364186d` / `6be3779dbb5bd502a06ba7e2be71deb3dff5a876`; commits `d42d8248ae61d9e5a1116ec03afa1359e6bfddd8` / `bb3ce6076029a76944ecdd0010f5d616e7dcc34d`.
- This builder is research-only and has not been integrated into `pipeline/walk_forward_backtest.py`. Corrected metrics remain diagnostics on the processed panel, not accepted stock-selection performance. G0, official raw-source receipts/vintage, PIT and per-session ISIN gates remain BLOCKED.
