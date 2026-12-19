# PRECISION-WIRES Research Verification 106 — Part-73
Date: 19-Dec-2026 (Asia/Kolkata) | Scope: one new matured cutoff, Rank 31–50 shadow-only.

## Continuity and reuse
- Re-read the Master Continuity Ledger, Part-71 corrected missed-winner report, Part-72 paired-cutoff report, and searched Library for prior NSE raw files. Library contains the 17-Dec full bhavcopy, but no 18-Dec raw file/session manifest was found.
- Reused Run #553 / artifact 17138800063 (ZIP SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`) and Run #614 / workflow run 50448839432 / job 155662097810 / artifact 17294002956 (ZIP SHA-256 `c8e632e4c816b9d48696cf8300d0341942e93c94749be8b3be61013a8a287722`).
- Run #614 contains a 200-session processed panel from 16-Mar to 18-Dec-2026 (511,285 rows; 3,032 symbols). Its embedded QA reports 200/200 sessions, delivery coverage 100%, PASS. Processed panel SHA-256 `a8d17bb8151c5ff5efd8facade09f2a69fa83241fa9174357f27f27b21a0c8eb`.
- Critical overlap check: 100 cutoffs in each run, 99 overlap; only new cutoff = 11-Dec-2026. This is one matured new cutoff, not a fresh 100-cutoff validation.
- Run #614 was automatically triggered by Part-72 push commits and reran the 200-session acquisition, walk-forward, A/B/C/D/E technical core and 672 matrix. This was an unwanted automatic side effect. Part-73 audit itself only reads existing artifacts; it did not rebuild engines.

## New-cutoff results
- Universe: 2,757 unique symbols; 1 missing RANKING_SCORE (rank UNKNOWN). Recorded Top-30 = 30 rows and recomputed RANKING_SCORE Top-30 parity PASS.
- Exact raw-string Decimal thresholds; H+1 valid labels 2,754; H+3/H+5 valid labels 2,757. UNKNOWN is excluded, never treated as FAIL.
| Outcome | Top-30 | Rank 31–50 | Rank 51–100 | Universe winners |
|---|---:|---:|---:|---:|
| H1 +2% | 19/29 (65.52%) | 10/20 (50.00%) | 29/50 (58.00%) | 1,041 |
| H1 +5% | 9/29 (31.03%) | 2/20 (10.00%) | 7/50 (14.00%) | 221 |
| H3 +10% | 10/30 (33.33%) | 4/20 (20.00%) | 8/50 (16.00%) | 103 |
| H3 +20% | 3/30 (10.00%) | 0/20 (0.00%) | 1/50 (2.00%) | 4 |
| H5 +20% | 5/30 (16.67%) | 1/20 (5.00%) | 2/50 (4.00%) | 12 |
- Rank 31–50 hits: H1 +2: CTE, VIVOBIOT, INTENTECH, TPHQ, ARIHANTSUP, RMDRIP, ELANTAS, CELEBRITY, CREATIVEYE, CALSOFT; H1 +5: CELEBRITY, CREATIVEYE; H3 +10: VIVOBIOT, INTENTECH, RMDRIP, CREATIVEYE; H3 +20: none; H5 +20: SOMATEX. These are retrospective outcomes for 11-Dec, not current calls.
- All 20 shadow rows are HIDDEN_WINNER_RECOVERY; transition mix: PRESSURE_FADE 9, STABLE_TRANSITION 7, DEMAND_CONFIRMATION 2, PRESSURE_BUILD 1, EXHAUSTION_BUILD 1.
- Turnover (₹ lakh) across the 20 names: min 0.52, median 107.285, max 10,981.13; 6/20 below ₹10 lakh, 9/20 below ₹100 lakh. Delivery % median 63.25%, range 17.47–98.95%. Descriptive only; no executable-cost model.
- Sector is absent from universe/panel/security master; sector result UNKNOWN. All shadow rows share one state, so state-stratified comparison is not estimable. One cutoff cannot support CI/bootstrap/significance; none claimed.

## Source and release blockers
- Official NSE All Reports page lists 18-Dec `sec_bhavdata_full_18122026.csv` (395.53 KB), `BhavCopy_NSE_CM_0_0_0_20261218_F_0000.csv.zip` (204.86 KB), and `MTO_18122026.DAT` (129.21 KB). Listing confirmed, but raw bytes/download receipt/SHA-256 not admitted. Source: https://www.nseindia.in/all-reports
- Run #614 live 1-minute feed = BLOCKED_SOURCE_ACCESS_403 (0 rows); final selection = PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED (RISK_GEO_NOT_AVAILABLE, LIVE_INTRADAY_1M_FEED_MISSING). GDELT timeout and Google News RSS NameError also recorded.
- Prospective watchlist tracker run #427 / 50342558550 failed: `BLOCKED: official NSE session spine or manifest missing`. No current prospective cohort accepted.
- Keep Production Top-30. No Top-50/100 promotion, selector/ranking/+1 PRESSURE_FADE/Engine A–E/CORE-672 changes.

## Automatic rerun prevention
- Found `.github/workflows/nse_collector.yml` push paths did not ignore Part research artifacts, so Part-72 commits triggered the full collector.
- Added path ignores for `research/part*.py`, `research/results/part*`, `qa/results/part*`. Commit `069d8f476f2fed46e1ac1238441ce024f518d0d7`; workflow blob `f1b87584fd2b859c7b0e57f60804f0ab0b47a423`.
- Commit workflow read-back confirms no NSE Historical Backbone collector was triggered by the guard commit; only the unrelated persist_imf_emde_panel workflow failed. Trigger-only change, no production logic change.

## QA and decision
- PASS: artifact hashes, 99/100 overlap reconciliation, 1 new cutoff identification, 2,757 unique keys, Top-30 parity, rank-band counts, exact Decimal labels, H+1 UNKNOWN handling, 15 metric cells, 20 shadow rows and liquidity joins.
- UNKNOWN: independent multi-cutoff validation, CI, sector/state stratification, cost-aware executable returns and current prospective candidate release.
- Decision: Rank 31–50 stays shadow-only. One new cutoff gives some H3 +10/H5 +20 hits, but H1 +5 precision is 10%, H3 +20 has zero hits, and liquidity is highly dispersed. Insufficient evidence for stable improvement.

## Provenance
- Run #553 ZIP: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`
- Run #614 ZIP: `c8e632e4c816b9d48696cf8300d0341942e93c94749be8b3be61013a8a287722`
- Panel SHA-256: `a8d17bb8151c5ff5efd8facade09f2a69fa83241fa9174357f27f27b21a0c8eb`
- Universe SHA-256: `89b7f69ff8413819cb65d336a924ce7b30338c13ad0414ab64aab7723026f31a`
- Predictions SHA-256: `a8b0ef23ac985826f7e7e8cf9be611f4a59915a16c2e9e0576e903b45624393b`
- Metrics CSV SHA-256: `4af2dff188b721c109418dd7bde6e41e9730bc7487cf318a56171320d2bb9b7b`
- Shadow CSV SHA-256: `6e5234c0df2c33442a34fea93c3d1a0aa774b892e80a69dcc626eefbb8662bd7`
- QA SHA-256: `841aaab0076aa2280e45abdfa75f6f12eec8db06d2d49c1accbcd14dce7baed9`
- Reproducer SHA-256: `b812bee9b899908f66266028d3419d2f513e40374c7398c94c0545db05e656a6`

Decision: `PART73_ONE_NEW_MATURED_CUTOFF_ONLY__RANK31_50_SHADOW_ONLY__INDEPENDENT_VALIDATION_UNKNOWN__AUTO_RERUN_PATH_FILTER_FIXED__TOP30_PRODUCTION_UNCHANGED`.
