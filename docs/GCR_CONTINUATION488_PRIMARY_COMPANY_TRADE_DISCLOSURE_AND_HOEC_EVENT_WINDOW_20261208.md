# GCR Continuation 488 — Primary company-linked crude trade disclosure and listed-seller event window
Date: 2026-12-08
Part: Research Verification 90, Part 2
Scope: Add a strictly separated domestic comparator to validate the chain Trade → Commodity → Indian Listed Company → Stock Market Impact using a listed issuer's own exchange-filed disclosure. This is NOT a UAE-origin event and is NOT merged into the UAE cohort.

## 1. Continuity and source preflight
- Reused current Master Continuity Ledger and C485–C487 reports. Existing UAE HS8, raw stock windows, market/sector-relative descriptive calculations, and 26-Oct raw stock window were not repeated.
- Library `/GCR` was listed: it contains four `DGCIS_DATA (1)-(4).csv` files only; these are already classified in C486 as Peru datasets, not UAE/TIA receipts. No new UAE TIA receipt was surfaced in that folder.
- Located and materialized existing Library file `/NSE/NSE_master_bhavcopy_merged_full-1.csv` (64,718,029 bytes). SHA-256: `e65146b4d466eec988d0d3b92a31d6f3b7acd316c45535ef283eafa2183781ce`. It contains 666,867 rows, 15 columns, 208 distinct trading dates from 2025-12-01 through 2026-10-05. This is a merged Full Bhavcopy panel; per-session source URLs/retrieval timestamps and original raw archive manifest are not carried in this file, so provenance is PARTIAL even though row/date arithmetic is reproducible.
- HINDOILEXP / EQ has exactly one row for each of the seven selected sessions. No duplicate symbol/series/date rows were found for this event window.

## 2. Primary company-to-company trade evidence
- HOEC's exchange-filed Q4 FY26 earnings presentation is dated 12-Jun-2026 and addressed to NSE and BSE. NSE filing URL/filename timestamp is 12-Jun-2026 08:54:32 IST; it is a pre-market disclosure.
- In the presentation, HOEC states that in August 2025 it supplied approximately 417,000 barrels of crude oil to HPCL. After HPCL processed the cargo, HPCL raised concerns about organic chlorides in the crude stream. HOEC describes it as a single-cargo matter and says reconciliation/conciliation was underway; it also states treated crude volumes were being resold to alternate buyers and that B-80 production capability was not operationally impacted.
- This is primary issuer evidence for a named seller (HOEC), named buyer (HPCL), commodity (crude oil), approximate volume (417,000 barrels), historical delivery period (Aug-2025), and a disclosed commercial/quality dispute.
- Critical boundary: this is an Indian domestic/offshore B-80 crude offtake dispute, not UAE-origin procurement, and not proof of HPCL's UAE imports. Keep it as a separate domestic comparator only.

## 3. Event window — H0 disclosure 12-Jun-2026
Method: H0 is the 12-Jun-2026 exchange disclosure session. H+1/H+3/H+5 are the next 1/3/5 sessions in the existing merged NSE panel: 15-Jun, 17-Jun, 19-Jun. Return = (session EQ close / H0 EQ close - 1) × 100. These are raw close-to-close returns, not benchmark-adjusted abnormal returns.

| Session | Close (₹) | Daily return | Return vs H0 close | Traded qty | Delivery qty | Delivery % |
|---|---:|---:|---:|---:|---:|---:|
| 11-Jun pre-event | 167.70 | -6.0241% | +1.3109% | 2,206,473 | 562,419 | 25.49 |
| 12-Jun H0 | 165.53 | -1.2940% | 0.0000% | 4,687,993 | 1,019,635 | 21.75 |
| 15-Jun H+1 | 161.16 | — | -2.6400% | 1,241,672 | 547,509 | 44.09 |
| 16-Jun H+2 | 159.92 | — | -3.3891% | 2,405,736 | 793,244 | 32.97 |
| 17-Jun H+3 | 158.22 | — | -4.4161% | 1,261,273 | 545,615 | 43.26 |
| 18-Jun H+4 | 159.62 | — | -3.5704% | 382,593 | 162,825 | 42.56 |
| 19-Jun H+5 | 162.68 | — | -1.7217% | 722,760 | 266,107 | 36.82 |

- H0 traded quantity was 2.125× the prior session; H0 delivery quantity was 1.813× the prior session. Delivery percentage fell from 25.49% to 21.75%.
- Raw H+1/H+3/H+5 returns were -2.6400%, -4.4161%, and -1.7217%, respectively.
- The stock had already fallen 6.0241% on 11-Jun before the 12-Jun disclosure. This is an important pre-event confounder: the observed post-disclosure path cannot be attributed to the disclosure or the underlying 2025 cargo dispute without further controls.

## 4. Devil's-advocate / causal boundary
- The disclosed transaction occurred in Aug-2025; the exchange disclosure occurred 12-Jun-2026. The market window measures response to the disclosure of an old dispute, not the original purchase/arrival.
- The share price was already materially down on the prior session. This weakens any simple event-causality claim.
- No official daily NIFTY 50 / NIFTY ENERGY event-window raw files were paired here; no market-adjusted return is claimed.
- No causal attribution, issuer profit impact, realized loss, or procurement price/grade/contract value can be inferred from the disclosed 417,000-barrel quantity alone.
- The cargo is not classified as UAE-origin. It must not be used as a UAE importer allocation or UAE event anchor.

## 5. Reproducible output
- CSV: `data/gcr/GCR_HOEC_HPCL_CRUDE_DISCLOSURE_EVENT_WINDOW_20260612.csv`
- 7 daily rows, 1 listed issuer, H0 plus pre-event and H+1 through H+5.
- CSV SHA-256: `2d9b9939246a195d87a53c76b81d551ff03310017ae9e0ef5a6e016559e245f3`.
- Input Library merged panel SHA-256: `e65146b4d466eec988d0d3b92a31d6f3b7acd316c45535ef283eafa2183781ce`.

## 6. Acceptance matrix
| Gate | Status |
|---|---|
| Named seller HOEC + buyer HPCL | PASS (issuer-filed disclosure) |
| Commodity crude oil + approx 417,000 barrels | PASS (issuer-filed disclosure) |
| Delivery period Aug-2025 | PASS (issuer-filed disclosure) |
| Quality dispute / commercial context | PASS (issuer-filed disclosure) |
| H0 exchange disclosure date/time | PASS (NSE filing timestamp 08:54:32 IST) |
| H+1/H+3/H+5 raw listed-seller stock returns | PASS (merged NSE panel; provenance PARTIAL) |
| Volume/delivery context | PASS (same merged panel) |
| NIFTY 50 / sector-adjusted abnormal returns | NOT_TESTED |
| UAE-origin classification | NOT_APPLICABLE / NOT UAE |
| Causal impact of disclosure on HOEC share price | UNKNOWN |

## 7. Decision and next bounded task
This closes one exact company-linked trade-to-listed-seller evidence chain as a domestic comparator and adds a reproducible raw event window. It does not close UAE issuer allocation, UAE TIA provenance, missing official raw index OHLC custody, June/July/Aug FX controls, or causal identification. GCR overall remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.
Next: build a company-level evidence ledger that keeps (a) issuer-primary completed transactions, (b) exchange-filed disputes/quality events, (c) secondary trade-source cargo reports, and (d) aggregate country HS8 totals in separate evidence classes. Do not merge domestic B-80 crude with UAE crude or allocate country totals to issuers.

## Sources
- HOEC exchange-filed earnings presentation, 12-Jun-2026 (NSE-hosted PDF): https://nsearchives.nseindia.com/corporate/HINDOILEXPCS_12062026085432_EarningsCallPPTfinalsigned.pdf
- HPCL Q4 FY26 earnings-call transcript, 13-May-2026 (context only): https://www.hindustanpetroleum.com/documents/pdf/Post%20Earning%20Concall%20Transript%20-%20Q4FY26.pdf
- HPCL official International Trade page (context only; says 144 crude grades, sourced from multiple regions, term and spot contracts): https://www.hindustanpetroleum.com/hp-international-trade

₹0 spend; no paid feeds/APIs, no external contact, no fabricated rows/timestamps, no HS8 issuer imputation, no UAE substitution, UNKNOWN neither PASS nor FAIL, no production/ranking/CORE-672/engine/cohort changes, no workflow dispatch or PR merge.
