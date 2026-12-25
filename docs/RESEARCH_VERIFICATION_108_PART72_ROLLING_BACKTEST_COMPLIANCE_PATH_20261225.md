# Research Verification 108 — Part-72 Rolling Backtest Compliance Path (25-Dec-2026)

## Purpose
Preserve the user's primary objective: conduct the fixed rolling backtest as a legitimate, transparent research activity, while avoiding any data use or collection method that creates legal risk. A backtest is a research method, not a justification for unauthorized acquisition or use.

## Decision
PART72_BACKTEST_OBJECTIVE_RETAINED__SEBI_PUBLIC_DISCLOSURE_VALUE_ADDITION_BASIS_CONFIRMED__NSE_SIMULATION_SCOPE_REQUIRES_NARROW_CLARIFICATION__NO_DATA_ACQUISITION_OR_BACKTEST_EXECUTED

## Mandatory preflight
- Re-read Part-71 report and addendum; Part-71 branch head/addendum commit: `38f634db39f0abc2254892092435fac99782b833`.
- No PASS work repeated.
- New isolated branch: `research/part72-rolling-backtest-compliance-path-20261225`, based on Part-71 addendum commit.
- No main merge, production change, external contact, spend, data download or workflow dispatch.

## Evidence-based position
1. SEBI Circular SEBI/HO/DEPA-III/DEPA-III_SSU/P/CIR/2022/25 (25-Feb-2022) says data disclosed in public domain pursuant to regulatory reporting/disclosure mandates should be free for viewing and download in prescribed format and may be used for "value addition purposes". This supports a legitimate basis for individual value-addition research using qualifying public disclosure data; it is not limited in the circular text to institutional users.
   Official source: https://www.sebi.gov.in/legal/circulars/feb-2022/approach-to-securities-market-data-access-and-terms-of-usage-of-data-provided-by-data-sources-in-indian-securities-market_56420.html
2. SEBI Circular SEBI/HO/DEPA-II/DEPA-II_SRG/P/CIR/2024/178 (20-Dec-2024) reiterates the free public disclosure-data principle and establishes a separate policy for research/analysis data not publicly available. The two categories must not be conflated.
   Official source: https://www.sebi.gov.in/sebi_data/attachdocs/dec-2024/1734693561713.pdf
3. SEBI's official Equity Cash Market curation page links to NSE/BSE daily transaction data, security-wise price-volume/deliverable position, and related historical reports. It is an official source directory, not a licence in itself.
   https://www.sebi.gov.in/curation/equity_cash_market.html
4. NSE's official Data Intelligence Portal exposes a Cash Segment (Equities) analysis area, including Security-wise Price Volume Data and Daily Security-wise Delivery Position. This provides a useful official discovery route for mandated public data; the portal description alone does not prove that all required OHLC fields, full history, bulk export, or private backtesting use are covered.
   https://data.nseindia.com/cash-segment
5. NSE Website Terms clause 8 separately mentions gaming, virtual trading and simulation activities; clause 9 restricts systematic/automated collection. The Terms do not define whether a private offline historical research backtest is included in "simulation activities". This creates a genuine interpretive conflict to resolve, not evidence that the user's research is unlawful.
   https://www.nseindia.com/static/nse-terms-of-use

## Four-gate decision for the project
| Gate | Required evidence | Current state | Rule |
|---|---|---|---|
| A. Dataset classification | Proof the exact file/fields are regulatory-mandated public disclosure data and downloadable | PARTIAL; source directories and baskets identified, exact file-by-file classification pending | Do not infer from "public" alone |
| B. Acquisition method | Published download route and page terms; no scraping/endpoint probing | MANUAL PUBLIC DOWNLOAD BASIS ONLY, page-specific check required | Manual user-facing downloads only; no automated harvesting |
| C. Private retention and processing | Terms for local storage, schema validation, PIT/ISIN reconciliation, hashing | CONDITIONAL; exact terms need file-specific check | Private storage, no redistribution; stop if page terms prohibit |
| D. Historical backtesting | Written clarification or qualified legal interpretation that this offline use is not prohibited simulation, or is expressly permitted value-addition | UNRESOLVED | No rolling backtest execution until cleared |

## The exact clarification needed
The question is not whether an individual may do research generally, nor whether public data can be downloaded. It is the narrow interaction between:
- SEBI's direction that regulatory-mandated public disclosure data be downloadable free of charge and usable for value-addition purposes; and
- NSE Website Terms clause 8's restriction on use of website data for "simulation activities".

Ask NSE to confirm whether the following is treated as permissible value-addition research or prohibited simulation:
"An individual's private, offline, historical, non-executing research backtest using only manually downloaded, regulatory-mandated public disclosure data; no virtual/live trading, broker connection, order placement, redistribution, commercial data service, automated scraping, or endpoint probing; outputs retained privately as derived research metrics."

Request written response that separately addresses manual download, private local retention, data parsing, historical price-path testing, derived metrics, and public disclosure of results. Do not misdescribe the objective as purely academic or conceal the speculative swing-momentum purpose. This request is prepared for review only and has NOT been sent.

## Backtest readiness and fixed methodology
The fixed research-only method remains unchanged:
- Entry: next_open
- Target test: intraday_high
- Stop: 3%
- No-target exit: horizon_close
- Targets: +2%, +5%, +10%, +15%, +20%
- Horizons: H+1 through H+5, with the existing target/horizon matrix
- PIT universe, dated Active/Eligible membership, symbol/ISIN continuity and raw-source provenance must PASS before any symbol/session enters the evaluation panel.
- H+3 State calibration requires at least 50 fully matured observations per State; otherwise UNKNOWN.
- Rolling windows must be time-ordered and free of look-ahead leakage. No synthetic data, forward-fill, guessed mapping or fabricated timestamps.

## What can proceed now without prejudging the unresolved gate
- Documentation-only source register: exact official page, dataset name, regulatory-disclosure basis, file format, stated download options, page terms and date coverage.
- Code-only offline regression using synthetic fixtures or user-authored toy fixtures solely to test parsing, date alignment, target/stop logic and leakage controls; never report these as market results or stock-capture metrics.
- Backtest engine unit tests and schema validation against synthetic fixtures, isolated from NSE raw files.
- Prepare immutable manifests and hash/receipt tooling without acquiring restricted datasets.
- Prepare a per-file manual acquisition checklist for use only after the relevant page/file is confirmed eligible.
- Seek narrow written clarification / independent legal interpretation before executing market-data backtests.

## Current status
- Legal route classification and source discovery: PARTIAL_PASS (documentation only).
- Exact dataset-by-dataset terms matrix: NOT_DONE.
- Written interpretation of private offline backtesting: BLOCKED_PENDING_CLARIFICATION.
- New raw NSE/BSE data, receipts and SHA-256: 0 / 0 / 0.
- PIT Active/Eligible accepted rows: 0.
- Historical per-session ISIN continuity accepted rows: 0.
- Fixed Rolling Backtest: BLOCKED_NOT_RUN.
- Matured H+1/H+3/H+5 and 2%–20% capture: NOT_VALIDATED.
- Spend: ₹0.
- No external request sent.

## Next high-impact action
Prepare the dataset-by-dataset public disclosure eligibility matrix for the exact daily OHLC, Bhavcopy, MII and security-master files required by the project, using official NSE/SEBI/BSE page terms and circulars. In parallel, keep the narrow backtest-use clarification draft ready for user review. Do not acquire data or run market backtests until Gate D is cleared.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. ₹0. No automated scraping, endpoint probing, permission bypass, paid data, synthetic market results, guessed mappings, forward-fill, fabricated timestamps or look-ahead. No merge or production integration. UNKNOWN is neither PASS nor FAIL.
