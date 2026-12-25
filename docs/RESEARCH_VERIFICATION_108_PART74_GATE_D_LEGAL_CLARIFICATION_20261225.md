# Research Verification 108 — Part-74 Gate-D Legal Clarification & Offline Regression (25-Dec-2026)

## Decision
PART74_LEGAL_CLARIFICATION_DRAFT_PREPARED__SOURCE_RECEIPT_PROTOCOL_DEFINED__OFFLINE_CONTRACT_TESTS_9_OF_9_PASS__GATE_D_UNRESOLVED__NO_MARKET_DATA_BACKTEST

## Preflight / continuity
- Reviewed Part-73 report and addendum on branch `research/part73-dataset-eligibility-matrix-20261225`.
- Part-73 report commit: `2101caa1f2b46e6d7ecf948e5255867de33f4635`; report blob SHA-1: `d57f916c98c3fff537d36f350c6dd166ebc6374d`.
- Part-73 ledger addendum commit: `3a502c92df0d0ee1445c5341d6bc52d6d9d56f20`; ledger blob SHA-1: `829878eb64eb9d343a257bd26e9318ae36f5fa2`.
- Part-73 findings reused; no re-download, raw-data replay, repeated archive recovery, production change or PASS task repetition.
- New isolated branch: `research/part74-gate-d-legal-clarification-20261225`.
- Part-73's exact Gate-D question is retained: whether private, offline historical research backtesting using publicly downloadable regulatory-disclosure datasets is within NSE Terms clause 8 phrase “simulation activities”.

## Legal/source analysis — not a legal opinion
1. NSE Terms of Use clause 9 prohibits systematic or automated collection activities, including scraping, data mining, extraction and harvesting. This project therefore excludes automated collection, scraping, endpoint probing, harvesting and bypass.
2. NSE Terms clause 8 restricts use of website content/data for gaming, virtual trading or simulation activities. The reviewed text does not expressly define whether a private, offline, historical, non-interactive research backtest is included.
3. SEBI circular dated 25-Feb-2022 addresses public-domain data furnished under regulatory reporting/disclosure mandates and its free viewing/download and value-addition treatment.
4. SEBI circular dated 20-Dec-2024 distinguishes publicly available First Basket data from non-public Second Basket data and sets conditions for additional voluminous research data. It is not a blanket licence for every dataset or downstream use.
5. NSE All Reports publication of a named report establishes that the report is listed for download; by itself it does not resolve retention, processing, simulation/backtesting or redistribution permissions.
6. Result: Gate A publication evidence exists for named reports; Gate B automated acquisition remains prohibited/avoided; Gate C private retention/processing is conditional on the exact dataset/page terms; Gate D remains UNKNOWN pending qualified legal interpretation or explicit written NSE clarification.

Sources:
- NSE Terms: https://www.nseindia.com/static/nse-terms-of-use
- NSE All Reports: https://www.nseindia.com/all-reports
- SEBI 2022: https://www.sebi.gov.in/legal/circulars/feb-2022/approach-to-securities-market-data-access-and-terms-of-usage-of-data-provided-by-data-sources-in-indian-securities-market_56420.html
- SEBI 2024: https://www.sebi.gov.in/legal/circulars/dec-2024/policy-for-sharing-data-for-the-purpose-of-research-analysis_90088.html
- NSE Data Sharing & Usage Policy: https://www.nseindia.com/static/market-data/nse-data-policy

## Draft written clarification request — NOT SENT
**To:** NSE Investor Services / Market Data & Data Analytics / designated legal or compliance contact (recipient channel to be confirmed from NSE's official contact directory)
**Subject:** Clarification on private offline historical research backtesting using publicly downloadable NSE regulatory-disclosure datasets

Dear NSE Team,

I am conducting a non-commercial, research-only study of historical NSE cash-market price and security-identity data. I intend to use only datasets that NSE itself lists for public download through its All Reports interface, such as the dated CM-UDiFF Common Bhavcopy Final, Full Bhavcopy and Security Deliverable data, and the NSE-listed CM-MII Security File.

The proposed work is strictly offline and historical. It would not involve live feeds, real-time signals, interactive virtual trading, simulated order entry, brokerage execution, client-facing recommendations, sale/licensing, redistribution, publication of raw market data, systematic/automated collection, scraping, endpoint probing or bypassing access controls. Any acquisition would be manual through the user-facing official download interface, after checking the applicable page-specific terms. Raw files would be retained privately and not uploaded to a public repository.

Before proceeding, please clarify in writing:

1. Whether the above-described private, offline, non-commercial historical research analysis/backtesting is permitted under the current NSE Website Terms of Use, particularly the restriction in clause 8 concerning “simulation activities”.
2. Whether this activity is treated differently from gaming, virtual trading, live/paper trading or simulated order entry.
3. Whether private local retention, parsing, hashing, schema validation, PIT identity analysis and internal derived statistical outputs are permitted for each named public All Reports dataset, and whether any additional permission, undertaking or NDA is required.
4. Whether any restrictions apply to publishing aggregate research metrics or derived findings that do not reproduce or disclose raw NSE data.
5. Whether there are dataset-specific conditions, limits, attribution requirements, retention periods or other approvals applicable to the exact reports named above.

I will not begin any market-data backtest or use any data beyond the exact permissions confirmed. I will not use automated collection. Please identify the applicable policy/clauses and the appropriate approval route, if permission is required.

Thank you,
[Researcher's full name]
[Institution / affiliation, if applicable]
[Contact details]

**Handling:** This is a prepared draft only. No email, form, phone call or external request was sent. No legal clearance is claimed.

## Source-specific manual download receipt protocol
One receipt row per exact downloaded file; capture only after the user manually downloads from the official NSE page and applicable terms have been reviewed.

Required immutable fields:
- receipt_id; report_family; displayed_report_label; trading_date; official_page_url; page_terms_url; manual_retrieval_timestamp_with_timezone; original_filename; normalized_private_filename; byte_count; SHA-256; archive CRC/member list where applicable; embedded DATE1; schema/version; row_count; duplicate_key_count; parse_status; reviewer; permission_gate_A/B/C/D; evidence_note.

Dataset-specific identity rules:
- CM-UDiFF Common Bhavcopy Final: preserve original ZIP unchanged; record ZIP hash, CRC and each extracted member's original name/hash; verify embedded trading date and schema before admission.
- Full Bhavcopy and Security Deliverable: preserve original downloaded filename and bytes; validate exact DATE1, schema, duplicate composite keys and numeric fields; retain literal source markers such as '-' rather than coercing to zero.
- CM-MII NSE-listed variant: keep separate from the NSE-listed-and-BSE-exclusive variant; preserve source original filename and hash. For the private normalized copy, use the user's required convention `PW_V11_3_MII_NSE_ONLY_YYYY-MM-DD.csv.gz` with the actual trading date; do not rename or alter the source original.
- Never treat a current MII snapshot as historical PIT membership or continuous symbol/ISIN proof.
- Raw data stays private; no raw upload to public GitHub, no redistribution, no automated downloads. A missing receipt/hash means NOT_ACQUIRED, not PASS.

## Code-only regression test
Added `tests/research/test_part74_offline_backtest_contract.py`.
- 9/9 deterministic standard-library unit tests PASS locally.
- Tests cover next-session OPEN entry; duplicate session rejection; cutoff-date Active/Eligible + SYMBOL/SERIES/ISIN PIT identity; post-cutoff row exclusion; intraday HIGH target; 3% stop; same-bar target/stop ambiguity fail-closed; horizon-close exit; and immature horizon rejection.
- Fixtures are software-only unit-test fixtures, not NSE observations, synthetic market datasets or backtest outcomes.
- Same-bar target/stop is deliberately returned as AMBIGUOUS_SAME_BAR (no invented intraday ordering or fill).
- These tests validate an isolated contract helper, not the existing V11.4 selector or a full executable V11.3 replay. GitHub Actions execution and integration with a full trade engine remain NOT_RUN.

## Frozen research protocol and safeguards
- Entry: next trading session OPEN.
- Target touch: intraday HIGH.
- Stop: 3%.
- No target/stop exit: horizon CLOSE.
- Same-bar target and stop: ambiguous; fail closed pending an approved intraday ordering rule.
- PIT dated Active/Eligible membership and session-wise SYMBOL+SERIES+ISIN continuity are mandatory.
- Features/ranks at cutoff T may use only data dated <=T; outcomes use only subsequent official sessions.
- H+3 State calibration requires >=50 fully matured observations per State; otherwise UNKNOWN.
- Targets +2/+5/+10/+15/+20; H+1/H+3/H+5 maturity must be complete.
- No synthetic market observations, forward-fill, guessed mappings, fabricated timestamps, look-ahead, paid APIs or spend.
- V11.3 replay, V11.4 behavioural selector and GCR remain separate.

## Status
- Part-74 legal clarification draft: PREPARED_NOT_SENT.
- Source-specific manual receipt protocol: DOCUMENTED; no new raw file acquired.
- Code-only regression tests: 9/9 PASS locally; Actions NOT_RUN.
- NSE raw files / receipts / SHA-256 newly acquired in Part-74: 0 / 0 / 0.
- PIT Active/Eligible accepted rows: 0.
- Historical ISIN continuity accepted rows: 0.
- Market-data rolling backtest: BLOCKED_PENDING_GATE_D; NOT_RUN.
- Matured H+1/H+3/H+5 and 2%–20% metrics: NOT_VALIDATED.
- External contact: NO. Spend: ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. No merge or production integration.

## Next action
Obtain qualified legal review and/or the user's approval to send the prepared clarification request to NSE. Until a written answer resolves Gate D and applicable Gate C terms, do not acquire market data for replay or run the market-data rolling backtest. Once cleared, use only manually acquired, receipted official files; then validate PIT/session/ISIN gates before any matured rolling evaluation.

UNKNOWN is neither PASS nor FAIL.
