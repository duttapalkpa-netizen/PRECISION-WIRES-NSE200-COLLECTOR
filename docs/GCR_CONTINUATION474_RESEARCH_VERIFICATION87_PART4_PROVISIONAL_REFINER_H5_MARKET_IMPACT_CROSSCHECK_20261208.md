# GCR Continuation 474 — Research Verification 87, Part 4
**Date:** 2026-12-08  
**Research chain:** Trade → Commodity → Indian Listed Company → Stock Market Impact  
**Status:** PARTIAL — secondary-source cross-check only; official event panel still blocked

## 1. Scope and reuse
Continued from Part 3's single next action. Reused the already captured EIA Brent H+0–H+5 series and the existing 26-Oct-2026 NSE workbook rows. No repeat download of 05–26 Oct data and no rework of UAE HS8 Value/Quantity validation.

Event anchor remains BPCL's 26-Oct-2026 Russian-crude sourcing update. H+0 = 26-Oct; H+1 = 27-Oct; H+3 = 29-Oct; H+5 = 02-Nov-2026. H+2 = 28-Oct and H+4 = 30-Oct.

## 2. Secondary-source market-price cross-check
Daily closes retrieved from public secondary history pages (not official exchange payloads):
- BPCL: 26-Oct 290.40; 27-Oct 295.60; 29-Oct 289.20; 02-Nov 293.05.
- IOC: 26-Oct 130.85; 27-Oct 131.75; 29-Oct 130.41; 02-Nov 134.59.
- HPCL: 26-Oct 343.45; 27-Oct 354.00; 29-Oct 347.15; 02-Nov 340.55.
- NIFTY ENERGY: 26-Oct 35,022.35; 27-Oct 35,261.85; 29-Oct 35,299.00; 02-Nov 36,329.85.

Simple close-to-close returns from 26-Oct close:
| Security / index | H+1 (27-Oct) | H+3 (29-Oct) | H+5 (02-Nov) |
|---|---:|---:|---:|
| BPCL | +1.7906% | -0.4132% | +0.9125% |
| IOC | +0.6878% | -0.3363% | +2.8582% |
| HPCL | +3.0718% | +1.0773% | -0.8444% |
| NIFTY ENERGY | +0.6838% | +0.7899% | +3.7333% |

Descriptive excess vs NIFTY ENERGY (company return minus index return):
| Security | H+1 | H+3 | H+5 |
|---|---:|---:|---:|
| BPCL | +1.1068 pp | -1.2031 pp | -2.8208 pp |
| IOC | +0.0040 pp | -1.1262 pp | -0.8751 pp |
| HPCL | +2.3879 pp | +0.2874 pp | -4.5777 pp |

These are provisional calculations from secondary price pages; they are NOT accepted as official NSE returns, and NIFTY ENERGY is a sector comparator, not a full risk model. The pattern is mixed: all three refiners rose H+1, all underperformed the sector index by H+5. It does not establish a causal effect of the Russian-crude procurement update.

## 3. Commodity and FX controls
EIA Brent H+0–H+5 is reused from Part 3: USD128.12/bbl on 26-Oct to USD107.39/bbl on 02-Nov (-16.1801%). Brent is not a refinery's landed crude cost or grade differential.
FEDAI's official weekly average USD/INR table reports 95.1525 for 26–30 Oct and 94.5450 for 02–06 Nov. This is a weekly average control, not a daily RBI reference-rate series; it cannot replace the pending daily FX export.

## 4. Official-source gate
- NSE's official All Reports page confirms the CM-UDiFF Common Bhavcopy Final ZIP format and provides the 30-Oct-2026 archive listing. The direct historical ZIP payloads for the required sessions were not successfully downloaded in this run; no ZIP bytes, CSV rows or SHA-256 hashes are claimed.
- NSE official Historical Reports lists Security-wise Price Volume Archives and Historical Index Data. The exact official security/index payloads for the event window remain NOT_CAPTURED.
- RBI Reference Rate Archive is an official route, but the daily USD reference-rate export for 26-Oct–02-Nov remains NOT_CAPTURED.
- No official TIA receipt/CAPTCHA export metadata or DGCIS mapping vintage was added in this part; Part 1's UAE HS8 row-level reconciliation remains intact, provenance still PARTIAL.

## 5. Acceptance
- Secondary-source H+1/H+3/H+5 price cross-check: DIAGNOSTIC ONLY.
- Secondary NIFTY ENERGY excess-return arithmetic: DIAGNOSTIC ONLY.
- Official NSE security/index payload + daily RBI FX join: BLOCKED / NOT_CAPTURED.
- H+1/H+3/H+5 official market-adjusted returns: NOT_TESTED.
- Event-caused stock impact: UNKNOWN; no causal attribution and no trading signal.
- Overall Part 4: PARTIAL, NOT PASS.

## 6. Sources
- NSE All Reports: https://www.nseindia.in/all-reports
- NSE Historical Reports: https://www.nseindia.in/static/resources/historical-reports-capital-market-daily-monthly-archives
- RBI Reference Rate Archive: https://www.rbi.org.in/Scripts/ReferenceRateArchive.aspx
- FEDAI Weekly Average Rates (26-Oct–06-Nov-2026): https://www.fedai.org.in/DocumentUploadFiles/RevaluationRates/Weekly_Average_Rates__06%20November%202026.pdf
- BPCL history: https://stockanalysis.com/quote/nse/BPCL/history/
- IOC history: https://www.equitypandit.com/historical-data/IOC
- HPCL history: https://trendlyne.com/share-price/performance/556/HINDPETRO/hindustan-petroleum-corporation-ltd/
- NIFTY ENERGY history: https://www.setugeo.com/market/indices/NIFTY_ENERGY

## 7. Constraints
₹0 spend; free public sources only; no paid API/subscription; no external contact; no synthetic data; no issuer HS8 imputation; no change to fixed-63 cohort, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engines A–E; no PR merge. UNKNOWN is neither PASS nor FAIL.

## Next single action
Obtain the official NSE UDiFF CM payloads for 27, 28, 29, 30-Oct and 02-Nov-2026, official NIFTY ENERGY/NIFTY50 daily history for 26-Oct–02-Nov, and RBI daily USD reference rates for 26-Oct–02-Nov. Retain raw files, exact URLs, extraction times and SHA-256 before recalculating the event window.
