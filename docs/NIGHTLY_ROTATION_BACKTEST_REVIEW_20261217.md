# PRECISION-WIRES V11.3 — Nightly Rotation Backtest & Research Review
Date: 2026-12-17 (Asia/Kolkata)  
Status: PARTIAL / NOT VALIDATED; observation-only

## Continuity preflight and reused evidence
- Morning alert automation run d180de00-8c1c-832e-a592-d6ba8886d9e8, cutoff 17-Dec-2026 08:45 IST; five names: PATELRMART, KOLTEPATIL, RELTD, BLS, JAYKAY; 0 hard-gate-qualified.
- Reused 17-Dec EOD refresh Part-47, risk audit Part-48, MTO cross-check Part-52, band crosswalk Part-53; no history rebuild, CORE-672/Engines A-E rerun, NSE automated collection, or new workflow dispatch.
- Adaptive run #553 / ID 50098090645, commit bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd, artifact 17138800063; ZIP SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd independently recomputed and matched GitHub digest.
- Run #553 workflow success does not mean candidate acceptance: final selection state PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED; blockers RISK_GEO_NOT_AVAILABLE, LIVE_INTRADAY_1M_FEED_MISSING. Live feed: HTTP 403, zero rows/symbols.
- User-uploaded 17-Dec Full Bhavcopy SHA-256 0c2e574dd74e833b28dff49faea05664358cd9191cb99c5f4ea8847c36992b14; 3,573 rows, 2,808 EQ rows, zero duplicate SYMBOL+SERIES keys. Part-52 MTO cross-check: traded qty 2,808/2,808 exact, deliverable qty 2,808/2,808 exact, delivery % 2,808/2,808 within 0.01 pp. Original NSE URL/retrieval receipt absent: internal consistency PASS, official provenance UNKNOWN.
- Part-47 refresh CSV SHA-256 96663eddeaa3a956b08ef83bceb32167d24937c1c6725bdb93121e9f846ce035; Part-48 risk CSV SHA-256 cc4e204bb0d66c94132ef912130798d3df2d79c5169376eddba203a37521467f.

## Ultimate 2/5/10/15/20 Stock-Capture Alert — historical 100-cutoff exploratory series
Labels are future intraday-high touches. Unique capture = unique selected symbols with at least one target hit / unique evaluated universe symbols across the 100 cutoffs. Repeated cutoff occurrences are retained separately as signal rows.

| Target | Horizon | Unique hit / eligible symbols | Unique missed winners | Unique capture | Signal rows TP / 3,000 | FP rows | Missed winner rows | Precision / Recall / F1 (CSV-derived) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| +2% | H+1 | 1,008 / 2,930 | 1,901 | 34.40% | 1,943 | 1,057 | 102,757 | 64.77 / 1.86 / 3.61% |
| +5% | H+1 | 481 / 2,930 | 2,179 | 16.42% | 693 | 2,307 | 22,614 | 23.10 / 2.97 / 5.27% |
| +10% | H+3 | 731 / 2,931 | 1,312 | 24.94% | 1,265 | 1,735 | 8,944 | 42.17 / 12.39 / 19.15% |
| +15% | H+5 | 537 / 2,931 | 1,035 | 18.32% | 1,038 | 1,962 | 5,828 | 34.60 / 15.12 / 21.04% |
| +20% | H+5 | 301 / 2,931 | 460 | 10.27% | 568 | 2,432 | 1,619 | 18.93 / 25.97 / 21.90% |

- Samples: 100 cutoffs; 3,000 selected signal rows; 259,326 full-universe rows; 2,930–2,931 unique symbols. H+1 +2/+5 have 152 missing future-high labels. These are exploratory, not verified capture performance.
- JSON/CSV mismatch remains: JSON recall +5 2.8369% vs CSV 2.9734%; +10 11.5885% vs 12.3910%; +20 precision 18.7667% vs 18.9333% and recall 25.2806% vs 25.9717%. +2/+15 are not configured probability targets in JSON. No CI output is accepted. Fixed-baseline comparison: UNKNOWN.
- No close-to-close or executable-trade outcome fields in this historical series.

## Three performance tracks
1. V11.4 Historical Behavioural Selector: EXPLORATORY / NOT VALIDATED; low recall and JSON/CSV/label reconciliation blockers. H+3 State rows 99 and 2,901 meet raw-row floor but unique-symbol and provenance acceptance not established; calibration UNKNOWN.
2. V11.3 Cost-aware Trade Replay: UNKNOWN / NOT_AUTHORIZED; no user-approved execution assumptions or independent replay.
3. GCR: PAUSED / BLOCKED; no new GCR work.

## 17-Dec morning alert — H+1 matured review (5 unique symbols / 5 signal rows)
| Symbol | Close change | High touch | Low vs prior close |
|---|---:|---:|---:|
| PATELRMART | -1.26% | +1.27% | -2.88% |
| KOLTEPATIL | -4.11% | -0.48% | -4.64% |
| RELTD | not present in Part-47 refresh table | not independently reconciled | UNKNOWN |
| BLS | +12.94% | +16.36% | +2.01% |
| JAYKAY | not present in Part-47 refresh table | not independently reconciled | UNKNOWN |

Part-47/48 refresh fully reconciles PATELRMART, KOLTEPATIL and BLS, but not the complete morning cohort. Thus cohort-level target counts are PARTIAL: among the 3 reconciled names, +2 high-touch 1/3, +5 1/3, +10 1/3, +15 1/3, +20 0/3; close-to-close +2/+5/+10 each 1/3, +15/+20 0/3. Do not substitute these 3 for the full 5-name denominator. Executable win and entry-based adverse excursion UNKNOWN.

## 17-Dec full EQ mover scan — uploaded raw file, exploratory
- 2,808 EQ rows; 3 rows marked LISTING_DATE=17-Dec by the dataset's FIRST_OBSERVED_SESSION_PROXY were excluded from the conservative prior-close cohort; 2,805 remaining EQ rows. This is a proxy date, not an independently verified listing date.
- Close-to-close threshold counts: >=2% 387; >=5% 101; >=10% 22; >=15% 8; >=20% 1.
- Intraday-high touch: >=2% 1,013; >=5% 256; >=10% 57; >=15% 24; >=20% 1.
- LALBABA +27.90% is first-day IPO listing versus issue price, not prior exchange close; excluded. MANAKSIA +20.00% is the sole regular-stock +20% close mover in this file.
- UNICHEMLAB +19.99%: company announcement feed reports USFDA Goa inspection update at 16-Dec 17:06 IST (https://economictimes.indiatimes.com/unichem-laboratories-ltd/stocksupdate/companyid-12882.cms); secondary coverage describes VAI/EIR (https://www.livemint.com/market/stock-market-news/unichem-labs-share-price-jumps-13-as-usfda-gives-vai-status-to-goa-plant-experts-see-further-upside-check-key-levels-11797484037580.html). This was before 17-Dec open; catalyst timing SUPPORTED, not independently causal. The 17-Dec morning alert omitted it; exact prior-cutoff selector decision trace/eligible-membership proof absent, so miss root cause UNKNOWN.
- MANAKSIA +20.00% upper-circuit/price-band event; GRANDOAK +19.99% had extreme volume and delivery fade (12.13% vs 67.41% 20D baseline); AWHCL +19.99% also had extreme volume/low delivery. Treat microstructure/circuit risk separately; no causal attribution without primary filings.
- INOXINDIA +12.67% had a credit-rating upgrade notice (15-Dec 11:41) and earlier Gujarat investment MOU (3-Dec) listed in its announcement feed (https://economictimes.indiatimes.com/inox-india-ltd/stocksupdate/companyid-7484.cms); SUPPORTED catalyst lead only. BLS +12.94% had a secondary-reported 17-Dec 13:06 board-meeting fundraising notice (https://m.economictimes.com/BLS-International-Services-Ltd/stocksupdate/companyid-64350.cms), during session, not a pre-market catalyst. Electronics Mart +8.79% had company-reported commercial production updates on 14-Dec 13:56:54 (https://investors.electronicsmartindia.com/EventsAndAnnouncements.php). Raymond Lifestyle +12.34% and Saregama +7.42%: no verified catalyst established in inspected sources.

## Next-Session Top-5 Prospective Research Leads — 18-Dec-2026
NSE calendar confirms 18-Dec is not a holiday. All five are provisional observation leads; 0 hard-gate-qualified. Reference is user-uploaded 17-Dec EOD close; original NSE receipt/retrieval timestamp is unavailable. No probabilities.

| Rank | Symbol / company | ISIN | 17-Dec close | Evidence and scenario | Main blocker / invalidation |
|---:|---|---|---:|---|---|
| 1 | SAMHI — Samhi Hotels | INE08U801020 | ₹158.73 | RVOL20 1.60x; delivery 74.57% vs 52.81% (+21.76 pp); above EMA20/50; +2% H+1 observation only | Must reclaim ₹159.53; 2% reward / low-stress proxy 1.645:1, below 1:2 |
| 2 | TARC Ltd — TARC | INE0EK901012 | ₹127.55 | RVOL20 1.58x; above EMA20/50; +2% H+1, +5% H+1/H+3 conditional observation | Delivery -4.75 pp vs baseline; stress proxy RR 0.526:1 (+2), 1.315:1 (+5), both below 1:2 |
| 3 | Rainbow Children's Medicare — RAINBOW | INE961O01016 | ₹1,304.00 | Delivery 62.55% vs 56.31% (+6.24 pp); 5.81% room to prior 20D high; +2% watch only | RVOL20 1.09x, close -1.67%, no continuation confirmation |
| 4 | Patel Retail — PATELRMART | INE0R8B01010 | ₹250.30 | Delivery 55.35% vs 37.29%; above EMA20/50; +2% only after reclaim | RVOL20 0.78x, close -1.26%; stress proxy RR 1.22:1 below 1:2 |
| 5 | Kolte-Patil Developers — KOLTEPATIL | INE094I01018 | ₹479.70 | Above EMA20/50; 9.64% room to prior 20D high; +2/+5 only after retest | RVOL20 0.29x; close -4.11%; no fresh confirmation |

+10/+15/+20 prospective tiers: none qualified; UNVERIFIED / LOW EVIDENCE. Official intraday feed remains blocked (HTTP 403). These are not buy instructions.

## Best 3 per target
Historical Winners: no target-wise stock ranking accepted because source provenance, point-in-time universe and label reconciliation are unresolved. +2/+5/+10/+15/+20: UNKNOWN / NOT VALIDATED. Prospective leads are kept separate above.

## Selection Failure & Missed-Winner Audit
- False positives among morning names: PATELRMART and KOLTEPATIL missed +2; BLS hit +2/+5/+10/+15 intraday and +2/+5/+10 close; RELTD and JAYKAY remain unreconciled from Part-47/48 files. MARATHON/CENTUM were Part-42 research cohort, not confirmed morning alert names; do not conflate cohorts.
- Missed winner: UNICHEMLAB +19.99%; pre-open catalyst timestamp is supported by the company announcement feed, but point-in-time selector trace and active membership are absent. Root cause UNKNOWN (not attributed to filter/rank).
- Full-universe same-cutoff false-positive vs missed-winner contrast remains BLOCKED by missing PIT membership/decision ledger. No filter or engine failure is inferred.

## Next bounded research actions
1. Reconcile the 152 missing H+1 labels and JSON/CSV metric definitions; acceptance: zero denominator/TP/FP/FN mismatch; artifact walk_forward_metric_reconciliation.json.
2. Build/recover the 16-Dec 17:06 IST catalyst-to-17-Dec cutoff trace for UNICHEMLAB and compare with the same eligible universe; acceptance: exact symbol/ISIN, first-public timestamp, cutoff availability and selector decision row; artifact point_in_time_decision_ledger_audit.json + missed_winner_root_cause_audit.json.
3. Await original 18-Dec Full Bhavcopy upload with source URL/retrieval receipt; then bounded schema/hash/row QA; artifact nse_20261218_eod_reconciliation.json.

## Lessons-Learned integration
- Update existing PW-LSN-20261121-001 (H+1 label/session maturity): 152 H+1 labels missing; prevention test: exact expected-session spine and label completeness.
- Update existing PW-LSN-20261121-002 (JSON/CSV parity): current run #553 mismatch confirmed; prevention test: target-wise TP/FP/FN and denominator parity.
- Carry forward PW-LSN-20261125-001 (PIT decision ledger): UNICHEMLAB is a supported event-timing lead, but filter attribution remains UNKNOWN.
- Proposed new observation hypothesis PW-LSN-20261217-UNICHEMLAB-CATALYST-COVERAGE-01; not a causal lesson or production change. Test: >=30 matured event cutoffs, official pre-cutoff filing timestamp, symbol/ISIN match, frozen decision trace, leakage-safe OOS split; acceptance: reproducible recall/capture comparison with no look-ahead.
- No selector/ranking/threshold/production changes. ₹0; GCR remains paused.

## Persistence and verification
- Existing ledger contains Part-53. Latest visible push run #3352 / ID 50098226820 (commit 2afc1aaa9a991c1c3b07a5e6ad349b4df47c984c) failed with jobs=0 and artifacts=0; this was the ledger-persistence workflow, not a nightly backtest execution.
- No new workflow dispatched; no 120-minute workflow used. This review reuses Run #553 artifact and Parts 47/48/52/53. No new rolling/walk-forward validation was accepted.
- 18-Dec Full Bhavcopy is not present in searched Library scope (Part-49/51); only 17-Dec Full Bhavcopy and 18-Dec band-change files were found. No 18-Dec prices/targets are inferred.
- Report and ledger were committed and read back in this run. Exact report read-back SHA-256 and commit/blob identifiers are recorded in the Master Continuity Ledger. Research acceptance remains PARTIAL / NOT VALIDATED because source provenance, label parity and point-in-time decision-trace gates remain open.