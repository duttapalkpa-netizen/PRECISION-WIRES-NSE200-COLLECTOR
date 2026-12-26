# PRECISION-WIRES V11.3 — Research Verification 109, Part-45
Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — regulatory data-use boundary
Preflight HEAD: ba1c224cf2df6edb9e8272b01603b5107fbb7366
Master Ledger blob: aaa9c9362cf07d539a7a18e9e3425a349f4f4568
Part-44 report blob: a57f29513857391d786770260d4fd0e209ad17f1
Part-44 QA blob: 2fadc9c5270d6d45e7c13128bd035b76aed91234

## New official source PASS
SEBI Circular No. HO/47/17/12(11)2025-MRD-POD3/I/11107/2026, dated 08-May-2026:
https://www.sebi.gov.in/legal/circulars/may-2026/norms-for-sharing-and-usage-of-price-data-for-educational-purposes_101293.html
Official PDF:
https://www.sebi.gov.in/sebi_data/attachdocs/may-2026/1778242522289.pdf

The circular states:
- Effective 01-Jul-2026, market price data may be shared for investor education and awareness activities without monetary incentives to participants, with a 30-day lag for both sharing and usage.
- NISM may access market price data with a one-day lag only for its simulation lab, under an appropriate legal agreement.
- The circular also requires due diligence and legal-agreement provisions to prevent misuse and maintain an audit trail.
- This is a scoped educational/awareness framework; it is not a general licence for all individual research, trading decision support, investment recommendation, or private strategy backtesting.

## Project-scope reconciliation
- PRECISION-WIRES' stated objective is swing-momentum discovery for NSE equities over 1–5 trading sessions, including prospective target/catalyst/risk signals. That is not demonstrated to be an investor-education/awareness programme.
- No NISM affiliation, NISM simulation-lab use, legal agreement, or educational-programme status is evidenced. The one-day NISM exception is therefore not applicable on current evidence.
- The 30-day educational lag cannot be treated as permission for this project's short-horizon trading research. Nor does a 30-day lag itself resolve NSE copyright, contract, automated-collection, storage, or simulation terms.
- No legal opinion or conclusion about statutory applicability is offered. This is a conservative source-admissibility and project-control decision.

## New PASS / reused PASS
- NEW OFFICIAL PASS: SEBI circular identified, read and its 30-day educational-use rule and NISM-only simulation-lab exception recorded.
- PASS_REUSED: NSE current Terms of Use Sections 8–9; NSE Data Sharing & Usage Policy; NSE research-data eligibility pages; Part-44 EOD/historical product distinction.
- PASS_REUSED: four retained MII integrity results and MSD/67344 population/value-3 semantics. No raw data reprocessed.

## Operational decision
- Do not invoke the 30-day educational exception for V11.3's short-horizon swing-trading research.
- Do not invoke the NISM one-day exception.
- No NSE/BSE price data collected, scraped, bulk-downloaded, reprocessed, or backtested in this part.
- Keep existing fail-closed permission gate and permission JSON unchanged. No permission record or approval fabricated.
- No institutional application/contact; no paid route; ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged.

Decision:
PART45_SEBI_30DAY_EDUCATIONAL_PRICE_DATA_RULE_CONFIRMED__NISM_ONE_DAY_EXCEPTION_SCOPED_TO_NISM_SIMULATION_LAB__NOT_APPLIED_TO_V11_3_SWING_RESEARCH__NO_DATA_COLLECTION_OR_BACKTEST
