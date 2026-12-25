# GCR Continuation 486 — Remaining Library evidence gate and BPCL UAE sourcing update
Date: 2026-12-08
Scope: Continue from C485 and the current Master Continuity Ledger. Do not re-upload or re-run already verified UAE workbooks, 200-session stock archive, or event calculations.

## 1. Library-first search result
- Rechecked the UAE GCR folders, NSE/index folders, root Library metadata, and the saved conversation/asset inventory for:
  - TIA query receipt, filter parameters, CAPTCHA completion, export receipt, timezone-aware extraction metadata;
  - original daily NIFTY ENERGY/NIFTY50 index CSVs for the three UAE event windows;
  - original RBI/FBIL FX files for June/July/August 2026.
- UAE Import Value/Quantity and Export Value/Quantity workbooks remain present and verified (C483); the mapping workbook remains QA PASS (C480).
- The only TIA-related matches in the saved conversation export are procedural instructions and discussion of TIA filtering for Peru; they are not a UAE TIA receipt or export audit record. The four `DGCIS_DATA (1)-(4).csv` files in `/GCR` are Peru country datasets, not UAE or TIA receipts. No actual UAE TIA receipt/filter/CAPTCHA/export file was identified in the searched Library folders.
- The Macro-Geo P0 ZIP contains the source-linked normalized NSE index-close panel, but not the original daily index CSV bytes. The per-date official NSE URLs are present in panel rows; direct download attempts returned access errors. No original selected index OHLC CSV file was found in the inspected Library inventory.
- The Macro-Geo P0 `usd_inr.csv` is explicitly a community mirror of RBI/FBIL reference rates, not an official direct RBI/FBIL raw payload. The separate FBIL raw JSON artifact retained in prior continuity work covers the October event window, not the June/July/August UAE event windows. No RBI XLSX or official FBIL raw JSON for those three windows was identified in the searched Library/Actions evidence.

## 2. BPCL UAE-origin public evidence update
- Reuters, 03-Nov-2025: BPCL purchased 2 million barrels of Abu Dhabi Upper Zakum for December loading; ADNOC Trading was named by one source as supplier. Company-specific historical cargo evidence, but outside the 2026 event windows.
- Reuters, 21-Jan-2026: BPCL was in the market under a separate tender for UAE Murban and was expected to finalize it later that week. Tender intent only, not proof of completed purchase.
- Reuters, 16-Jun-2026: IOC and BPCL together bought a combined 6 million barrels of Abu Dhabi oil so far that month. No company-level split is reported; do not allocate any barrels to either issuer.
- BPCL official Q4 FY2025-26 investor-call transcript, 20-May-2026: management mentions Middle Eastern spot grades such as Murban being available, but does not confirm a completed UAE cargo or quantity.
- Classification: BPCL historical UAE cargo-specific public reporting PARTIAL/PUBLIC-SECONDARY; 2026-specific completed BPCL cargo quantity/date UNKNOWN. This does not create a BPCL-specific 2026 event anchor. No issuer-primary UAE-origin volume disclosure found.

## 3. Event-study status carried forward from C485
- The three event windows (HPCL Murban 11-Jun, IOC Upper Zakum 29-Jul, HPCL tender 13-Aug) have original NSE Full Bhavcopy stock H+1/H+3/H+5 returns and source-linked official NSE NIFTY50/NIFTY ENERGY close-adjusted descriptive returns.
- The 9-row market-adjusted CSV is committed at `data/gcr/GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv`; SHA-256 `83f5e9826e66cd173a0834cbe2a9fb1df3410c805aa871d6ed3280eae7f1455a`; commit `9b57bdc509bfe977400d30c54d85d0ecdbfea95d`.
- C485 report was updated with the verified CSV hash and BPCL public-evidence addendum; update commit `466135429c1acf8c95181fc6530486a19c06c6ac`.
- Index adjustment is close-to-close and descriptive (simple stock return less index return), not a CAPM abnormal-return model or causal estimate. 29-Jul IOC publication timezone remains unresolved.

## 4. Acceptance matrix
| Gate | Status |
|---|---|
| UAE HS8 27090010 Value/Quantity workbooks | PASS; reused |
| NSE Full Bhavcopy stock H+1/H+3/H+5 | PASS; reused |
| NIFTY50/NIFTY ENERGY normalized official-source close panel | PASS for 24/24 observations |
| Market/sector-relative H+1/H+3/H+5 | COMPUTED / DESCRIPTIVE PASS |
| Original daily NIFTY index CSV/OHLC bytes + hashes | NOT_CAPTURED |
| TIA receipt/filter/CAPTCHA/export/timezone | NOT_FOUND_IN_SEARCHED_LIBRARY |
| RBI XLSX / FBIL raw FX payload for June/July/Aug | NOT_CAPTURED |
| HPCL UAE cargo evidence | PARTIAL (secondary trade reports) |
| IOC UAE cargo evidence | PARTIAL (secondary trade reports) |
| BPCL historical UAE cargo evidence | PARTIAL (secondary trade report) |
| BPCL 2026 completed cargo quantity/date | UNKNOWN |
| Issuer-primary UAE procurement disclosure | NOT_FOUND |
| Causal Trade → Commodity → Issuer → Stock impact | UNKNOWN |

## 5. Final status / next action
GCR remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE. The requested H+1/H+3/H+5 close-to-close market-adjusted event calculations are now completed at the source-linked normalized-index-panel level, but original index OHLC files, official event-window FX raw payloads, TIA receipt/provenance, issuer-primary UAE procurement disclosures and causal identification remain unresolved. Do not claim that these gates are PASS.
Next bounded task: search any remaining GitHub Actions artifacts for the missing TIA receipt and original index/FX payloads by artifact name/manifest; if absent, close the access/provenance limitation explicitly. Do not ask for the UAE workbooks or 200-session raw stock archive again.

## Sources
- Reuters BPCL Upper Zakum 2025: https://economictimes.indiatimes.com/industry/energy/oil-gas/bharat-petroleum-corporation-limited-bpcl-buys-upper-zakum-crude-for-december-to-replace-russian-oil-sources-say/articleshow/125045452.cms
- Reuters BPCL Murban tender 2026: https://economictimes.indiatimes.com/industry/energy/oil-gas/bpcl-buys-iraqi-oman-crude-via-one-year-import-tenders-sources-say/articleshow/126919155.cms
- Reuters combined IOC/BPCL Abu Dhabi purchases: https://www.marketscreener.com/news/adnoc-sells-at-least-30-million-barrels-crude-in-supply-boost-sources-say-ce7f5cdfdb81f02c
- BPCL official Q4 FY2025-26 transcript: https://www.bharatpetroleum.in/pdf/conferencecallrecording/bpcl-transcript-q4-investor-concall-d4352b.pdf

₹0 spend; no paid sources, no external contact, no synthetic rows/timestamps, no HS8 issuer imputation, no unsupported source promotion, no production/ranking/cohort/CORE-672/engine changes, no workflow dispatch or PR merge; UNKNOWN neither PASS nor FAIL.


## 6. GitHub Actions artifact inventory scan
- Enumerated all 2,578 listed repository Actions artifacts across 26 API pages and filtered artifact names for `TIA`, `DGCIS`, `UAE`, `FBIL`, `NIFTY`, `index`, `RBI`, `macro-geo` and FX terms.
- No artifact named for a UAE TIA receipt/export, DGCIS UAE query, or UAE GCR event study was found.
- Relevant existing artifact families are: `macro-geo-p0-event-study/recovery` (through 22-Nov); `fbil-reference-probes-*` (11-Nov; already documented as October-window reference-rate probes); `niftyindices-p0-historical-probe` and `nse-historical-index-vix-probe` (02-Nov; probe artifacts, not a preserved selected historical OHLC export); `rbi-dbie-*-gsec*` and `fbil-daily-10y-provenance-audit` (G-sec/yield provenance, not USD/INR reference-rate raw files); `nse-market-microstructure-200-session-partial-evidence` (03-Nov; separate market-microstructure evidence).
- Other GCR-named artifacts in the scanned inventory are for Philippines, Malaysia, Thailand and other country cohorts, not UAE. No artifact family supplies the missing UAE TIA receipt or original NIFTY index OHLC payload.
- This closes the bounded GitHub Actions artifact-name inventory check; it does not prove no unlabelled binary could exist outside the listed artifacts, but no matching artifact/manifest was found.
