# GCR Continuation 474 — Research Verification 87, Part 1
Date: 2026-12-08
Scope: India imports of UAE-origin crude petroleum, ITC-HS 27090010; data integrity and next issuer/market-impact gate.

## Continuity preflight
- Read the GitHub Master Continuity Ledger at commit e80239b2e32de94c0ae524adabc97cc082af2871 and the controlling C474 Part 3 report.
- C474 Part 3 had marked UAE HS8 Value+Volume capture BLOCKED because the matching Library files were not yet present. The two files now present in Library are new inputs for this part; no prior PASS work was repeated.
- No cohort, production selector, ranking score, pressure-fade, CORE-672, engine, or IPO-PLX changes. No PR merge.

## UAE HS8 row verification
Library files:
1. United_Arab_Emirates_Import_Value_INR_USD_FY2025-26.xlsx
2. United_Arab_Emirates_Import_Quantity_FY2025-26.xlsx

Both were materialized and read directly. Each workbook has one Data sheet and 4,133 data rows.
- Exact target in both: HS Code 27090010; description PETROLEUM CRUDE; country U ARAB EMTS; Sr. No. 3678.
- Value file: one exact row; 12 monthly INR and USD fields (April 2025 through March 2026).
- Quantity file: one exact row; Unit Name KGS; 12 monthly quantity fields (April 2025 through March 2026).
- Across all rows: 4,133 unique HS keys in each file; no duplicate keys; key sets match 4,133/4,133; no unmatched keys; no HS-description mismatches.
- Target monthly values and quantities are populated for all 12 months. No imputation, parent-code substitution, code padding, or fuzzy matching.
- Whole-workbook non-eight-digit codes exist (108 in each); this does not affect the exact target, which is eight digits.

## UAE crude FY2025-26 totals
Sum of the 12 monthly cells for the exact HS8 row:
- Import value: USD 15,117,320,080 (USD 15.11732008bn).
- Import value: INR 1,332,314,210,054 (INR 133,231.421 crore).
- Import quantity: 27,316,298,328 kg (27.316298328 million tonnes).
- Implied customs unit value: approximately USD 553.42/tonne. This is a derived ratio of the supplied customs value and quantity, not a Brent benchmark, realized procurement price, grade-adjusted price, or margin.

## SHA-256 / retained-byte integrity
- Value workbook (634,473 bytes): 12a16d9bb3bf17d41bccddb1e57d12c8eb443407e1fd119a1218d86f5fe84d4e
- Quantity workbook (385,095 bytes): 09268b10928422b7642dd523d3071ca776a3f35ee80e34dd6374e97497e50487

## Provenance gate — PARTIAL, not full source PASS
The row-level HS8 and cross-file consistency checks PASS. However, the supplied files do not themselves establish the TIA/DGCIS query receipt, CAPTCHA-completed download proof, extraction timestamp/timezone, or 2025-26 DGCIS mapping-file vintage. The Library upload/screenshot currently inspected does not include the filter-parameter receipt. Therefore classify:
- UAE exact HS8 Value–Quantity row validation: PASS (file-internal).
- 12-month coverage and KGS unit: PASS (file-internal).
- Cross-file key/description match: PASS.
- Acquisition/source provenance and mapping vintage: PARTIAL / UNKNOWN.
Do not upgrade official acquisition provenance to PASS until the TIA receipt/filter screenshot, extraction timestamp/timezone and applicable 2025-26 mapping evidence are attached. Do not infer these details from filenames.

## Issuer and market-impact gate
- Reuse prior UAE issuer leads HPCL and IOC only; company-specific national HS8 allocation remains UNKNOWN.
- Public secondary reporting dated 13-Aug-2026 says HPCL bought 4m barrels of Middle Eastern crude, comprising 3m barrels of UAE Murban (2m BP + 1m PetroChina) and 1m barrels of Oman crude. This corrects the earlier shorthand that described all 4m barrels as UAE Murban. Commercial details are attributed to trade sources and are not an HPCL official issuer disclosure.
- Public secondary reporting dated 29-Jul-2026 says IOC bought 2m barrels of UAE Upper Zakum for end-August loading; this is also trade-source reporting, not an official IOC issuer disclosure.
- NSE official sources expose CM-UDiFF Common Bhavcopy Final, Security-wise Price Volume Archives and Historical Index Data routes. But no official NSE daily panel for HPCL/IOC/BPCL, Nifty Energy/Nifty 50, crude benchmark and USD/INR has been captured and aligned to these dated event publications in this part.
- H+0/H+1/H+3/H+5: NOT_TESTED. Event-specific abnormal return and causal stock-market impact: UNKNOWN. No trade signal authorized.

## Acceptance
- UAE HS8 target row and exact Value+Quantity pairing: PASS (file-internal).
- UAE 12-month coverage and KGS: PASS (file-internal).
- Whole-file key and description reconciliation: PASS.
- SHA-256 captured for both Library workbooks.
- TIA/DGCIS provenance, extraction timestamp/timezone and 2025-26 mapping vintage: PARTIAL / UNKNOWN.
- Company-specific national import allocation: UNKNOWN.
- Official NSE event-window and controls: NOT_TESTED.
- C474 Part 1 result: PARTIAL; not a full source-provenance PASS and not a stock-impact conclusion.

## Next single action
Recover/attach the TIA filter receipt (FY2025-26; U ARAB EMTS; Import; HS8; 27090010; Value+Volume), extraction timestamp/timezone and 2025-26 mapping proof; then run one synchronized official NSE event-window panel across Russia, Iraq and UAE using already-identified issuer/event evidence. Keep the fixed 63-country cohort and all production invariants unchanged.

Constraints: ₹0; free official sources only; no paid APIs/subscriptions; no external contact; no synthetic data; UNKNOWN is neither PASS nor FAIL; no production/cohort change or PR merge.
