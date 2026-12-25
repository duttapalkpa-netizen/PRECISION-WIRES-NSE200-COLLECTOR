# GCR Continuation 485 — Official NSE index-close panel join and market-adjusted UAE event returns
Date: 2026-12-08 (Asia/Kolkata)
Scope: Continue from C484. Reuse the Library's 200-session raw NSE Full Bhavcopy archive and the existing Macro-Geo source-linked NSE index-close panel. Do not repeat raw stock extraction or the UAE HS8 QA.

## 1. Continuity / source preflight
- Current Master Continuity Ledger and C484 report were fetched before work. C484 already recovered the 200-session raw Full Bhavcopy archive and calculated stock-only H+1/H+3/H+5 returns for three UAE cargo reports.
- Reused C484 raw stock archive: `nse-200-session-raw-archive-5.zip`, 26,279,303 bytes, SHA-256 `3c15ceb5cd6cb3270515090eb8393d22f8ca609a6032d0d7e128c5b78fb57494`.
- Reused Library `macro-geo-p0-event-study (5).zip`, SHA-256 `556c34423aaaa9b50033098136a662e6546f9922f10aa1a7fcb8a43b8c9b660d`.
- Extracted `data/external/market_panel.csv`: 5,232 rows, 12 series, date range 2015-08-04 to 2026-10-23, SHA-256 `8af9e085fb68844a89cf185c933a0433f1423eb99408a4e0f3c21046aa98ed34`.
- Key `(DATE,SERIES)` uniqueness QA: 0 duplicate keys. All 24 required event/horizon observations (3 events × 4 dates × 2 index series) exist for NIFTY 50 and NIFTY ENERGY.
- Each market-panel row labels its source as `NSE daily index close archive`, carries an official NSE archive URL of the form `https://nsearchives.nseindia.com/content/indices/ind_close_all_DDMMYYYY.csv`, and includes `OBSERVED_AT_UTC`. The source-linked normalized panel was captured 26-Oct-2026. Original per-day index CSV bytes were not preserved inside this ZIP; direct download of the referenced NSE CSV was attempted but returned an access error. Therefore source-linked index close values are usable for this descriptive close-to-close calculation, while original raw index CSV custody remains PARTIAL.
- This panel contains closing levels, not full OHLC. Do not label it as a retained raw OHLC archive.

## 2. Calculation
For each event and each horizon:
- Stock raw return = `(stock close at H+n / stock close at H0 - 1) × 100`, from the C484 original Full Bhavcopy rows.
- NIFTY 50 return and NIFTY ENERGY return = same close-to-close formula using the source-linked NSE index-close panel.
- Market-adjusted excess (descriptive) = stock raw return − NIFTY 50 return.
- Sector-relative excess (descriptive) = stock raw return − NIFTY ENERGY return.
- These are simple return differences, not a CAPM/market-model abnormal return, not matched-control inference, and not causal effects.

## 3. Benchmark return controls
| Event H0 | NIFTY 50 H+1 / H+3 / H+5 | NIFTY ENERGY H+1 / H+3 / H+5 |
|---|---:|---:|
| 11-Jun-2026 | +1.9917% / +3.5729% / +4.3451% | +1.5225% / +3.2582% / +4.6601% |
| 29-Jul-2026 | +0.2761% / +2.1612% / +1.5441% | +0.3483% / +1.9812% / +1.7011% |
| 13-Aug-2026 | -0.1224% / -0.9877% / -0.6722% | -0.3516% / -0.2879% / -1.3912% |

## 4. Stock excess return results
Values below are H+1 / H+3 / H+5. Positive values indicate outperformance versus the stated index; negative values indicate underperformance.

### HPCL UAE Murban report — 11-Jun-2026
Event timestamp 14:43 HKT = 12:13 IST, before NSE cash close.
| Symbol | Raw stock return | Excess vs NIFTY 50 | Relative vs NIFTY ENERGY |
|---|---:|---:|---:|
| BPCL | +5.5876 / +8.9925 / +10.4592 | +3.5959 / +5.4196 / +6.1141 | +4.0650 / +5.7343 / +5.7991 |
| IOC | +4.9911 / +8.0974 / +8.8424 | +2.9994 / +4.5245 / +4.4972 | +3.4685 / +4.8392 / +4.1823 |
| HINDPETRO | +6.3440 / +9.8715 / +9.8168 | +4.3523 / +6.2985 / +5.4717 | +4.8215 / +6.6132 / +5.1567 |

### IOC Abu Dhabi Upper Zakum report — 29-Jul-2026
Reuters article timezone is unresolved; this remains a date-only anchor and publication-time alignment is PARTIAL.
| Symbol | Raw stock return | Excess vs NIFTY 50 | Relative vs NIFTY ENERGY |
|---|---:|---:|---:|
| BPCL | -0.5041 / +3.9540 / +2.7883 | -0.7802 / +1.7928 / +1.2442 | -0.8524 / +1.9728 / +1.0872 |
| IOC | -0.1213 / +2.5623 / +2.7764 | -0.3974 / +0.4011 / +1.2323 | -0.4697 / +0.5810 / +1.0753 |
| HINDPETRO | -1.0948 / +0.5729 / +0.5602 | -1.3709 / -1.5883 / -0.9840 | -1.4432 / -1.4084 / -1.1410 |

### HPCL Murban tender — 13-Aug-2026
Reuters/ET update 09:50:58 IST, before NSE cash close; tender contains 3m barrels Murban and 1m Oman crude. Only Murban is classified as UAE-grade.
| Symbol | Raw stock return | Excess vs NIFTY 50 | Relative vs NIFTY ENERGY |
|---|---:|---:|---:|
| BPCL | +1.4127 / -1.4921 / -2.0000 | +1.5351 / -0.5044 / -1.3278 | +1.7643 / -1.2041 / -0.6088 |
| IOC | -1.4841 / -2.6148 / -3.9576 | -1.3617 / -1.6272 / -3.2854 | -1.1325 / -2.3269 / -2.5664 |
| HINDPETRO | -4.9376 / -6.8465 / -7.5592 | -4.8153 / -5.8589 / -6.8869 | -4.5860 / -6.5586 / -6.1680 |

## 5. Interpretation boundaries
- Close-to-close H+1/H+3/H+5 raw stock returns are PASS under C484's original NSE Full Bhavcopy date/symbol/series validation.
- Market- and sector-relative calculations are now COMPUTED from the source-linked official NSE index-close panel, with 24/24 required index observations present and zero duplicate keys. They are descriptive index-adjusted returns, not raw OHLC file verification.
- The 29-Jul IOC article timestamp lacks timezone, so the date anchor may not prove whether H0 close occurred after publication. Preserve this timing uncertainty; do not shift the anchor by assumption.
- BPCL has no equivalent UAE-origin cargo-specific public evidence in the retained source set. BPCL's returns in the HPCL/IOC windows are peer-response observations, not evidence of BPCL UAE procurement.
- HPCL/IOC cargo evidence remains public Reuters/trade-source reporting, not issuer-primary filings. UAE national HS8 import totals are not allocated to named refiners.
- No matched control, multiple-testing adjustment, event-overlap model, cost/market microstructure adjustment or causal identification was performed.

## 6. Reproducible output
- CSV: `data/gcr/GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv`
- 9 event-symbol rows; 3 event anchors × 3 listed refiners.
- CSV SHA-256: `83f5e9826e66cd173a0834cbe2a9fb1df3410c805aa871d6ed3280eae7f1455a` (verified against the compact 9-row GitHub CSV bytes).
- Commit: `9b57bdc509bfe977400d30c54d85d0ecdbfea95d`.
- Source hashes: raw stock archive `3c15ceb5cd6cb3270515090eb8393d22f8ca609a6032d0d7e128c5b78fb57494`; index panel `8af9e085fb68844a89cf185c933a0433f1423eb99408a4e0f3c21046aa98ed34`; containing P0 ZIP `556c34423aaaa9b50033098136a662e6546f9922f10aa1a7fcb8a43b8c9b660d`.

## 7. Updated acceptance
| Gate | Status |
|---|---|
| UAE HS8 27090010 import Value/Quantity | PASS (C474 reused) |
| FY2025-26 HS mapping snapshot QA | PASS (C480 reused) |
| Original NSE Full Bhavcopy H0/H+1/H+3/H+5 stock rows | PASS (C484) |
| Raw stock H+1/H+3/H+5 close returns | PASS (C484) |
| NIFTY 50 / NIFTY ENERGY source-linked close rows for 3 UAE event windows | PASS for normalized close panel, 24/24 rows |
| Market/sector-relative H+1/H+3/H+5 returns | COMPUTED / DESCRIPTIVE PASS |
| Original per-day NIFTY index CSV bytes / SHA-256 | PARTIAL / NOT_CAPTURED |
| NIFTY index OHLC (not just close) | NOT_CAPTURED |
| FBIL reference JSON for June/July/Aug event windows | NOT_CAPTURED |
| RBI Reference Rate Archive original XLSX | NOT_CAPTURED |
| TIA extraction receipt/filter/CAPTCHA/export/timezone | NOT_CAPTURED |
| HPCL/IOC UAE cargo proof | PARTIAL (secondary trade-source reports) |
| BPCL UAE cargo proof | UNKNOWN |
| Causal UAE trade → issuer → stock impact | UNKNOWN |

## 8. Decision and next bounded work
The UAE cargo windows now have raw NSE stock returns and source-linked NIFTY 50/NIFTY ENERGY close-adjusted descriptive returns. This closes the missing market-adjustment calculation for those three windows at normalized close-panel level. GCR remains PARTIAL / NOT ACCEPTED / NOT 100% COMPLETE because TIA provenance, original index CSV/OHLC custody, June/July/Aug FX controls, issuer-primary procurement evidence and causal identification remain open. Do not claim a causal procurement effect or a trading signal.
Next task: locate the already-existing TIA receipt/filter snapshot and original index CSVs in remaining Library/Actions artifacts; if unavailable, document the precise access/provenance limitation. Do not ask for the 200-session raw NSE archive or UAE trade workbooks again.

## 9. Invariants
₹0; no paid APIs/subscriptions; no external contact; no synthetic rows/timestamps; no HS8 issuer imputation; no Dubai/Middle East-to-UAE substitution; UNKNOWN neither PASS nor FAIL; no production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 or fixed cohort changes; no workflow dispatch or PR merge.


## 10. C486 addendum — BPCL public UAE-origin sourcing evidence (web review)
- Reuters report dated 03-Nov-2025 states BPCL purchased 2 million barrels of Abu Dhabi Upper Zakum crude for December loading, with ADNOC Trading identified by one source as supplier. This is a company-specific historical UAE-origin cargo report (secondary trade-source reporting), but it is outside the 2026 event windows analysed above.
- Reuters report dated 21-Jan-2026 says BPCL was in the market under a separate tender for UAE Murban and was expected to finalize it later that week. This is tender intent, not confirmation of a completed cargo.
- Reuters report dated 16-Jun-2026 says IOC and BPCL together bought a combined 6 million barrels of Abu Dhabi oil so far that month. The report does not disaggregate volume by company; do not allocate any part to BPCL or IOC individually.
- BPCL's official Q4 FY2025-26 investor-call transcript (20-May-2026) mentions Middle Eastern spot grades such as Murban being available in the market, but does not confirm a completed BPCL UAE purchase or volume.
- Revised classification: BPCL has historical UAE cargo-specific public-reporting evidence (2m barrels Upper Zakum for Dec-2025 loading) and 2026 UAE tender/combined-purchase context; 2026 BPCL-specific completed cargo quantity and event date remain UNKNOWN. This does not create a BPCL-specific 2026 event-study anchor.
- Sources: https://economictimes.indiatimes.com/industry/energy/oil-gas/bharat-petroleum-corporation-limited-bpcl-buys-upper-zakum-crude-for-december-to-replace-russian-oil-sources-say/articleshow/125045452.cms ; https://economictimes.indiatimes.com/industry/energy/oil-gas/bpcl-buys-iraqi-oman-crude-via-one-year-import-tenders-sources-say/articleshow/126919155.cms ; https://www.marketscreener.com/news/adnoc-sells-at-least-30-million-barrels-crude-in-supply-boost-sources-say-ce7f5cdfdb81f02c ; https://www.bharatpetroleum.in/pdf/conferencecallrecording/bpcl-transcript-q4-investor-concall-d4352b.pdf
