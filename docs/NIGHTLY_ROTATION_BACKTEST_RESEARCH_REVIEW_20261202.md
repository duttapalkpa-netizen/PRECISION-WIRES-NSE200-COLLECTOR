# PRECISION-WIRES V11.3 — Nightly Rotation Backtest & Research Performance Review

**তারিখ:** 02-Dec-2026 (Asia/Kolkata)  
**Review cutoff:** 21:56 IST  
**Overall status:** **PARTIAL / BLOCKED — কোনো verified performance PASS নয়**  
**Mode:** Observation-only · ₹0 · free official sources only

## 1. Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert

**Historical full-universe series — independently accepted matured evidence:** নেই।  
**02-Dec morning cohort:** 5 unique symbols / 5 signal rows; এই review-তে accepted matured outcome = 0; তাই hit, miss, denominator ও capture rate UNKNOWN (cohort size 5, evaluated matured denominator 0)।

| Target | Horizon | Historical unique hit / miss / eligible | Historical capture | 02-Dec cohort: unique / rows | Matured evaluated | High-touch | Close-to-close | Executable win | Status |
|---|---|---|---:|---:|---:|---|---|---|---|
| +2% | H+1 | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN | 5 / 5 | 0 / 5 | PENDING | PENDING | NOT_AUTHORIZED | BLOCKED |
| +5% | H+1 | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN | 5 / 5 | 0 / 5 | PENDING | PENDING | NOT_AUTHORIZED | BLOCKED |
| +10% | H+3 | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN | 5 / 5 | 0 / 5 | PENDING | PENDING | NOT_AUTHORIZED | IMMATURE / BLOCKED |
| +15% | H+5 | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN | 5 / 5 | 0 / 5 | PENDING | PENDING | NOT_AUTHORIZED | IMMATURE / BLOCKED |
| +20% | H+5 | UNKNOWN / UNKNOWN / UNKNOWN | UNKNOWN | 5 / 5 | 0 / 5 | PENDING | PENDING | NOT_AUTHORIZED | IMMATURE / BLOCKED |

Capture formula remains **hit unique symbols ÷ eligible unique symbols × 100**. No accepted eligible-universe denominator is available. High-touch, close-to-close and executable trade win are not combined. Prior 7-symbol shadow cohort's 4/7 H+1 high-touch is only a dated observation; prior 5/10/20 historical diagnostics remain NOT VALIDATED and are not reused as verified metrics.

## 2. Preflight, evidence reused and run inventory

- Default-branch Master Continuity Ledger, 02-Dec morning alert, 02-Dec Failure & Lessons Register, existing prospective artifacts and latest available nightly review were checked. No completed PASS audit was rerun.
- No `NIGHTLY_ROTATION_BACKTEST_RESEARCH_REVIEW_20261201.md` was found. Latest dated nightly review present in the repository is 25-Nov-2026; therefore a 01-Dec comparable nightly baseline is unavailable.
- Repository default-branch head at preflight: `06414e76385529b1799b0afdf626413de924be16`.
- **Morning Run #427:** run ID `46765393447`; job `143064638794`; artifact `15550263239`; source head `d06855b5238a13f42660b8e581556d66f5ffa8e9`; SUCCESS, 8m40s; artifact ZIP SHA-256 `1058f903107e2932be367cf09835dd90463847f0488b0fda6f0c918587dc5f99` (morning report records independent digest match). It produced 5 provisional / 0 hard-gate-qualified names; live 1-minute feed returned HTTP 403, zero rows/symbols.
- **After-close Run #415:** run ID `46848358047`; job `143346334840`; artifact `15588696487`; source head `eb33152ab7992259d0520dc1137819834ea6e932`; FAILURE after 7m13s. Step “Append picks and mature only complete outcomes” failed; persistence step skipped. GitHub artifact digest and independently downloaded ZIP SHA-256 match exactly: `sha256:7bbe0ca276bba21e5fbfc14bed4d09ef0370ce3a330dfd797a821981fdeacf1b`. No new tracker commit or accepted 02-Dec outcome ledger resulted.
- Run #415 artifact `latest_picks.csv` is dated **01-Dec**, not the 02-Dec morning cohort: 10 selector rows / 6 unique symbols. Its `watchlist_ledger.csv` has 370 rows, 37 cutoffs and 165 unique symbols; latest cutoff is 30-Nov. It contains no 01-Dec or 02-Dec cohort rows.
- Run #415 ledger legacy maturity flags are not accepted: T1 flags 351, of which 343 have blank `OUTCOME_LAST_DATE`; T3 flags 326, of which 318 have blank dates; T5 flags 298, of which 290 have blank dates. These are flags, not valid matured outcomes.
- Static workflow-contract inspection found a likely cause for the tracker-step failure (runtime stderr was not exposed): tracker code expects `data/reference/nse_trading_sessions.csv` and `data/reference/nse_trading_sessions_manifest.json`; the workflow's downloader writes `data/raw/sessions.txt` and `data/raw/acquisition_manifest.json`, and no workflow step maps or generates the expected reference files. Treat this as **SUPPORTED workflow-contract mismatch**, not a verified runtime error string. Tracker code SHA-256: `a8ec55fedd4a46026acb31e1109925cf07b91fc8d2bc863db0918d32614c2147` (blob SHA-1 `d211c32d2781c3523a78d5c8b53faa1993c5a0a8`); workflow/config YAML SHA-256: `6ca980698ccd646091128e78d8ec93325d388c0c019dedba2d6b00e4b13d7310` (blob SHA-1 `850b7c266bfa29e01f70722dbf342988730fc351`); downloader SHA-256: `8beb0d1a053bd37a174951f53bdfb006374338b3d7a4689f83e2b6c92cf528eb` (blob SHA-1 `1f5ffe8a06eb7797f5e453fa15723ab63ba9828e`).
- No new workflow was dispatched; the existing 120-minute prospective workflow was not rerun. New validation jobs this review: **0/10**. Existing Run #415 outputs were reused as exploratory diagnostics only.

## 3. Three separate performance scorecards

### Track A — V11.4 Historical Behavioural Selector

**Status: BLOCKED / NOT_VALIDATED.** Run #415 did produce retrospective diagnostics, but source/session/label and denominator acceptance gates remain unresolved.

100-session diagnostic (3,000 candidate rows; F1 derived from the same exploratory precision/recall; **all NOT VALIDATED**, no accepted CI):

| Target | Precision | Recall | Derived F1 | Base rate | Lift | Status |
|---|---:|---:|---:|---:|---:|---|
| +5% H+1 | 31.67% | 3.98% | 7.07% | 9.11% | 3.48× | NOT VALIDATED |
| +10% H+3 | 21.19% | 3.55% | 6.09% | 6.64% | 3.19× | NOT VALIDATED |
| +15% H+5 | 13.37% | 3.08% | 5.01% | 4.73% | 2.82× | NOT VALIDATED |
| +20% H+5 | 6.70% | 3.44% | 4.55% | 2.13% | 3.15× | NOT VALIDATED |
| +2% | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT AVAILABLE |

Target-specific 30-cutoff paired retrospective audit (150 picks per selector; 10,000 bootstrap replicates; **exploratory only / NOT VALIDATED**):

| Target | CURRENT_WINNER_PROB | P10_P20_MEAN | Challenger − baseline precision | 95% paired CI |
|---|---:|---:|---:|---:|
| +5% H+1 | 33/150 = 22.00% | 26/150 = 17.33% | −4.67 pp | [−9.33, 0.00] pp |
| +10% H+3 | 32/150 = 21.33% | 33/150 = 22.00% | +0.67 pp | [−3.33, +4.67] pp |
| +20% H+5 | 16/150 = 10.67% | 15/150 = 10.00% | −0.67 pp | [−3.33, +2.00] pp |

These are selected-pick precision diagnostics, not unique-stock capture rates, not profitable returns and not production evidence. The 200 date labels still include 13 holiday duplicates (187 unique content sessions); raw per-file official acquisition manifest and exact source-date reconciliation are absent. H+3 DATA_CONTAMINATED State has 24 matured observations in the prior accepted audit trail, below the fixed 50-per-State floor; it remains UNKNOWN. Do not lower the threshold.

### Track B — V11.3 Cost-aware Trade Replay

**UNKNOWN / NOT_AUTHORIZED / NOT_RUN.** No user-approved entry/exit/stop/circuit/position-sizing/overlap/cost assumptions and no independently reconciled execution ledger. Net return, win rate, expectancy, costs, profit factor and drawdown are not calculated.

### Track C — Global Capital Rotation (GCR)

**UNKNOWN / BLOCKED.** Macro-Geo P0 remains 6/8; synchronized vintage-aligned macro/sector/stock data, defensible issuer/product crosswalk and matured outcomes are not available. V11.4/V11.3 diagnostics are not GCR metrics.

## 4. 02-Dec morning alert — outcome review

The 02-Dec 08:45 alert used 01-Dec archive data and reported 0/5 qualified, 5 provisional. Run #415's latest picks are 01-Dec historical cutoffs and do not contain the 02-Dec alert symbols. No official 02-Dec EOD CM-UDiFF payload, per-file source manifest or independently reconciled symbol-level close/high rows were present in the retained artifact. Therefore all five 02-Dec outcomes remain PENDING; no false positive, success, adverse excursion or missed-winner claim is assigned.

The last available 01-Dec archive-derived review of the 30-Nov shadow cohort (10 selector rows / 7 unique symbols) reported ICIL and KRONOX close hits, SHALPAINTS high-touch only, and four close misses. These remain **NOT_ACCEPTED** without raw official source bytes, source timestamps and exact horizon-end reconciliation; they are not 02-Dec morning picks.

## 5. Comparable-day change and fixed-vs-rolling comparison

- No 01-Dec nightly review file was found; the 25-Nov nightly report is the latest repository baseline. A same-methodology 01-Dec pp comparison cannot be made.
- No accepted fixed-baseline or latest-rolling performance delta exists. Run #415's 30-cutoff series is retrospective/exploratory and cannot be compared directly with prior defective-label series.
- Reproducibility subtest in Run #415 reports byte-for-byte identical repeated retrospective outputs, input hash unchanged: `b8faf30c341d33a1b2d512579df116831b95a11925dcb52dab656f816e4b6e1e` (input `walk_forward_universe_probabilities.csv`). This is reproducibility only, not data/session correctness.
- QA `PASS` (200 raw files / 200 date labels / 3,009 symbols / 100% delivery coverage) is not semantic session acceptance. The existing calendar audit found 13/13 official holiday labels duplicate the preceding session; valid unique sessions = 187.
- Identity reconciliation remains open: 3,009 ranked symbols vs 2,640 security-master symbols; 366 of 2,791 01-Dec EQ symbols have no master join; 2 of 500 archive-derived movers lack ISIN.

## 6. Best 3 Stocks per Target — historical winners

- +2% H+1: UNKNOWN / BLOCKED
- +5% H+1: UNKNOWN / NOT_VALIDATED
- +10% H+3: UNKNOWN / NOT_VALIDATED
- +15% H+5: UNKNOWN / NOT_VALIDATED
- +20% H+5: UNKNOWN / NOT_VALIDATED

No target has three independently ranked historical winners that pass the archive, maturity, identity, universe and leakage-safe evidence gates. No stale or unverified stock is promoted into a historical Best-3 list.

## 7. Next-Session Top-5 Prospective Stock Picks — 03-Dec-2026

Official NSE 2026 Capital Market holiday circular lists 24-Nov and 25-Dec holidays but not 03-Dec; the next scheduled session is therefore 03-Dec, subject to any later exchange notice. All five below are **best-available carry-forward candidates from the 02-Dec morning alert**, not newly re-ranked or freshly qualified. Their reference closes are 01-Dec archive values, exact source receipt timestamps are unavailable, all evidence grades LOW, all probabilities UNKNOWN and all names remain watch-only.

| Rank | Company / NSE symbol / ISIN | Last archive reference (01-Dec; stale, not execution-verified) | Existing evidence | Scenario / horizon | Risk / invalidation |
|---:|---|---|---|---|---|
| 1 | V-Mart Retail Ltd — VMART / INE665J01013 | ₹788.50; exact source timestamp unavailable | EMA20 771.95 below EMA50 774.93; RVOL20 2.99; RS5 2.63; delivery 86.78%; turnover ₹15.42 Cr; Q2 filing 03-Nov | +2/+5 watch-only; +10/+15/+20 unverified; H+1–H+3 | EMA alignment incomplete; no fresh catalyst, sector breadth or ASM/GSM/circuit snapshot; invalidate on verified close below prior low / EMA20 structure |
| 2 | KFin Technologies Ltd — KFINTECH / INE138Y01010 | ₹973.60; exact source timestamp unavailable | EMA20 940.59 above EMA50 915.45; RVOL20 1.62; RS5 3.48; delivery 45.24%; turnover ₹187.73 Cr; Q2 filing 26-Oct | +2/+5 watch-only; +10/+15/+20 unverified; H+1–H+3 | 25-Nov SEBI adjudication penalty ₹10 lakh remains event flag; no fresh price/circuit confirmation; same structural invalidation |
| 3 | Unimech Aerospace and Manufacturing Ltd — UNIMECH / INE0U3I01011 | ₹1,854.20; exact source timestamp unavailable | EMA20 1,798.28 above EMA50 1,729.03; RVOL20 0.93; RS5 4.70; delivery 47.73%; turnover ₹31.31 Cr; Q1 FY27 filing 03-Aug | +2/+5 watch-only; +10/+15/+20 unverified; H+3–H+5 | RVOL below 1 and no fresh catalyst/sector confirmation; same structural invalidation |
| 4 | BSE Ltd — BSE / INE118H01025 | ₹4,080.00; exact source timestamp unavailable | EMA20 3,820.47 above EMA50 3,642.79; RVOL20 1.15; RS5 7.36; delivery 36.58%; turnover ₹1,918.02 Cr; Q2 filing 04-Nov | +2/+5 watch-only; +10/+15/+20 unverified; H+1–H+3 | No fresh catalyst or market-infrastructure sector breadth; current circuit/surveillance status missing |
| 5 | Laurus Labs Ltd — LAURUSLABS / INE947Q01028 | ₹2,519.30; exact source timestamp unavailable | EMA20 2,387.99 above EMA50 2,231.69; RVOL20 1.12; RS5 5.03; delivery 45.63%; turnover ₹822.73 Cr; Q2 call transcript 03-Nov | +2/+5 watch-only; +10/+15/+20 unverified; H+3–H+5 | 01-Dec pullback risk; dividend record date 06-Nov passed; no fresh catalyst |

**Common status:** 0 hard-gate-qualified; 5 provisional carry-forward only. No current price, target probability, target rupee price or buy recommendation is inferred. Fresh 02-Dec EOD evidence is required before any re-ranking. Near-miss/exclusion notes from the morning report remain: COHANCE (weak profit vs revenue and no fresh catalyst), JYOTHYLAB (RVOL20 0.72/no fresh catalyst), CDSL (strong results but RVOL20 0.80 and weaker RS); all remain unpromoted.

## 8. Daily India 2%–20% Winner Discovery + Missed-Winner Root-Cause Audit

**02-Dec full NSE EQ mover register: BLOCKED.** The retained Run #415 artifact contains no official 02-Dec EOD raw payload/source manifest and no full eligible-universe point-in-time decision ledger. SME/other series, corporate-action reconciliation, current surveillance/circuit, delivery and exact source timestamps were not available for this date. No full-universe 2/5/10/15/20% counts or root-cause claims are made.

The latest available 01-Dec archive-derived scan (2,791 EQ symbols) had 500 +2% to +20% movers; cumulative +2/+5/+10/+15/+20 counts 500/110/19/5/1; exclusive bands 390/91/14/4/1. This is **NOT_ACCEPTED as an official mover register**: raw source files, acquisition manifest, corporate-action reconciliation and full identity/decision trace remain missing. Do not carry it forward as 02-Dec data.

- 02-Dec morning false positives: NONE YET CLASSIFIED; all five candidate outcomes PENDING.
- 02-Dec same-universe missed winners: UNKNOWN/BLOCKED; no official full-universe EOD outcomes or cutoff-time decision ledger.
- 02-Dec root-cause contrast (false positive vs missed winner): NOT_COMPUTABLE.
- Prior 01-Dec archive leads remain separate: RATNAVEER pre-move supply-commitment chronology SUPPORTED, not causal proof; MTARTECH item is POST-MOVE_NEWS; HEGAM/DHANBANK/AFCONS/SYNCOMF/TEJASNET/DENTA/ENNATURE have no verified pre-move catalyst in currently retained evidence; TTL/POLYSPIN/MPDL microstructure remains HYPOTHESIS only. These do not explain 02-Dec movers.

## 9. আগের শিক্ষার কার্যকর প্রয়োগ

| Lesson ID | Earlier evidence | Applied today | Result | Blocker / next action |
|---|---|---|---|---|
| PW-LSN-20261121-001 / PW-LSN-20261123-001 | 200 labels include 13 holiday duplicates; 187 unique sessions | Refused to accept QA PASS as session correctness | FAIL / OPEN | Official raw manifest + exact DATE1/session-spine reconciliation |
| PW-LSN-20261125-001 | Maturity flags without exact horizon end dates | Rechecked Run #415 ledger and tracker code/workflow input contract | NOT_ACCEPTED; tracker job failed | Supply official session spine/manifest to expected paths; exact H+1/H+3/H+5 dates |
| PW-LSN-20261121-003 | Raw official EOD source bytes/manifest absent | Checked Run #415 artifact inventory | OPEN / PARTIAL | Capture official 02-Dec CM-UDiFF and source receipt/hash |
| PW-LSN-20261126-001 | Live 1m feed HTTP 403 / zero rows | Kept all 5 names provisional; no fresh quote admitted | OPEN / NOT_ACCEPTED | Official current price, risk and decision trace |
| PW-LSN-20261202-001 | 3,009 vs 2,640 security-master coverage; 366 unmapped | Preserved identity hard gate; no guessed mapping | OPEN / NOT_ACCEPTED | Official security-master reconciliation |

Success learning: ICIL/KRONOX archive-derived 01-Dec hits remain unaccepted and do not create a new success lesson. No new causal or predictive signal is claimed. No duplicate lesson ID was created.

## 10. Selection Failure & Missed-Winner Root-Cause Audit

- Matured false positives for 02-Dec alert: **PENDING** (0 accepted matured outcomes).
- Full-universe missed winners for 02-Dec: **UNKNOWN/BLOCKED**; exact missing scope is NSE EQ 02-Dec-2026 plus separate SME/other series, all five target bands and H+1/H+3/H+5 outcome paths.
- Per-symbol selector/filter attribution: **UNKNOWN** without a point-in-time universe inclusion/exclusion ledger and actual decision trace.
- No single hindsight event changes any filter, score, threshold, rank or production behavior.

**Next bounded actions (maximum 3):**

1. **Calendar-aware tracker workflow contract test.** Acceptance: workflow produces a hash-verified official NSE session spine at the exact path consumed by the tracker; 23-Nov cutoff maps H+1/H+3/H+5 to 25-Nov/27-Nov/01-Dec; holiday, duplicate, missing-session and missing-end-date cases remain PENDING/BLOCKED. Expected artifact: `calendar_aware_tracker_regression.json`. Blocker: downloader and tracker path/schema contract mismatch; no code change authorized here.
2. **02-Dec official EOD source capture + identity join.** Acceptance: permitted official CM-UDiFF final payload has trade date 02-Dec, exact URL/retrieval timestamp/bytes/hash; EQ symbols/series/ISIN reconcile to the official security master; unmapped rows stay UNKNOWN. Expected artifacts: `nse_eod_20261202_source_manifest.json`, `security_master_universe_reconciliation.json`. Blocker: raw official payload and per-file manifest absent from retained run artifact; NSE All Reports download must be obtained through an approved route.
3. **Full-universe decision and missed-winner reconciliation.** Acceptance: same-cutoff complete eligible NSE EQ universe; unique symbol vs signal-row parity; official H+1/H+3/H+5 high/close paths; target-specific denominator and cutoff-only decision trace; independent hash/read-back. Expected artifacts: `point_in_time_decision_ledger_audit.json`, `universe_missed_winner_reconciliation.json`, `missed_winner_root_cause_audit.json`. Blocker: no complete point-in-time decision ledger or accepted 02-Dec EOD outcomes.

Only proven gaps are carried forward: official session-spine provenance, exact maturity end dates, raw source manifest, security-master parity and full-universe decision trace. No unrelated scope added.

## 11. আজকের শিক্ষা ও গবেষণায় সংযোজন

- **New immutable lesson:** none; existing IDs are updated in-place.
- **Updated evidence:** PW-LSN-20261125-001 receives the Run #415 tracker failure and the static workflow/session-spine path mismatch; PW-LSN-20261121-003 receives the missing 02-Dec raw EOD/source-manifest occurrence; PW-LSN-20261126-001 carries forward the 02-Dec HTTP 403/no-fresh-quote gate; PW-LSN-20261202-001 remains open for symbol-master reconciliation.
- **Duplicate lessons excluded:** no new duplicate for holiday/session spine, missing maturity dates, source-health or identity coverage.
- **Observation research note:** add a bounded workflow-contract regression to the existing calendar/maturity lesson; no code/threshold/selector admission.
- **Not added:** no new success/predictive feature note, because ICIL/KRONOX outcomes are archive-only and not independently accepted.
- **Next verification:** rerun only the bounded calendar regression after the official session spine/manifest is supplied; then reconcile 02-Dec EOD source and same-universe missed winners.

## 12. Controls and acceptance status

- Validation jobs launched in this review: **0/10**; existing audit artifacts reused. No 120-minute prospective workflow rerun.
- Run #415 ZIP integrity: independently matched local SHA-256 above. Internal SHA-256: `watchlist_ledger.csv` `cac970859528a463a58d4d5786739c6c100b74d60a7cadbaa0ab9f836c533862`; `latest_picks.csv` `7b5050ca07a1d737b41de8c45f6b273ad0cea71bce780765518008e1fa06ca8c`; `walk_forward_metrics.json` `930aee2a3c8cf87273928b2a0125c2fcf63b070696788b1f4e04457d358a2f7e`; `strict_30_matured_cutoff_audit.json` `7fdedd22fe1534b4c178df528b4554bc3918abb184b695ffc63a5baf33931602`; `target5_h1_selector_experiment.json` `751f2c25a0c4f473bb66c867bb463ea4f26aada1d561a8120a84d77455b51430`; `reproducibility_check.json` `5a3a32f4e8eccd4932c9290a2e5accec2dd3d33ad3504d907567f691283b29c7`.
- Input `walk_forward_universe_probabilities.csv` hash recorded by reproducibility JSON: `b8faf30c341d33a1b2d512579df116831b95a11925dcb52dab656f816e4b6e1e`. Backtest code SHA-256s: `walk_forward_backtest.py` `22ddcdd73269c1c8082d07401647064232808506cfed76398c84b8772c1fc992`; `strict_30_matured_cutoff_audit.py` `0d24ef9381adfd17bb2e4811098c8486c8dc5a2a986d8a1929c42a8602815d63`; `target5_h1_selector_experiment.py` `3146340aaa8c97fdba84dbb49140cf3016a69310fc7b24621125ad01b9bceb98`; `multiwindow_retrospective_audit.py` `d641d5641cff07cb7c1c60fdafc50d66b71ff07c35b46efef45927706c0095cc`; reproducibility checker `7d5e5cc3cd4b775cdffa52f5a78ad99c43e616ec5e00d11a2ddaca721238ab7d`. Run #427 source dataset hashes from the morning report: processed dataset `36c58e5be21dffce91a756aa3036e2d130de5c9cdde122ad7582edd7cd67301a`; security master `a69395cd91c1555b77ea4e61f4d5eb648eec3af1acb6812ef95782e46bfeebc4`; ranked candidates `97cc7010f41f15ddc94c4fda55774751daac15cfb09c984bd99a084eb971888b`. Raw official source-file hash/acquisition manifest and separate model-configuration file hash remain missing.
- No denominator reconciliation or independent source verification passed; therefore no PASS is claimed for any performance metric or full-universe audit.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 remain unchanged. No planning/organizing admission, threshold change, production write or paid source.

**Final: PARTIAL / BLOCKED.** This report is a transparent audit of existing evidence, not a performance certification.


## 13. Evidence links
- [02-Dec Daily Unified Top-5 report](https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/blob/main/docs/DAILY_UNIFIED_TOP5_SWING_WATCHLIST_20261202.md)
- [Run #427 — morning alert](https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/actions/runs/46765393447)
- [Run #415 — after-close prospective audit](https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/actions/runs/46848358047)
- [Run #415 artifact #15588696487](https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/actions/runs/46848358047/artifacts/15588696487)
- [NSE 2026 Capital Market holiday circular](https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf)
- [NSE All Reports — CM-UDiFF Common Bhavcopy Final (ZIP)](https://www.nseindia.com/all-reports)

The official 02-Dec EOD CM-UDiFF payload was not captured in the retained run artifact; source URL receipt, publication/retrieval timestamp, raw bytes and raw-file SHA-256 remain NOT_CAPTURED.
