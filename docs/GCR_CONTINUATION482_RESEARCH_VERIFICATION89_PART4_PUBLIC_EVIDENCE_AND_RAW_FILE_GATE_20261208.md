# GCR Continuation 482 — Research Verification 89 Part 4
Date: 2026-12-08
Scope: Close only newly verifiable public-evidence gaps; preserve all prior PASS artifacts and constraints.

## 1. Official market-file acquisition gate
- Rechecked official NSE All Reports: the interface lists CM-UDiFF Common Bhavcopy Final (ZIP), Full Bhavcopy and Security Deliverable data, and DAT; legacy CM Bhavcopy CSV is explicitly discontinued from 08-Jul-2024.
- The page currently exposes a date selector, but the accessible response did not expose the target 27-Oct, 28-Oct, 29-Oct, 30-Oct and 02-Nov 2026 original download links/payloads. No raw bytes, filenames for all five sessions, retrieval timestamps/timezone or SHA-256 were obtained in this pass.
- Official NSE Indices Historical Data page lists NIFTY ENERGY and NIFTY 50 and exposes index/date selection plus CSV OHLC output. The target 26-Oct–02-Nov 2026 selected CSV payloads were not returned by the accessible page response. No original CSV bytes/hash acquired.
- Status: source route VERIFIED; target raw payloads NOT_CAPTURED. No proxy/secondary data promoted.

## 2. RBI / FBIL original FX file
- Official RBI Reference Rate Archive provides currency selection, date range and Excel download control. The control is visible, but the archive form was not submitted and the original XLSX bytes/hash could not be captured in this session.
- NSE Reference Rate-FBIL page exposes a CSV download control and displays the event-window USD/INR rates: 26-Oct 95.1549; 27-Oct 95.1623; 28-Oct 95.2278; 29-Oct 95.3688; 30-Oct 95.2492; 02-Nov 94.8755. These remain page-displayed observations, not a preserved original FX export.
- Status: official rate rows PAGE-VERIFIED; RBI Excel / FBIL CSV raw bytes and SHA-256 NOT_CAPTURED.

## 3. TIA / DGCI&S receipt gate
- Official DGCI&S FAQ confirms private-user dissemination is aggregate Country × Commodity / Country × Port × Commodity and is payment-based; transaction-level exporter/importer identities and commodity details are not supplied for private use.
- The retained FY2025-26 HS mapping workbook remains a local snapshot QA PASS (C480); it is not a TIA extraction receipt, not evidence of an official TIA query result, and does not establish server byte-equivalence or effective vintage.
- No TIA query receipt, filter snapshot, CAPTCHA completion record, export bytes or extraction timestamp/timezone were captured.
- Under the fixed ₹0/no-paid-access/no-external-contact constraints, paid DGCIS aggregate extraction cannot be completed. Private transaction-level company identities are unavailable through the published private-user route.
- Status: mapping snapshot QA PASS; TIA receipt NOT_CAPTURED / BLOCKED_BY_ACCESS_AND_FEE; no issuer allocation from national HS8 totals.

## 4. Public UAE-origin company-specific procurement evidence — new public reporting, not issuer filings
- Reuters reporting published 11-Jun-2026 says HPCL purchased 4 million barrels of UAE Murban for August delivery from Totsa and Mercuria. This is a public secondary report attributed to market/trade sources, not an HPCL issuer filing. A separate Reuters report published 13-Aug-2026 says HPCL bought 2 million barrels of Murban from BP, 1 million barrels of Murban from PetroChina, and 1 million barrels of Oman crude from Trafigura, with delivery around early October. For that second tender, classify 3 million barrels as Murban and 1 million barrels as Oman; do not describe all 4 million barrels as UAE-origin.
- Reuters reporting published 29-May-2026 says IOC acquired Abu Dhabi's Murban crude from Mercuria for Vadinar and from Totsa for Chennai, but the retrieved report does not quantify the Murban volume. This is also secondary reporting, not an issuer filing.
- No equivalent specific BPCL UAE-origin procurement record was located in this pass.
- IndianOil's official 31-Oct-2026 Q2 FY27 transcript states Middle East was 24% of H1 crude sourcing, with Saudi and Dubai crudes as major components; this remains regional context and does not independently establish UAE customs-origin quantity/value.
- Evidence status: HPCL UAE-grade public-reporting evidence PARTIAL (secondary, trade-source attributed, 3m barrels Murban); IOC public-reporting evidence PARTIAL (Abu Dhabi Murban, unquantified); BPCL UAE-specific procurement UNKNOWN; issuer-primary filing proof NOT_FOUND in this pass. No national HS8-to-issuer imputation.

## 5. Official H+1/H+3/H+5 event-study validation
- H+0 remains 26-Oct-2026; H+1 27-Oct; H+3 29-Oct; H+5 02-Nov.
- Required five-session original NSE UDiFF/Full Bhavcopy, NIFTY ENERGY/NIFTY50 OHLC and raw FX export are still absent. Consequently DATE1/symbol/series validation and official stock/index close-to-close calculations cannot be reproduced from preserved primary raw files.
- Official H+1/H+3/H+5 returns and market-adjusted excess returns remain NOT_TESTED. Causal stock impact remains UNKNOWN. Prior secondary/diagnostic figures remain diagnostic only and are not promoted.

## Acceptance matrix
| Gate | Status |
|---|---|
| NSE UDiFF / Full Bhavcopy original five-session files + hashes | NOT_CAPTURED |
| NIFTY ENERGY / NIFTY50 historical OHLC CSV + hashes | NOT_CAPTURED |
| RBI original Excel / FBIL CSV + hash | NOT_CAPTURED |
| DGCIS FY25-26 mapping snapshot QA | PASS (C480, unchanged) |
| TIA extraction receipt/filter/timezone | NOT_CAPTURED / BLOCKED |
| HPCL UAE Murban public reporting | PARTIAL (secondary reporting; 3m barrels Murban) |
| IOC Abu Dhabi Murban public reporting | PARTIAL (secondary reporting; quantity not stated) |
| BPCL UAE-origin procurement evidence | UNKNOWN |
| Official H+1/H+3/H+5 and market-adjusted event study | NOT_TESTED |
| Causal Trade → Commodity → Issuer → Stock impact | UNKNOWN |

## Final decision
GCR remains PARTIAL / NOT ACCEPTED / NOT 100% COMPLETE. This is an evidence-access and public-disclosure limitation, not a reason to manufacture missing data. The next indispensable action is to obtain the official NSE/Indices/RBI files via their interactive download controls and attach the original TIA export receipt if already lawfully available. If the TIA export requires payment, it remains blocked under ₹0. Do not change any production selector, ranking, threshold, CORE-672 diagnostics, Engines A–E, IPO-PLX V2.0, fixed cohort, or run production workflows; do not merge PRs.

## Sources checked
- NSE All Reports: https://nseindia.in/all-reports
- NSE RBI Reference Rate-FBIL page: https://www.nseindia.in/report-detail/rbi-reference-rate-statistics
- RBI Reference Rate Archive: https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx
- NSE Indices Historical Data: https://www.niftyindices.com/reports/historical-data
- DGCI&S FAQ: https://www.dgciskol.gov.in/faq.aspx
- Reuters HPCL UAE Murban report (11-Jun-2026): https://www.reuters.com/business/energy/indian-refiners-bolster-crude-lpg-supplies-despite-iran-conflict-2026-06-11/
- Reuters HPCL spot-tender report (13-Aug-2026): https://economictimes.indiatimes.com/industry/energy/oil-gas/hpcl-buys-4-million-barrels-of-middle-eastern-crude-traders-say/articleshow/133197659.cms
- Reuters IOC procurement report (29-May-2026): https://www.reuters.com/business/energy/indian-oil-corp-buys-5-million-barrels-crude-west-africa-middle-east-sources-say-2026-05-29/
- IndianOil Q2 FY27 transcript: https://iocl.com/admin/uploads/IOCL_Transcript_Q2_26-27_061126.pdf

All work remains ₹0 spend; official public sources preferred; no paid APIs/subscriptions, external contact, fabricated rows/timestamps, HS8 issuer imputation, unsupported source promotion, or relaxation of UNKNOWN semantics.
