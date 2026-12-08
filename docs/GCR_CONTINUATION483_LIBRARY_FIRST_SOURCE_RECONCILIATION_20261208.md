# GCR Continuation 483 — Library-first source reconciliation
Date: 2026-12-08
Purpose: Correct the prior C482 assumption by inspecting the actual Library payloads and the current GitHub Master Continuity Ledger before any further work. This report is a source inventory and QA reconciliation, not a claim of GCR completion.

## 1. GitHub continuity source checked
- Fetched the current `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md` from the repository default branch.
- Latest prior ledger state included C480–C482 and the preserved constraints: ₹0, public/official sources, no fabricated rows/timestamps, no HS8 issuer imputation, UNKNOWN neither PASS nor FAIL, no production/ranking/CORE-672 changes, no workflow dispatch or PR merge.
- Existing PASS artifacts and SHAs remain unchanged.

## 2. UAE FY2025-26 trade workbooks — found and opened in Library
Library folder: `/GCR Trade Data/United Arab Emirates/`
- Import Value: `Import/United_Arab_Emirates_Import_Value_INR_USD_FY2025-26.xlsx`; 4,133 data rows; SHA-256 `12a16d9bb3bf17d41bccddb1e57d12c8eb443407e1fd119a1218d86f5fe84d4e`.
- Import Quantity: `Import/United_Arab_Emirates_Import_Quantity_FY2025-26.xlsx`; 4,133 data rows; SHA-256 `09268b10928422b7642dd523d3071ca776a3f35ee80e34dd6374e97497e50487`.
- Export Value: `Export/United_Arab_Emirates_Export_Value_INR_USD_FY2025-26.xlsx`; 8,053 data rows; SHA-256 `e436dc3ddf16bfe01e99880f68aced6df8f71c185087d5739a789cb7425b8cae`.
- Export Quantity: `Export/United_Arab_Emirates_Export_Quantity_FY2025-26.xlsx`; 8,053 data rows; SHA-256 `880865e0e131291a4f5d9da9c52a0caa0520bc48a8e8c426b0533b69c89dd804`.
- Exact HS8 `27090010` appears once in each import workbook as `PETROLEUM CRUDE`, country `U ARAB EMTS`; quantity unit `KGS`.
- FY2025-26 sum from the monthly import quantity row: 27,316,298,328 kg (27.316298328 MMT).
- FY2025-26 sum from the monthly import value row: ₹1,332,314,210,054 and USD 15,117,320,080.
- The export workbooks do not contain an HS8 27090010 row in this snapshot.
- These are the user's retained HS8 country-level trade workbooks. They do not identify the named Indian importer/refinery and do not prove BPCL/IOC/HPCL procurement.

## 3. NSE Library inventory — actual payload inspection
- `Research Upload 5.dat` / duplicate search entries `NSE MASTER FILE 4(1).xlsx` and `NSE MASTER DATA 5(1).xlsx` contain a 23-sheet workbook. The `NSE DATA CENTRE` sheet has 52,858 rows across 15 dates: 05–09, 12–16, 19, 21–23 and 26-Oct-2026. 20-Oct is absent (prior inventory notes it was a duplicate of 19-Oct).
- Original Library payload SHA-256: `851c01e3b0ee961475ff690bdb4539e2b07ace41295c9c412ce9d701ca8092b9`.
- It includes 26-Oct-2026 EQ rows: BPCL close ₹290.40; IOC close ₹130.85; HINDPETRO close ₹343.45. These are H+0 rows in the consolidated workbook, not the missing H+1/H+3/H+5 official daily files.
- The workbook contains no 27-Oct, 28-Oct, 29-Oct, 30-Oct or 02-Nov rows; explicit in-file date searches returned zero for all five.
- Other NSE Library payloads identified: `sec_bhavdata_full_29092026.csv` (29-Sep; SHA-256 `07a370a380d0d99b56583451f4068a91bc9ddf9bc0bf936a5ae7524a087cdc36`) and CM UDiFF ZIPs for 05-Nov and 06-Nov-2026. These dates do not fill the 27-Oct–02-Nov event window.
- The current Library metadata inventory has CM UDiFF ZIPs for 05/06-Nov and no `BhavCopy_NSE_CM` files for the target 27/28/29/30-Oct or 02-Nov dates. The `sec_bhavdata_full` inventory match is 29-Sep, not target dates.

## 4. NSE Indices historical probes — found, but not the requested OHLC data
- Library contains `niftyindices-p0-historical-probe-run2.zip` (34,850 bytes; SHA-256 `dbca4dbafee17f56417968e84199e77a25081bfc3f9fc453b5460b2d70bf26b3`) and `niftyindices-p0-probe-run3.zip` (19,134 bytes; SHA-256 `adb88378ce4880dd84934a6735f06c4e94e5181190f9e602f05086f8ae823c74`).
- Both ZIPs contain only the Historical Data landing-page HTML and metadata snapshot (not a selected NIFTY ENERGY/NIFTY 50 event-window OHLC CSV).
- Status: historical page capture exists; target index OHLC raw payload and SHA-256 NOT_PRESENT in these probes.

## 5. RBI / FBIL Library audit files — found, no original raw FX payload
- Library contains `PRECISION_WIRES_page42_official_FX_reference_rate_sources_and_interbank_boundary.csv`, `PRECISION_WIRES_page43_FBIL_reference_rate_cross_exchange_reconciliation.csv`, and `PRECISION_WIRES_page44_reference_rate_raw_file_acceptance_gate.csv`.
- Page44 states four-date displayed-page comparison 4/4 exact; NSE CSV and MSEI archive payload bytes NOT_DOWNLOADED; date range only four dates; duplicate/null/numeric QA NOT_RUN; RBI DBIE interbank OHLC NOT_ACQUIRED.
- The retained C475/C478 page-displayed FBIL rows remain page observations and calculated controls, not original RBI Excel/FBIL CSV raw-file QA.
- No original RBI reference-rate XLSX or NSE FBIL CSV raw payload was identified in the inspected Library paths/inventory.

## 6. DGCIS / TIA Library audit
- The four files under `/GCR/` named `DGCIS_DATA (1).csv` through `DGCIS_DATA (4).csv` are Peru country datasets, not UAE crude data and not TIA extraction receipts. Their SHA-256 values:
  - (1) `defe2054901fbc01fc6df80a728f1555bbd0939847fa943838ecab32b83c8a3f`
  - (2) `c4143db2ca2766985bbd8915ecf525896a3ce39e1f6147eb9c8e4ab2a413b204`
  - (3) `6c273db8aec7eebc45635be86b94a794245720710e1b8d540ef64b7b223d5150`
  - (4) `b395b05a5803e5538a57783d9f38e9a2b9e1aaeddc7fa8492036548e2e7a637d`
- C480's `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx` remains in Library and retains its prior mapping snapshot QA PASS and SHA-256 `0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8`.
- No UAE TIA query receipt, filter snapshot, CAPTCHA completion evidence, original TIA export, or timezone-aware extraction record was identified in the inspected GCR folders.
- The TIA files are not silently inferred from the mapping workbook or Peru CSVs. The published DGCIS private-user fee/aggregate-data boundary remains unchanged.

## 7. Updated evidence decision
| Requirement | Library evidence now verified | Acceptance |
|---|---|---|
| UAE HS8 27090010 import value + quantity FY2025-26 | Both workbooks present, row parsed, totals recomputed | LIBRARY PAYLOAD QA PASS; source receipt/vintage provenance still separate |
| NSE H+0 26-Oct BPCL/IOC/HPCL closes | Consolidated 15-session workbook has all three EQ rows | H+0 PANEL ROWS PRESENT; not raw target-window archive |
| NSE UDiFF/Full Bhavcopy 27/28/29/30-Oct + 02-Nov | Not found in inspected Library inventory; available CM UDiFF files are 05/06-Nov | NOT_PRESENT_IN_INSPECTED_LIBRARY |
| NIFTY ENERGY/NIFTY50 26-Oct–02-Nov OHLC | Only landing-page HTML probe ZIPs, no target CSV | NOT_PRESENT_IN_PROBE_PAYLOADS |
| RBI original reference-rate Excel / FBIL CSV | Page42–44 audit registers only; no raw file | NOT_PRESENT_IN_INSPECTED_LIBRARY |
| TIA receipt/export | No receipt/export in inspected GCR folders; DGCIS_DATA CSVs are Peru | NOT_PRESENT_IN_INSPECTED_GCR_FOLDERS |
| UAE-origin company-specific issuer procurement | Prior IOC/HPCL secondary reports remain PARTIAL; BPCL UNKNOWN | PARTIAL / UNKNOWN; no HS8 issuer imputation |
| Official H+1/H+3/H+5 event study | Post-H0 daily rows and index OHLC absent | NOT_TESTED |

## 8. Next action
Do not ask the user to re-upload the four UAE trade workbooks or the NSE 05–26-Oct master workbook; these are already in Library and were inspected. Continue by checking any remaining named GCR/market folders or already-uploaded event-window files against the exact dates before considering any request for a new file. Do not calculate official H+1/H+3/H+5 returns from the H+0-only or pre-event panel, and do not substitute a landing-page HTML capture for index OHLC.

## 9. Constraints
₹0 spend; no paid APIs/subscriptions, no external contact, no synthetic rows/timestamps, no national-HS8 issuer imputation, no Dubai/Middle East-to-UAE substitution, no proxy promotion, no production selector/ranking/CORE-672/engine/cohort changes, no workflow dispatch or PR merge. UNKNOWN remains neither PASS nor FAIL.


## 10. Additional Library discovery — Macro-Geo P0 archive opened after the first pass
- Opened `macro-geo-p0-event-study (2).zip`, `(3).zip`, and latest `(5).zip`; latest (5) SHA-256 `556c34423aaaa9b50033098136a662e6546f9922f10aa1a7fcb8a43b8c9b660d`. A duplicate `(5)(1).zip` has the same size and SHA-256.
- Latest archive includes `data/external/market_panel.csv` (5,232 rows, SHA-256 `8af9e085fb68844a89cf185c933a0433f1423eb99408a4e0f3c21046aa98ed34`) with NIFTY 50 and NIFTY ENERGY official NSE daily index-close rows through 23-Oct-2026. Latest 23-Oct closes: NIFTY 50 22,600.00; NIFTY ENERGY 34,520.05. The row source URL is the official NSE daily archive `ind_close_all_23102026.csv`; this is pre-event context only, not 26-Oct H+0 or any H+1/H+3/H+5 data.
- `data/external/sector_indices.csv` has 1,854 rows through 23-Oct; `benchmark_indices.csv` has 206 rows through 23-Oct. `brent_crude.csv` has 209 rows through 20-Oct (EIA RBRTE official XLS source). `usd_inr.csv` has 202 rows through 23-Oct but its source is explicitly a community mirror of RBI/FBIL reference rates, not direct RBI feed; it is secondary and cannot satisfy the RBI raw FX gate.
- Latest archive's `outputs/macro_geo/event_study_report.json`: COMPUTED_EXPLORATORY_WITH_PENDING_EVENTS; 45 event rows, 20 eligible, 25 pending; 228 windows; series include NIFTY 50 and NIFTY ENERGY; panel latest date 23-Oct. `event_study_windows.csv` has 228 rows and event dates only through 21-Oct; zero rows for 26-Oct. It is a general P0 historical publication-time study, not the specific UAE crude H+1/H+3/H+5 listed-refiner study.
- Latest archive's `outputs/macro_geo/hard_gate_report.json`: BLOCKED; factor groups fully available 0/35; 13 not connected; blocker FACTOR_REGISTRY_HAS_INCOMPLETE_SOURCE_COVERAGE; candidate_release_allowed=false. P0 coverage is 8/8, but that does not close GCR issuer attribution or event-window market data.
- Therefore the prior C483 matrix is refined: official NSE index panel DOES exist in Library through 23-Oct (pre-event), while target 26-Oct–02-Nov index rows remain absent. The archive's event-study outputs are real and reusable for their own exploratory scope, but cannot be repurposed as the requested UAE crude issuer impact validation.
