# PRECISION-WIRES V11.3 — Nightly Rotation Backtest & Research Performance Review
Date: 18-Dec-2026 (Asia/Kolkata)
Overall: PARTIAL. Part-71 exact-label/denominator diagnostic PASS; 18-Dec daily outcomes and live selection BLOCKED.
Observation-only; ₹0; free official sources only.

## 1) Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert
Part-71 exact-Decimal shadow cohort: 100 cutoffs; 30 selected rows/cutoff = 3,000 signal rows; 259,326 (cutoff,symbol) universe keys. Counts below are signal rows, not globally unique symbols. Repeated symbols across cutoffs have not been deduplicated; global unique-symbol hit/miss counts are UNKNOWN.

| Target/horizon | Winner rows | Top-30 hit rows | Missed rows | Recall / winner capture | FP | Precision | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| +2 H+1 | 104,700 | 1,943 | 102,757 | 1.86% | 1,057 | 64.77% | 3.61% |
| +5 H+1 | 23,307 | 693 | 22,614 | 2.97% | 2,307 | 23.10% | 5.27% |
| +10 H+3 | 10,209 | 1,265 | 8,944 | 12.39% | 1,735 | 42.17% | 19.15% |
| +15 H+3 | 3,034 | 540 | 2,494 | 17.80% | 2,460 | 18.00% | 17.90% |
| +20 H+5 | 2,083 | 563 | 1,520 | 27.03% | 2,437 | 18.77% | 22.15% |

95% Wilson CI (row-level, not cutoff-cluster adjusted):
- +2 H+1 precision 63.04–66.46%; recall 1.78–1.94%.
- +5 H+1 precision 21.63–24.64%; recall 2.76–3.20%.
- +10 H+3 precision 40.41–43.94%; recall 11.77–13.04%.
- +15 H+3 precision 16.67–19.42%; recall 16.48–19.20%.
- +20 H+5 precision 17.41–20.20%; recall 25.16–28.98%.

These are Top-30 selected-row precision and full-universe winner recall, not profitable trade returns. H+1 label rows: 259,174 valid + 152 UNKNOWN; H+3/H+5: 259,326 valid. Unique symbols globally and separate intraday-high-touch/close-to-close/executable-win outcomes are UNKNOWN. Earlier float-derived +20 metrics are superseded by exact Decimal, not reused.

## 2) Three independent performance tracks
**V11.4 Historical Behavioural Selector — PARTIAL / SHADOW ONLY.** Part-71 exact Decimal QA: 259,326 unique cutoff-symbol keys; 3,000 selected keys; 100 cutoffs; exactly 30/cutoff; 9,676 missed-winner keys all matched the universe. Float conversion had incorrectly rounded 104 values of 19.999999999999996 to 20.0; exact Decimal restored H+5 +20 winners to 2,083 (not 2,187). This is a retrospective diagnostic, not new independent live/OOS acceptance. H+3 State calibration (>=50 fully matured observations per State) not evidenced: UNKNOWN.
**V11.3 Cost-aware Trade Replay — UNKNOWN / NOT_AUTHORIZED.** No approved execution assumptions plus reconciled trade ledger; no return, win rate, expectancy, cost, profit-factor or drawdown metric.
**GCR — PAUSED / BLOCKED.** No GCR work performed. Preserve all existing artifacts; reopen only after both Codelco primary transaction/allocation evidence and C508 raw-market-data acceptance gates pass.

## 3) Today’s alert and full-universe outcome review
The 18-Dec morning alert's exact file/cutoff cohort was not located in the checked Library/repository. Its symbol outcomes are UNKNOWN, not zero. The latest 18-Dec workflow artifact uses data through 17-Dec only. NSE lists 18-Dec EOD Bhavcopy, CM-UDiFF final, Full Bhavcopy/Security Deliverable, volatility and price-band reports, but these were not incorporated into the run artifact; therefore the 18-Dec full-universe mover/catalyst/missed-winner register is BLOCKED pending original bytes and QA.
- Latest run #50278781180 (run #602), job #155079422464: SUCCESS, but elapsed 12m30s (>10m target).
- Artifact #17219801781; ZIP SHA-256 `f8892903a372a275029d74b5b18c9588e76405e5855113d5c719ba3fe46b555f`.
- Artifact QA: 200 raw files, 200 processed sessions, 3,030 symbols, delivery coverage 100%.
- Live 1m feed: HTTP 403, zero rows/zero symbols. Final gate `PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED`; blocker `LIVE_INTRADAY_1M_FEED_MISSING`.
- Latest model feature date 17-Dec-2026; exact candidate snapshot time unavailable. Prices below are 17-Dec dated closes, not 18-Dec/current prices.

## 4) Next-Session Top-5 Prospective Stock Picks — Monday 21-Dec-2026
These are the first five rows of the 18-Dec run's provisional Top-10 ranked by its research risk-adjusted score. None is hard-gate qualified; all are provisional research observations, not buy advice. Per-symbol target probability/tier remains UNKNOWN.

| Rank | Company / NSE symbol | 17-Dec close ₹ | Risk-adjusted score | RVOL20 | 20D return | Avg delivery20 | RS5 | Note |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | MBL Infrastructure — MBLINFRA | 23.04 | 84.77 | 9.27x | 14.68% | 74.11% | 8.53 | 135-session history, MEDIUM-HIGH; quote call returned 403 |
| 2 | Easy Trip Planners — EASEMYTRIP | 6.28 | 82.60 | 4.87x | 0.16% | 37.57% | 8.31 | 200-session history, HIGH; low-price/liquidity risk |
| 3 | Niraj Ispat — NIRAJISPAT | 316.40 | 81.43 | 2.41x | 49.95% | 86.53% | 25.79 | 73-session history, MEDIUM; ALREADY_EXPANDED / extension risk |
| 4 | Crompton Greaves Consumer Electricals — CROMPTON | 210.00 | 80.69 | 3.09x | -4.55% | 40.58% | 10.06 | 200-session history, HIGH; FALSE_STRENGTH / weak 20D trend |
| 5 | Borana Weaves — BORANA | 257.88 | 80.60 | 3.96x | 1.91% | 53.29% | 5.82 | 164-session history, MEDIUM-HIGH; continuation not confirmed |

2/5/10/15/20% per-symbol target tiers and probabilities: UNKNOWN; aggregate Top-30 history cannot be assigned to each name. Provisional review invalidation: daily close below the row's EMA20 prompts re-review; this is not a validated stop rule. NSE 2026 calendar confirms weekends are non-trading days and 25-Dec is a holiday; next session after Friday 18-Dec is Monday 21-Dec.

## 5) Best 3 Stocks per Target
Historical winners +2/+5/+10/+15/+20: UNKNOWN/BLOCKED; Part-71 contains aggregate target rows, not symbol-level target ranks. Prospective Best-3 by target: UNKNOWN; the five names above are a general provisional list, not target-specific rankings.

## 6) Selection Failure & Missed-Winner Root-Cause Audit
Part-71's 9,676 missed-winner lab rows (+10 H+3 and/or +20 H+5): RANKED_OUT 6,700 (69.2%); LOW_WINNER_PROBABILITY 2,959 (30.6%); CONTAMINATED 17 (0.2%). These are code-defined operational tags, not causal diagnoses. Driver-gap tags: RS+PROGRESSION 4,690; RS 731; PROGRESSION 690; UNKNOWN 3,565. All misses were rank >30 or rank UNKNOWN. Without complete per-row PIT decision trace, exact filter/engine cause remains UNKNOWN. Part-70 had found no robust incremental edge from broad RS/volume/delivery blends. Part-71 Top-50/100 capacity results remain retrospective shadow-only; no production Top-N increase.

## 7) Earlier lessons applied
- Part-69 float-rounding defect: exact Decimal gate applied; PASS; 104 false +20 labels corrected.
- Part-70 factor blend: frozen feature parity and 70/30 chronological holdout reused; no robust incremental edge; no weight change.
- Part-71 miss audit: exact join and TP/FP/FN reconciliation PASS_WITH_RECALL_GAP_CONFIRMED; paired capacity uncertainty test next.
- Live feed 403: readiness gate checked before shortlist admission; BLOCKED, no live confirmation.
New causal lesson IDs were not created; no duplicate lesson. Append to existing float-label, factor-edge and live-feed lessons only when the existing register is updated.

## 8) Comparable report change
Part-70 (18-Dec) found no robust incremental edge from broad factor blends. Part-71 then quantified Top-30 recall gaps: +2 H+1 1.86%, +5 H+1 2.97%, +10 H+3 12.39%, +15 H+3 17.80%, +20 H+5 27.03%. Today's run #602 adds a 17-Dec dated provisional shortlist and reconfirms live-feed 403; it does not add matured 18-Dec alert outcomes or the 18-Dec mover register. No valid comparable-day uplift claim.

## 9) Next bounded actions (max 3)
1. Part-72 paired cutoff-bootstrap Top-30 vs Top-50/100 for H+1 +2/+5, H+3 +10/+20 and H+5 +20. Acceptance: same 100 cutoffs, exact Decimal labels, paired cutoff resampling, delta precision/recall CI and reproducible output. Expected `part72_capacity_paired_bootstrap.json` + CSV. Existing frozen inputs; no broad workflow.
2. Retrieve permitted official 18-Dec NSE EOD Bhavcopy + security deliverable bytes. Acceptance: URL, retrieval timestamp/timezone, SHA-256, schema, row count, EQ denominator and session-date QA. Expected `nse_20261218_eod_manifest.json` + row QA. Blocker: source bytes not in current artifact.
3. Reconcile exact 18-Dec morning alert cohort against official session spine after raw data exists. Acceptance: exact symbol/cutoff joins, unique symbol vs signal-row counts, H+1/H+3/H+5 maturity/exclusions, no look-ahead. Expected `daily_alert_outcome_reconciliation_20261218.json`. Blocker: exact morning alert file/cutoff not located.

## 10) Provenance and integrity
Part-71 source Run #50098090645 / artifact #17138800063; ZIP SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
Part-71 universe SHA-256 `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`; predictions SHA-256 `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`; missed CSV SHA-256 `0f5d9037960529ca270a3f8a404b3e1ab21218ca7f0b13cd77ccad4f9056e254`.
Part-71 QA blob `fd98a250b62cd230c70765847870446672260be1`; manifest blob `43d4d0b525edaf24b1947792ae9ca402b5926879`; report blob `5e37a6033ba5d8d61079e9583c5eb73143ad51d0`.
Target-grid SHA-256 `6b58e37006f26633394172e05949357892ced64021d77b75111ac7980300217a`; miss-reason SHA-256 `b940800b074bdf05d4dd17d567e9d42b9d553aa89d46f75d8ce36b5db0982131`; capacity curve SHA-256 `64b7224e95cf849e28014c2c2fec0779cf7b51a7a4bc68fdb780f2af230922f8`.
Run #602: #50278781180 / job #155079422464 / artifact #17219801781 / head `38e68265e478ff2d7d78cb133f4f4c8fd21675a0`; ZIP SHA-256 `f8892903a372a275029d74b5b18c9588e76405e5855113d5c719ba3fe46b555f`; runtime 12m30s.
`ranked_candidates_all.csv` SHA-256 `4cec3ebda8b7b0552ac95fcb4eeb900fbef4cafaa0962a995065f909b63531d2`; `provisional_top10.csv` SHA-256 `44e8ca6a45b7b383181acd88fbf15aebe57bf29ff34bf1beaf73b5245794cc36`; processed panel SHA-256 `bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd`.

No workflow dispatched for this review. No Engine A–E/CORE-672 rerun, GCR work, selector/ranking/threshold/code change, production admission or trade replay. The workflow SUCCESS does not override final readiness BLOCKED.
