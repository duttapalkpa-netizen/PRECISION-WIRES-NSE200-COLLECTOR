# GCR Continuation 497 — UAE Crude Trade → Listed Issuer → Market Impact Bridge
Date: 2026-12-08 (Asia/Kolkata)
Research lane: Trade → Commodity → Indian Listed Company → Stock Market Impact
Country: United Arab Emirates (UAE / ARE). UAE is outside the immutable fixed-63 cohort; this is a separate Tier-0 trade-exposure watchlist lane and does not alter the 63-country denominator or upstream BOP/FX queue.
Scope: bounded evidence synthesis only; reuse C492 HS8 pair audit and C485/C490/C495 event-study outputs. No production integration.

## 1. Preflight and reuse
- Reopened Master Continuity Ledger through C496, GCR Master Priority Queue, Historical Task Registry and UAE Library folder.
- UAE Library files inspected: /GCR Trade Data/United Arab Emirates/Import/United_Arab_Emirates_Import_Value_INR_USD_FY2025-26.xlsx; matching Import Quantity workbook; and Export Value/Quantity workbooks.
- Reused C492 accepted UAE HS8 alignment: Import Value–Quantity monthly pairs 12/12; strict HS8 count 4,025/4,133. No pair QA rerun.
- Reused C485 event study / C490 H0 reconciliation / C495 9-row stock-event market-adjusted CSV. No NSE recollection or market-return recalculation.
- Exact Library source workbook SHA-256:
  - Import Value: 12a16d9bb3bf17d41bccddb1e57d12c8eb443407e1fd119a1218d86f5fe84d4e
  - Import Quantity: 09268b10928422b7642dd523d3071ca776a3f35ee80e34dd6374e97497e50487
  - Export Value: e436dc3ddf16bfe01e99880f68aced6df8f71c185087d5739a789cb7425b8cae
  - Export Quantity: 880865e0e131291a4f5d9da9c52a0caa0520bc48a8e8c426b0533b69c89dd804
- No TIA UAE extraction receipt, submitted filter payload, extraction timestamp/timezone, download receipt or official-response manifest was found in the inspected Library path; C492 provenance boundary remains unchanged. These are user-held workbooks with byte hashes, not proof of an authenticated TIA receipt.

## 2. Trade → commodity: HS8 result
- India imports from UAE, HS 27090010 (PETROLEUM CRUDE), FY2025-26:
  - Value: USD 15,117,320,080 (USD 15.11732008bn)
  - Quantity: 27,316,298,328 KGS (27.316298328 million tonnes)
  - All 12 monthly value and quantity fields are populated in the same commodity row; C492's 12/12 pair alignment PASS is reused.
- HS 27090010 was not found in the UAE Export Value or Export Quantity workbooks. The evidence in this package is therefore India-import-from-UAE, not an India export channel.
- The calculated ratio USD 0.5534/kg is only an arithmetic unit-value ratio; it is not a crude benchmark price, per-barrel price, realized procurement price or grade differential. No barrel conversion is made because density/grade-level conversion is not established.
- HS8 bilateral totals are national trade statistics. They do not allocate cargoes, supplier contracts, volumes or invoice values to HPCL, IOC, BPCL or any other issuer.

## 3. Commodity identity
- UAE crude grades relevant to the issuer reports include Murban and Upper Zakum. EIA's UAE country profile identifies both as UAE grades; ADNOC's product material describes Murban and Upper Zakum as Abu Dhabi crude grades.
- Commodity transmission to Indian refiners: grade/quality suitability, benchmark differential, freight and war-risk insurance, shipment route, refinery configuration, crude throughput, inventory gains/losses and refined-product cracks/pass-through. These are plausible operating channels; issuer-specific realized margin impact must be evidenced, not assumed.

## 4. Listed issuer bridge — evidence grades
| Issuer | Public evidence | Assessment |
|---|---|---|
| HPCL (NSE: HINDPETRO) | Reuters-reported HPCL purchase of 4m barrels UAE Murban for August delivery from Totsa/Mercuria (11-Jun-2026); Reuters-reported 13-Aug spot tender with Murban cargoes and Oman crude | DIRECT GRADE / PROCUREMENT EVIDENCE; commercial-source reporting, not company-filed cargo allocation. The June report explicitly states UAE origin. |
| IOC (NSE: IOC) | Reuters-reported IOC purchase of 1m barrels Abu Dhabi Murban and 2m barrels Upper Zakum (23-Jan-2026); Lok Sabha Petroleum Committee report records IOC term contract with ADNOC, UAE NOC; IOC Q2 FY27 transcript reports 24% Middle East crude in H1 and says major sources within it were Saudi and Dubai grades | DIRECT GRADE / CONTRACT CHANNEL EVIDENCE. The 24% is Middle East, not a UAE share; exact UAE percentage and event-date allocation remain UNKNOWN. |
| BPCL (NSE: BPCL) | Reuters tender-award table records BPCL purchase of 2m barrels Upper Zakum from ADNOC Trading | DIRECT GRADE PURCHASE REPORT, but source is Reuters market-tender table; no issuer-specific UAE HS8 customs allocation. |

Interpretation:
- HPCL and IOC have direct public grade/procurement evidence connecting their crude slates to UAE-origin grades.
- BPCL has a reported Upper Zakum purchase record.
- None of these records supplies a reconciled company-specific allocation from the national HS27090010 USD 15.117bn / 27.316m tonne totals. Issuer procurement share, UAE-origin annual tonnage, supplier invoices and refinery-level cost impact remain UNKNOWN.
- IOC management states crude sourcing mix and inventory effects; the transcript says Middle Eastern crude was 24% of H1 FY27 sourcing, with Saudi and Dubai grades major within that group, and spot share about 87%. This is issuer-level operational context, not a UAE-only sourcing share.

## 5. Stock market impact — existing event study reused
The C495 dataset contains 9 observations (3 event anchors × BPCL, IOC and HINDPETRO). Event-level mean across the three stocks:

| Event anchor | H+1 mean stock return | H+1 mean abnormal vs NIFTY 50 | H+3 mean stock return | H+3 mean abnormal | H+5 mean stock return | H+5 mean abnormal |
|---|---:|---:|---:|---:|---:|---:|
| HPCL UAE Murban, 11-Jun-2026 | +5.641% | +3.649% | +8.987% | +5.414% | +9.706% | +5.361% |
| IOC Upper Zakum, 29-Jul-2026 | -0.573% | -0.850% | +2.363% | +0.202% | +2.042% | +0.497% |
| HPCL Murban tender, 13-Aug-2026 | -1.670% | -1.547% | -3.651% | -2.663% | -4.506% | -3.833% |

- Means are arithmetic averages of three stock rows, not independent event replications or issuer-specific returns.
- 11-Jun and 13-Aug event timestamps are marked BEFORE_MARKET_CLOSE in the existing source record; 29-Jul remains DATE_ONLY_TIMEZONE_UNRESOLVED. Preserve this event-time distinction.
- The response is heterogeneous: the June anchor is positive, July is modest/mixed, and August is negative through H+5. This directly rejects a simplistic rule that UAE crude purchase/news automatically causes a positive refinery-stock response.
- Abnormal return = stock return minus NIFTY 50 return. It is descriptive, not a causal estimate; sector benchmark, overlapping macro/geopolitical shocks, crude price/freight changes, inventory accounting and product cracks remain potential confounders. No matched-control design or causal regression is added.

## 6. C497 acceptance
- UAE HS27090010 row extraction from the four Library workbooks: PASS (existing source files; exact bytes hashed).
- FY2025-26 HS27090010 import value/quantity totals: PASS arithmetic; pair alignment PASS reused from C492, not rerun.
- UAE export HS27090010 absence in the two inspected export workbooks: PASS as a file-level search result only.
- HPCL direct UAE Murban procurement channel: PASS_WITH_LIMITS (commercial reporting; no company-filed shipment manifest).
- IOC ADNOC/Abu Dhabi crude procurement channel: PASS_WITH_LIMITS (Parliament record + Reuters grade purchase; no UAE-only annual sourcing share).
- BPCL Upper Zakum purchase channel: PASS_WITH_LIMITS (Reuters tender-award table).
- Issuer-specific allocation of national UAE HS8 trade: UNKNOWN / NOT_CAPTURED.
- Event-study market response: DESCRIPTIVE_ONLY; causal impact UNKNOWN / NOT_ESTABLISHED.
- TIA extraction receipt / official filter payload: NOT_CAPTURED.
- Overall GCR: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## 7. Next unfinished task
Do not repeat HS8 pair QA, C485/C490 event study or C495 turnover audit. The next high-value unresolved bridge is **issuer materiality and timing**:
1. Extract public HPCL/IOC/BPCL annual-report or investor-call disclosures for FY2025-26 UAE/Middle-East crude sourcing, refinery crude throughput, crude cost/inventory, and product cracks.
2. Determine whether any issuer disclosure provides UAE-origin share/volume or grade-level procurement period matching the trade/event windows. If not, retain UNKNOWN; do not allocate country totals by market share.
3. Only after a disclosed issuer exposure variable exists, compare it with matured H+1/H+3/H+5 responses and explicitly keep causal status separate.
4. TIA UAE receipt remains a separate provenance dependency; do not relabel the existing workbook bytes as a receipt.

₹0; official/free sources only; no synthetic rows, fabricated timestamps, proxy substitution, paid source, CAPTCHA bypass, external contact or production integration. UAE remains outside fixed-63 denominator. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN neither PASS nor FAIL.

## Sources
- Library raw files: /GCR Trade Data/United Arab Emirates/{Import,Export}/ four FY2025-26 workbooks (hashes above).
- Lok Sabha Standing Committee on Petroleum & Natural Gas, 23rd Report, Review of Policy on Import of Crude Oil (Dec-2023): https://www.sansad.in/getFile/lsscommittee/Petroleum%20%26%20Natural%20Gas/17_Petroleum_And_Natural_Gas_23.pdf?source=loksabhadocs
- IOC Q2 FY27 results-call transcript (31-Oct-2026): https://www.iocl.com/admin/uploads/IOCL_Transcript_Q2_26-27.pdf
- HPCL UAE Murban purchase, Reuters syndicated report (11-Jun-2026): https://www.business-standard.com/amp/industry/news/indian-refiners-secure-crude-lpg-supplies-till-august-despite-iran-war-126061100432_1.html
- HPCL Murban spot tender, Reuters syndicated report (13-Aug-2026): https://economictimes.indiatimes.com/industry/energy/oil-gas/hpcl-buys-4-million-barrels-of-middle-eastern-crude-traders-say/articleshow/133197659.cms
- IOC Murban / Upper Zakum purchases, Reuters syndicated report (23-Jan-2026): https://www.business-standard.com/companies/news/indian-oil-buys-oil-from-angola-brazil-uae-to-replace-russian-crude-126012300496_1.html
- BPCL Upper Zakum tender award, Reuters market tender table: https://www.tradingview.com/news/reuters.com%2C2025%3Anewsml_L1N3WM05L%3A0-hpcl-mrpl-buy-5-million-barrels-of-u-s-mideast-oil/
- EIA UAE country analysis: https://www.eia.gov/international/analysis/country/ARE/
