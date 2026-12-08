# GCR Continuation 484 — Library raw-archive recovery and UAE event-window validation
Date: 2026-12-08 (Asia/Kolkata)
Purpose: Correct the incomplete C483 Library inventory by opening the root-level raw NSE archive and the preserved FBIL workflow artifact; compute only source-supported price returns. Research-only; no production integration.

## 1. Continuity preflight
- Fetched current Master Continuity Ledger before work: prior head `2393f77f1d3696f10736f0340f234de79281f102`.
- Re-opened C483 report `docs/GCR_CONTINUATION483_LIBRARY_FIRST_SOURCE_RECONCILIATION_20261208.md` (blob `e42975a158d6d6c81e63e81a507d58653d54708d`) and GCR C472/C474 reports.
- C483's "target H+1/H+3/H+5 NSE raw files not present" conclusion was incomplete: it inspected the NSE H+0 workbook and named folders, but missed the root-level Library file `nse-200-session-raw-archive-5.zip`. This C484 record supersedes that particular NOT_PRESENT finding; C483 remains an audit of what it actually inspected.
- Existing UAE HS8 workbook and mapping PASS hashes are reused unchanged; no repeat of their full QA.

## 2. Library UAE HS8 evidence — reused, not rebuilt
- Import Value workbook: `United_Arab_Emirates_Import_Value_INR_USD_FY2025-26.xlsx`, 634,473 bytes, SHA-256 `12a16d9bb3bf17d41bccddb1e57d12c8eb443407e1fd119a1218d86f5fe84d4e`.
- Import Quantity workbook: `United_Arab_Emirates_Import_Quantity_FY2025-26.xlsx`, 385,095 bytes, SHA-256 `09268b10928422b7642dd523d3071ca776a3f35ee80e34dd6374e97497e50487`.
- Exact HS8 `27090010` / `PETROLEUM CRUDE` / `U ARAB EMTS` row is present once in each; 12 monthly values and quantities are populated; quantity unit KGS.
- FY2025-26 totals retained from C474: 27,316,298,328 kg (27.316298328 MMT); USD 15,117,320,080; INR 1,332,314,210,054. These are country-level customs trade values, not named-refiner allocation.
- Mapping workbook `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx` snapshot QA PASS, SHA-256 `0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8`.

## 3. Newly recovered Library NSE raw archive
Library file: `nse-200-session-raw-archive-5.zip`
- Size: 26,279,303 bytes.
- ZIP SHA-256: `3c15ceb5cd6cb3270515090eb8393d22f8ca609a6032d0d7e128c5b78fb57494`.
- Contains 200 original per-session `sec_bhavdata_full_DDMMYYYY.csv` files; `raw/sessions.txt` lists 200 sessions from 2026-01-21 through 2026-11-13.
- Embedded `qa/raw_archive_manifest.json`: status PASS; raw_file_count 200; sessions_listed 200; blockers empty. Every selected event file below has one observed Trading Date matching expected_date, zero date_mismatch_rows, and manifest status PASS.
- This is distinct from `NSE_200_SESSION_ARCHIVE_DATE_AUDIT_20261115.json`, which audited a different processed aggregate artifact and correctly said that artifact ZIP had zero raw per-session files. Do not conflate those two ZIPs.
- The raw archive manifest does not preserve each source request URL or retrieval timestamp/timezone; therefore byte integrity/date QA PASS, upstream retrieval metadata PARTIAL. The files are named and structured as NSE Full Bhavcopy (`sec_bhavdata_full`), not CM-UDiFF ZIPs.

### Event-window raw file SHA-256 inventory
| Trading date | Raw file | SHA-256 |
|---|---|---|
| 2026-06-11 | sec_bhavdata_full_11062026.csv | 097929745d0c817f77cdf263534c25c55ce848bfeda776baa26c13e7993e2d61 |
| 2026-06-12 | sec_bhavdata_full_12062026.csv | 6971584b72d4f3174ad37c8d16b427532d5f537007ee63f7716c30a267ed1696 |
| 2026-06-16 | sec_bhavdata_full_16062026.csv | e6a8d5713d52ac2e815c7050c10e87321c4c815fb311d00b235c58cdd22beaa7 |
| 2026-06-18 | sec_bhavdata_full_18062026.csv | c4e0402371570e2247eb971fa7498a4f631c2cc5a4deddca7dde88a12732e0d9 |
| 2026-07-29 | sec_bhavdata_full_29072026.csv | 3a562cc578d2253b8f5f807b300d233296a498e9ea043a4babb8e019b9d60e88 |
| 2026-07-30 | sec_bhavdata_full_30072026.csv | 4d4d6468b0500721ae20ca733d530454ce708b5bc2b9992c116543b736ed871c |
| 2026-08-03 | sec_bhavdata_full_03082026.csv | 3333cae8c70e0f54559ec0ce5c083447d678167f425038bb47c6bb3b8acde4de |
| 2026-08-05 | sec_bhavdata_full_05082026.csv | 60c5e60cde41d11df6d93ef48795ef8dd49cecb0b373fc62db052c63bd78863d |
| 2026-08-13 | sec_bhavdata_full_13082026.csv | 630e868b9283bdb64192f994b799ecef91c542435cc59d311b0db26f1daad5d1 |
| 2026-08-14 | sec_bhavdata_full_14082026.csv | c0cce9ee5a1c12ddad26c9e530063e5880952b56ce6791b3fdd7d42f5879159a |
| 2026-08-18 | sec_bhavdata_full_18082026.csv | b6903bb7a946a19256a9dd22eee35e3e63fffa286a3722825c4de54e63ae5874 |
| 2026-08-20 | sec_bhavdata_full_20082026.csv | 42f3c85f54596c9298ffc7092302c14cc8cccf7420c8dd85b038bdaa86098cbf |
| 2026-10-26 | sec_bhavdata_full_26102026.csv | 0a6079a40b17a3bbfaeace9c5d8dfcefe2e8dbd6d4a139433c52451de2d3c235 |
| 2026-10-27 | sec_bhavdata_full_27102026.csv | 798c709d0a1028aca4fe4577c6363630b1e20b19ce89c7daf820601803cf8c07 |
| 2026-10-29 | sec_bhavdata_full_29102026.csv | 584c86f61e6bc03a6326a77be909dd67da5c936383a01b8759f1f7b7b82a189d |
| 2026-11-02 | sec_bhavdata_full_02112026.csv | c4126082e992b68490e7571627f0bfe71a944f4f009222cea1ddb14042cbc0fd |

## 4. UAE procurement evidence — event anchors corrected
- HPCL: Reuters on 11-Jun-2026 reported HPCL bought 4m barrels of UAE Murban for August delivery from Totsa and Mercuria. Syndicated timestamp 14:43 HKT = 12:13 IST, before the Indian cash-market close. Public trade-source report, not HPCL issuer filing.
- IOC: Reuters on 29-Jul-2026 reported IOC bought 2m barrels of Abu Dhabi Upper Zakum for end-August loading. Reuters page shows 9:33 AM but no timezone; H0 is date-anchored, with exact same-day information availability unresolved. Public trade-source report, not IOC issuer filing.
- HPCL: Reuters/ET on 13-Aug-2026 reported a separate tender: 2m barrels Murban from BP, 1m Murban from PetroChina, and 1m Oman crude from Trafigura; the article was last updated 09:50:58 AM IST. Only 3m barrels in this tender are Murban; the Oman barrel is not UAE-origin.
- BPCL: no comparable UAE-origin cargo-specific public evidence identified in the retained C472–C483 source set. Keep UNKNOWN.
- These reports are public company-specific cargo leads attributed to trade sources, not issuer primary filings. Do not impute national HS8 totals to any refiner.

## 5. Official NSE Full Bhavcopy H+1/H+3/H+5 raw close-to-close validation
Method: for each event date H0, select unique `SYMBOL` + `SERIES=EQ` row from the original Full Bhavcopy file and calculate `(future close / H0 close - 1) × 100`. H+1/H+3/H+5 use the next 1/3/5 listed trading sessions from `raw/sessions.txt`. All event and horizon files have date_mismatch_rows=0; each tested symbol has one EQ row. These are raw stock returns, not market-adjusted abnormal returns.

### HPCL UAE Murban report — H0 11-Jun-2026
H+1 12-Jun; H+3 16-Jun; H+5 18-Jun.
| Symbol | H+1 | H+3 | H+5 |
|---|---:|---:|---:|
| BPCL | +5.5876% | +8.9925% | +10.4592% |
| IOC | +4.9911% | +8.0974% | +8.8424% |
| HINDPETRO | +6.3440% | +9.8715% | +9.8168% |

### IOC Upper Zakum report — H0 29-Jul-2026 (date-only anchor; article timezone unresolved)
H+1 30-Jul; H+3 03-Aug; H+5 05-Aug.
| Symbol | H+1 | H+3 | H+5 |
|---|---:|---:|---:|
| BPCL | -0.5041% | +3.9540% | +2.7883% |
| IOC | -0.1213% | +2.5623% | +2.7764% |
| HINDPETRO | -1.0948% | +0.5729% | +0.5602% |

### HPCL Murban spot tender — H0 13-Aug-2026
H+1 14-Aug; H+3 18-Aug; H+5 20-Aug.
| Symbol | H+1 | H+3 | H+5 |
|---|---:|---:|---:|
| BPCL | +1.4127% | -1.4921% | -2.0000% |
| IOC | -1.4841% | -2.6148% | -3.9576% |
| HINDPETRO | -4.9376% | -6.8465% | -7.5592% |

### Separate BPCL Russian-crude update — H0 26-Oct-2026 (NOT a UAE event)
H+1 27-Oct; H+3 29-Oct; H+5 02-Nov.
| Symbol | H+1 | H+3 | H+5 |
|---|---:|---:|---:|
| BPCL | +1.7906% | -0.4132% | +0.9125% |
| IOC | +0.6878% | -0.3363% | +2.8582% |
| HINDPETRO | +3.0718% | -0.3348% | +1.3248% |

Interpretation boundary: the three UAE cargo-date windows now have official-NSE-Full-Bhavcopy raw stock returns. These figures are not event-specific abnormal returns: NIFTY ENERGY/NIFTY 50 OHLC files for the same event windows remain absent. They also do not prove that cargo procurement caused the stock moves. Do not conflate the 26-Oct BPCL Russian-crude event with UAE sourcing.

## 6. FX source recovery — FBIL raw reference payload found; RBI XLSX still absent
- Recovered and downloaded GitHub Actions artifact `fbil-reference-probes-43025977169`: run ID `43025977169`; artifact ID `13856618561`; created 2026-11-11T13:06:01Z; 23,520 bytes; SHA-256 `c49f51c701215afd3d3783dfd2489a08f71ca19d44d6e09c22fbf6c444c1d4c9`. GitHub artifact metadata digest matches the downloaded ZIP.
- Artifact includes one-day original FBIL endpoint JSON responses and metadata. The 19-calendar-day probe produced 12 nonempty days × 7 currencies = 84 accepted reference-rate records; 7 empty-array dates were not ingested or filled. Status `PASS_REFERENCE_RATE_ONLY`.
- Event-window raw FBIL JSON (each 960 bytes, 7 records):
  - 26-Oct-2026: SHA `a41e01054a9feae081e62f0e24bf9b8f4bd5edc235215dcba5e397bb44528edb`; retrieved 2026-11-11 13:05:39.644425Z / 18:35:39.644437 IST.
  - 27-Oct-2026: SHA `dab01e207013dc157ad11862364e6039d2afce784f1b3368b678f32f3c945cab`; retrieved 13:05:40.539892Z / 18:35:40.539904 IST.
  - 28-Oct-2026: SHA `8524b4a0be8cb77e401ebcbe56054d354c5f98aa6e573d0de867e3a3ce00961f`; retrieved 13:05:41.429623Z / 18:35:41.429645 IST.
  - 29-Oct-2026: SHA `9e46e67e2cbae5296052c4a275719f073be74d712598e50dd1a31af20f78016f`; retrieved 13:05:42.355760Z / 18:35:42.355773 IST.
  - 30-Oct-2026: SHA `c06aff9f8e684812f64fc10e4f4c46717c2ce992bf94643b8b98b4b967c48172`; retrieved 13:05:43.251036Z / 18:35:43.251048 IST.
  - 02-Nov-2026: SHA `a1cedf46c1814b89317b6926e3e417aa1179733b16290ee6f87ad74badaadd7f`; retrieved 13:05:45.936348Z / 18:35:45.936360 IST.
- Official endpoint: `https://www.fbil.org.in/wasdm/refrates/fetchfiltered?fromDate=YYYY-MM-DD&toDate=YYYY-MM-DD&authenticated=false`.
- This is FBIL reference-fixing JSON, not RBI DBIE interbank OHLC. It covers the Oct-26/Nov-02 BPCL Russia event window, not the June/August UAE cargo windows. RBI Reference Rate Archive original XLSX was not found in the inspected Library inventory; do not relabel the FBIL payload as an RBI XLSX.

## 7. Remaining evidence gates
| Gate | Status |
|---|---|
| UAE HS8 27090010 import Value + Quantity row / totals | PASS (reused C474) |
| FY2025-26 HS mapping snapshot QA | PASS (reused C480) |
| NSE Full Bhavcopy raw files for UAE H0/H+1/H+3/H+5 sessions | PASS: 200-file raw archive manifest, selected hashes and EQ/date QA |
| NSE UDiFF ZIPs for the event windows | NOT_CAPTURED; not needed for close-price arithmetic, still separate delivery-data evidence |
| NIFTY ENERGY and NIFTY 50 selected historical OHLC CSVs for all event windows | NOT_CAPTURED |
| Official FBIL raw JSON for 26-Oct–02-Nov reference rates | PASS_REFERENCE_RATE_ONLY |
| RBI Reference Rate Archive original XLSX | NOT_CAPTURED |
| FBIL/RBI reference FX raw payload for June/July/August UAE event dates | NOT_CAPTURED in the recovered artifact |
| DGCIS/TIA extraction receipt, filter snapshot, CAPTCHA/export and timezone-aware extraction timestamp | NOT_CAPTURED |
| HPCL/IOC UAE cargo-specific public reporting | PARTIAL (Reuters trade-source reports; not issuer filings) |
| BPCL UAE cargo-specific evidence | UNKNOWN |
| H+1/H+3/H+5 raw stock returns | PASS (date-anchored price-only) |
| H+1/H+3/H+5 market-adjusted abnormal returns | NOT_TESTED; index OHLC absent |
| Causal UAE trade → issuer → stock impact | UNKNOWN |

## 8. Acceptance decision
GCR is **PARTIAL / NOT ACCEPTED / NOT 100% COMPLETE**. C484 closes the missing raw stock-price leg for the identified UAE cargo event dates, and it corrects the incomplete C483 inventory. It does not close index-adjusted event-study, TIA provenance, RBI archive XLSX, or BPCL-specific procurement proof. No causal or trading signal is authorized.

## 9. Next bounded task
Acquire or locate the already-existing official NIFTY ENERGY and NIFTY 50 selected OHLC CSVs for 11-Jun, 29-Jul, 13-Aug event windows and the TIA receipt/filter evidence. Search Library root and named folders before asking for any upload; never request the four UAE trade workbooks or the 200-session raw Bhavcopy archive again. For RBI/FX, reuse the recovered FBIL raw artifact for its Oct event window; only request/use an RBI archive XLSX if it is needed as a separate source-validation requirement. No workflow dispatch or PR merge.

## 10. Invariants
₹0 spend; official/public sources only; no paid APIs/subscriptions; no external contact; no synthetic rows/timestamps; no HS8 issuer imputation; no UAE issuer allocation from national totals; no Dubai/Middle East-to-UAE substitution; UNKNOWN neither PASS nor FAIL; production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 and fixed-63 cohort unchanged; no workflow dispatch, production integration or PR merge.
