# GCR C507 — Chile Copper / Kaburkaala MoU: Cross-Market Confounder & Relative-Return Reconciliation
**Review date:** 2026-12-09 (Asia/Kolkata)  
**Parent event:** Codelco–Kutch Copper strategic exploration MoU; Codelco release 11-Nov-2026; Adani Enterprises NSE filing 12-Nov-2026 08:22:23 IST.  
**Lane:** Trade → Commodity → Indian Listed Company → Stock Market Impact.

## 1. Preflight / duplicate prevention
Re-read the current Continuity Ledger, GCR Priority Queue, Historical Task Registry and C506 report. C425 Chile HS8/supply-chain evidence, C457 AEL Copper segment financial materiality and C506 event identity / ADANIENT price observations are reused unchanged. No repeat HS8 pair QA, issuer segment extraction, event-source identity audit, BOP/FX cohort work, or C495 return panel.

## 2. New cross-market evidence

### 2.1 Copper benchmark — daily cash settlement diagnostic
Westmetall's published 2026 table displays LME Copper Cash-Settlement observations (USD/tonne):
- 10-Nov: 13,992.00
- 11-Nov: 13,875.50
- 12-Nov: 13,712.00
- 13-Nov: 13,610.00
- 16-Nov: 13,375.00
- 17-Nov: 13,225.50
- 18-Nov: 12,750.00
- 19-Nov: 12,570.00

Calculated simple changes:
- 10→12 Nov: -2.001%
- 11→12 Nov: -1.178%
- 12→13 Nov: -0.744%
- 12→17 Nov: -3.548%
- 12→19 Nov: -8.328%
- 10→19 Nov: -10.163%

**Provenance boundary:** Westmetall is a secondary market-data publisher, not the LME's own primary exchange payload. This is an independently useful benchmark diagnostic only; no raw official LME file, download receipt or SHA-256 was captured. Do not call it an official LME data export.

Source: https://www.westmetall.com/en/markdaten.php/leistungen/en/home.html?action=table&field=LME_Cu_cash

### 2.2 USD/INR — official FBIL reference fixing
NSE's official RBI Reference Rate Statistics page displays FBIL reference rates:
- 11-Nov-2026: ₹93.8075 per USD
- 12-Nov-2026: ₹93.7650 per USD
- 13-Nov-2026: ₹94.1997 per USD

12→13 Nov reference rate change: +0.464% (more INR per USD; INR weaker against USD). This is the FBIL reference fixing, not interbank OHLC or market close. The public page shows a selectable historical date range and CSV download, but the actual CSV payload and SHA-256 were not downloaded/captured in this audit.

Source: https://www.nseindia.in/report-detail/rbi-reference-rate-statistics

### 2.3 Indian equity / sector benchmarks
Government of India DIPAM Market Monitor, 13-Nov-2026 (sources listed by DIPAM include Bloomberg, BSE, NSE, RBI, FBIL, CDSL, NSDL, PIB):
- NIFTY50 close 25,144.30 vs previous close 25,299.35: -0.61%.
- NIFTY METAL close 12,647.90 vs previous close 12,772.60: -0.98%.

Government of India DIPAM Market Monitor, 19-Nov-2026:
- NIFTY50 close 25,514.30 vs previous close 25,227.95: +1.14%.
- NIFTY METAL close 12,299.75 vs previous close 12,222.30: +0.63%.

Sources:
- https://dipam.gov.in/resources/pdf/publication/Market_Monitor-13.11.2026.pdf
- https://www.dipam.gov.in/resources/pdf/publication/Market_Monitor-19.11.2026.pdf

For 12-Nov, a secondary same-day report records NIFTY50 +0.18% to 25,299.35 and Nifty Metal -0.11% to 12,772.60. This is consistent with the 13-Nov DIPAM previous-close fields, but the 12-Nov Nifty Metal day-return itself is not separately accepted as primary in this task.
For 17-Nov, secondary end-of-day reports show NIFTY50 25,387.40 (+0.38%) and Nifty Metal 12,530.30 (+0.58%). These values are diagnostic only; no official DIPAM 17-Nov PDF payload or Nifty Indices CSV was captured here.

Sources:
- https://univest.in/blogs/nifty-metal-prediction-for-tomorrow-13-november-2026
- https://www.alphatribe.in/daily-pulse/market-summary
- https://www.alphave.in/chart/nifty-metal

### 2.4 FPI / DII flows — Government of India published summary
DIPAM Market Monitor dated 19-Nov publishes daily flows (₹ crore):
- 12-Nov: FII +7,831; DII -6,331.
- 13-Nov: FII +5,737; DII -2,254.
- 16-Nov: FII +4,865; DII -3,519.
- 17-Nov: FII +4,195; DII +197.
- 18-Nov: FII +5,867; DII -3,160.

These are broad-market flows and not ADANIENT-specific flows. DIPAM identifies its source set; no underlying NSDL/CDSL raw transaction files or CSV payload/hash were captured. Use as official government-published summary with that limitation.

## 3. ADANIENT relative-return reconciliation
ADANIENT closes/volumes are the C506 secondary historical observations, not raw NSE CM-UDiFF files:
- 12-Nov close ₹2,741.50
- 13-Nov ₹2,688.00
- 17-Nov ₹2,745.10
- 19-Nov ₹2,703.10

Post-announcement 12-Nov close is used as the event-day close anchor because Codelco's 11-Nov release exact publication time is unknown and the 11-Nov close may be contaminated. Returns below are simple close-to-close cumulative returns from 12-Nov close, not event-day intraday returns.

| Window end | ADANIENT cumulative | NIFTY50 cumulative | NIFTY METAL cumulative | ADANIENT minus NIFTY50 | ADANIENT minus NIFTY METAL |
|---|---:|---:|---:|---:|---:|
| 13-Nov H+1 | -1.951% | -0.613% | -0.976% | -1.339 pp | -0.975 pp |
| 17-Nov H+3 | +0.131% | +0.348% | -1.897% | -0.217 pp | +2.028 pp |
| 19-Nov H+5 | -1.401% | +0.850% | -3.702% | -2.250 pp | +2.301 pp |

- H+1 NIFTY50/NIFTY METAL close and changes are supported by DIPAM 13-Nov previous-close and close data; ADANIENT close remains secondary.
- H+3 benchmark closes/returns are secondary only; do not promote to official index data.
- H+5 NIFTY50/NIFTY METAL close and previous-close are DIPAM official government summary; ADANIENT remains secondary.
- Excess-return figures are simple arithmetic return differences (percentage-point spreads), not beta-adjusted abnormal returns, not CAPM estimates, not factor regressions and not causal estimates.
- The sector-relative positive spread at H+3/H+5 occurs while copper prices and NIFTY METAL were falling; it does not prove the Kaburkaala MoU caused ADANIENT outperformance.

## 4. What the evidence now says
1. ADANIENT's initial +0.995% 12-Nov close-to-close gain (from 11-Nov close in C506) was followed by -1.951% on 13-Nov.
2. From the post-announcement 12-Nov close, ADANIENT underperformed NIFTY50 by 1.339 percentage points at H+1 and 2.250 points by H+5.
3. Relative to NIFTY METAL, ADANIENT outperformed by 2.028 points at H+3 and 2.301 points at H+5, but the sector index itself declined cumulatively over those windows.
4. LME cash benchmark diagnostic fell 8.328% from 12 to 19-Nov. This is a major commodity-market confounder for interpreting a copper-linked strategic announcement.
5. USD/INR FBIL reference fixing moved from 93.7650 to 94.1997 between 12 and 13-Nov; the INR weakened 0.464% on this benchmark basis.
6. FII/DII flows were strongly positive for FIIs and negative for DIIs on 12 and 13-Nov, with mixed flows later; these are market-wide, not issuer-specific.
7. Kaburkaala remains exploration-stage optionality, not current copper output, a binding supply contract or booked earnings.

**Conclusion:** No sustained positive broad-market-adjusted response is demonstrated. Sector-relative performance is positive by H+3/H+5, but this is not causal evidence. Copper's sharp drawdown, market/sector conditions, FX and broad institutional flows are competing explanations. Keep causal stock attribution NOT_AUTHORIZED.

## 5. Raw-file acquisition gate status
| Required item | C507 status |
|---|---|
| Official NSE CM-UDiFF raw daily files ADANIENT 10/11/12/13/16/17/18/19 Nov | NOT_CAPTURED; NSE All Reports page confirms date-selectable CM-UDiFF archive availability |
| Official Nifty Indices historical CSV for NIFTY50 and NIFTY METAL | NOT_CAPTURED; official historical-data page exposes index/date selection and CSV download |
| DIPAM official market-monitor summaries 13-Nov and 19-Nov | SOURCE_VERIFIED; underlying market-monitor PDF data read |
| FBIL USD/INR reference fixing 11/12/13 Nov | DISPLAYED_OBSERVATIONS_VERIFIED; CSV bytes/hash NOT_CAPTURED |
| LME copper cash | SECONDARY_DIAGNOSTIC_ONLY; official LME payload NOT_CAPTURED |
| DIPAM FII/DII daily summary 12/13/16/17/18 Nov | SOURCE_VERIFIED; summary values read; underlying NSDL/CDSL payload/hash NOT_CAPTURED |
| ADANIENT price/volume | SECONDARY_DIAGNOSTIC_ONLY; raw NSE CM-UDiFF bytes/hash NOT_CAPTURED |
| Beta-adjusted / regression abnormal return | NOT_TESTED |
| Issuer-specific FPI/DII position attribution | NOT_AVAILABLE |
| Kaburkaala project-specific revenue/cargo/output attribution | UNKNOWN |
| Causal impact | NOT_AUTHORIZED |

Official exchange workflow references:
- NSE All Reports / CM-UDiFF archive: https://www.nseindia.in/all-reports
- Nifty Indices Historical Data CSV selector: https://www.niftyindices.com/reports
- NSE FPI/DII activity page: https://www.nseindia.in/reports/fii-dii

## 6. C507 acceptance
- Cross-market confounder reconciliation: COMPLETE_WITH_LIMITS.
- Official government index-summary observations: PASS_WITH_LIMITS (DIPAM publication, selected dates only).
- Official FBIL reference-rate displayed observations: PASS_WITH_LIMITS (display values; no CSV bytes/hash).
- Copper benchmark: SECONDARY_ONLY.
- ADANIENT returns and volumes: SECONDARY_ONLY.
- Full official raw-file event study: BLOCKED / NOT_CAPTURED.
- Causal attribution: NOT_AUTHORIZED.
- C507 bounded task: COMPLETE; acceptance PARTIAL.
- GCR overall: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## 7. Next unique action
C508 must acquire or read back the actual official NSE CM-UDiFF and Nifty Indices CSV files for 10–19 Nov, plus the official FBIL CSV payload; store original bytes, URLs, retrieval timestamps, SHA-256, schema and row-level QA. For copper, use an accessible official LME source or keep Westmetall explicitly secondary. Then run beta/market/sector-adjusted event study and 20-session abnormal-volume test. Do not repeat C425/C457/C506/C507 completed checks.

## 8. Controls
₹0; free/public sources only; no paid APIs, no external contact, no synthetic rows, no invented timestamps, no national trade-total allocation to issuer, no causal overclaim. Chile remains in fixed-63. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or workflow dispatch. UNKNOWN neither PASS nor FAIL.
