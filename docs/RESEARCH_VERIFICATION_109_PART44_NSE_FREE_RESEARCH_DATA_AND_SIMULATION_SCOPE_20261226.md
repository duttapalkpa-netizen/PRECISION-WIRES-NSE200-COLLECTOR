# PRECISION-WIRES V11.3 — Research Verification 109, Part-44

Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Mode: HIGH-IMPACT EVIDENCE-FIRST
Scope: Reconcile NSE's free research-data threshold, eligibility/use restrictions, and the separate exchange test/simulated-market facility. No institutional application/contact; no backtest.
Preflight HEAD: e2c326af76cb150a6163202b269f18107d6486b3
Ledger before Part-44: blob 3aa5a50ceb88acb1c6d4f2abb9e4f3a495f8704f
Part-43 report blob: 7d8dd261f773b5c97c9a18b8c04a49a16fec966b
Part-43 QA blob: fd3ee4bb0494438ac27365c1fac3adfd2562a7a9

## 1. New official NSE evidence PASS
A. NSE Website Disclaimer: https://betanseapi.nseindia.com/static/nse-disclaimer
- Page states that research-oriented data (excluding data for commercial, speculative or investigative purposes) may be accessed/downloaded without cost up to an aggregate 2 GB threshold referenced to SEBI's 20-Dec-2024 circular.
- The same page expressly limits access/use/download to individuals from accredited academic institutions, recognized research organizations and think tanks; it also describes possible NDA execution and periodic usage/progress reports.
- This is a free-of-charge threshold, not a general public entitlement. The eligibility and use conditions remain separate and cumulative as published.
- The project is an individual swing-momentum research project. The wording excluding speculative purposes creates a material purpose-classification question; this report does not make a legal determination or assume the project qualifies.

B. NSE Test & Simulated Market Facility: https://betanseapi.nseindia.com/static/trade/platform-services-test-and-simulated-market-facility
- Page updated 23-Dec-2026.
- NSE describes Test Market Facility as being provided to exchange members for testing their software, with user IDs allotted to members/vendors based on request.
- The page's Simulated Environment is described in the context of exchange system releases and mock testing before live rollout.
- This is not evidence of permission for an individual retail researcher to run historical equity strategy backtests using public website data. No test-market account or facility access was requested.

C. NSE Data & Analytics:
https://betanseapi.nseindia.com/static/nse-data-and-analytics
https://betanseapi.nseindia.com/static/nse-data-and-analytics/data-information-vending
- NSE identifies EOD/historical data and corporate data as separate data-vending products, with subscription inquiry and tariff information.
- This is a distinct licensed/subscription product route; no purchase or paid request made. ₹0 remains mandatory.

D. Current NSE Terms of Use (retrieved 26-Dec-2026):
https://betanseapi.nseindia.com/static/nse-terms-of-use
- Section 8 expressly restricts use of website data/content for gaming, virtual trading or simulation and separately controls copying/storage.
- Section 9 prohibits systematic or automated data collection.
- No legal opinion is offered; these are recorded as published operational conditions.

## 2. Decision — what this clarifies
- NEW PASS: Free research-oriented data threshold and its eligibility/use conditions are now recorded separately.
- NEW PASS: Exchange test/simulated-market facility is explicitly scoped to member/vendor software testing and exchange release simulation; it is not treated as retail historical-backtest authorization.
- NEW PASS: EOD/historical data is identified as a distinct NSE Data & Analytics product category.
- No general public free-use or retail-backtest permission is inferred from the 2 GB threshold.
- Under the user's standing no-institutional-application/contact constraint, no eligibility request, NDA, subscription inquiry, or external contact is pursued.
- The current permission/use gate remains closed for new NSE collection and historical simulation. This is an operational evidence gate, not a legal conclusion.

## 3. Minimum cohort and prior integrity results — reused, not rerun
- Four retained MII files: byte metadata PASS_REUSED Part-40; SHA-256/gzip/schema/internal ISIN PASS_REUSED Part-33. No raw-file inspection or rehash.
- Official MSD/67344: dual MII population labels and PrtdToTrad=3 BSE-listed definition PASS_REUSED Part-41.
- INE551C01044 / SHUKRAMED: 20-Nov symbol+series concordance PASS_REUSED only; not PIT membership. 19-Nov PIT membership not established; CM file has no ISIN.
- INE467D01017 / BRAHMVIRAT: MII EQ vs CM BE remains non-equivalent; no coercion.
- No newly admitted PIT row; no backtest was run.

## 4. Execution safeguards
No new NSE data download, scraping, automated collection, endpoint probing, raw MII/Bhavcopy inspection/reprocessing, rehash, institutional application, subscription inquiry, external contact, workflow dispatch, backtest, production edit, merge or spend.
₹0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged.

Decision:
PART44_NSE_FREE_RESEARCH_DATA_THRESHOLD_CONFIRMED__INSTITUTIONAL_AND_PURPOSE_LIMITS_RETAINED__TEST_SIM_FACILITY_NOT_RETAIL_BACKTEST_AUTHORIZATION__EOD_HISTORICAL_PRODUCTS_IDENTIFIED__NO_NEW_DATA_COLLECTION_OR_BACKTEST
