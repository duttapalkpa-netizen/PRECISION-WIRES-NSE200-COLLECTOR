# PRECISION-WIRES V11.3 — Research Verification 107, Part-101
**Date:** 19-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Decision:** `PART101_PORTAL_AND_DATASET_SELECTOR_CONFIRMED__EXPORT_ACTION_UNAVAILABLE_TO_RESEARCH_CLIENT__18DEC_NSE_LISTED_MII_PAYLOAD_NOT_ACQUIRED`

## 1. Continuity preflight
- Re-read Part-100 report and QA at commit `b16b178984ce603ea4e0a1254cae2220c9868813`; both GitHub read-backs succeeded.
- Re-read the Master Continuity Acceptance Ledger at the Part-100 commit; Part-100 tail and Part-98/99 findings were present.
- Reused Part-98 exact SYMBOL+SERIES reconciliation and Part-100 export-boundary evidence. No duplicate join, 200-session rebuild, Engine A–E/CORE-672 rebuild, workflow dispatch, merge or production change.

## 2. Official NSE portal: dataset-selection and CSV-export route
- Official portal: https://data.nseindia.com/raw-data
- Search-indexed official page explicitly displays “Dataset (required) — Select dataset”, “Year (required) — 2026”, and “Download now”; its description says select dataset/year(s), prepare EOD raw datasets and download CSV.
- This verifies that a dataset selector, year selector and CSV preparation action are described by the official page. The indexed/static representation does not expose the dataset option values, a selected CM-MII dataset identifier, an export URL, a generated download URL, or a payload response.
- Opening the official portal through the available web reader returned an inaccessible-page error. A direct HTTPS retrieval attempt from the research runtime failed DNS resolution for data.nseindia.com before an HTTP response; therefore zero response bytes and no CSV payload were obtained. This is a network/DNS access failure, not evidence of a 404 or dataset absence.
- The page's visible “Download now” control is not proof that the action was executed or that a particular dataset was exported. No guessed API/endpoint or filename-derived URL was used.

## 3. Target dataset and variant control
- Required target remains 18-Dec-2026 `CM - MII - Security File (.gz) (NSE Listed securities)` only, previously catalogued at approximately 1.24 MB in Part-100.
- The separate `NSE Listed and BSE Exclusive securities` variant (approximately 1.51 MB) is excluded for NSE-only PIT membership.
- Official All Reports page: https://www.nseindia.in/all-reports. Its current indexed content confirms the 18-Dec-2026 report date and lists the Full Bhavcopy and CM-UDiFF final Bhavcopy filename. The MII report category is present in the catalogue's report-type list, but the opened static page did not expose a date-specific MII download href. The Part-100 captured 18-Dec MII size/category distinction is carried forward; no direct URL is inferred.
- UDiFF final Bhavcopy is not a substitute for the MII security master. Full Bhavcopy is not a substitute for either MII or UDiFF.

## 4. Acquisition and validation result
- Exact 18-Dec NSE Listed CM-MII compressed bytes acquired: 0.
- Exact dataset-specific CSV export link/payload from Raw Data For Research: NOT_EXPOSED / NOT_ACQUIRED.
- New payload SHA-256, compressed/uncompressed byte counts, schema, row count, embedded DATE/DATE1 and ISIN checks: NOT_RUN.
- No claim of successful export, payload integrity or identity reconciliation is made.

## 5. Identity and backtest gates carried forward
- Exact Part-98 SYMBOL+SERIES match: 2,767/2,803; unmatched 36; ISIN conflicts 3; neither-source 10; Run-614-only 26.
- Canonical raw archive: 198/200 verified; 2 UNKNOWN.
- PIT active/eligible membership: NOT_ACCEPTED; historical ISIN continuity: NOT_ESTABLISHED; Fixed Rolling Backtest: NOT_READY; same-universe missed-winner audit: BLOCKED.
- No backtest was run and no new performance percentage was generated.

## 6. QA and invariants
| Check | Result |
|---|---|
| Part-100 report/QA/ledger read-back | PASS |
| Official Raw Data portal route | PASS |
| Dataset/year selector and CSV action described | PASS (page evidence only) |
| Dataset option values / CM-MII selection verified | UNKNOWN |
| Dataset-specific export URL / action response | NOT_EXPOSED |
| Exact 18-Dec NSE Listed MII payload | NOT_ACQUIRED |
| SHA/schema/date/ISIN validation | NOT_RUN |
| Fixed Rolling Backtest | NOT_READY |

₹0; official/free sources only. No paid API, external contact, synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling, alternate variant substitution, workflow dispatch, merge or production change. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 remain unchanged.
