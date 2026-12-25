# PRECISION-WIRES V11.3 — Nightly Rotation Backtest & Research Review
Date: 2026-12-16 (Asia/Kolkata)
Status: PARTIAL / NOT VALIDATED; observation-only

## Continuity preflight
- Master Continuity Ledger read-back: main blob c59fdbcacdd76aba14ac8ae268ff16761813ceaf; latest dated section Part-33 (2026-12-16). Part-31/32/33 evidence reused; no duplicate archive replay.
- Morning alert run: 6f8481a0-db28-8328-b3af-14bba25d4f14; cutoff 16-Dec-2026 08:48 IST; five symbols TATATECH, LUPIN, MOTHERSON, PERSISTENT, BAJAJ-AUTO; 0 hard-gate-qualified.
- No new workflow dispatched. Reused GitHub run 49834373981 (#498), commit 8b9a793c884b9895f76bfc88692f213a40627f1d, artifact 17017842403. Runtime 11m58s (>10m target). ZIP SHA-256 6da4f120ff24a0a8742830d32625a7ec73f98b4aca3f38a9db9790b5c8b2af99; independently re-downloaded and matched GitHub digest.
- Artifact QA says 200 raw files / 200 sessions / 200 dates / 3,027 symbols. However, per-file source manifest/receipts are absent from the ZIP; logs show automated requests through NSE All Reports. Under the previously recorded NSE terms/permission boundary, this run's panel remains exploratory pending source-usage/provenance acceptance.

## Input identities
- Processed EQ panel SHA-256 234e37e8537e7cbcd513ec160377ea7e50b262e92a1aef0e52fa21fbd37a6b9b (510,542 rows; 3,027 symbols; 200 distinct dates, 12-Mar to 16-Dec-2026).
- Security master SHA-256 09a3ee0b45e1c4265218f66e7f460ed8c26893e9ca13d3019f86e7043af9fa2b.
- Walk-forward predictions SHA-256 9d49661273937313901a7eee2d3fb7f49d022d9a6b3af09bb02043ba89d0ad94 (3,000 rows; 100 cutoffs; 1,325 unique symbols).
- Full-universe probabilities SHA-256 b3fcd5303efee929e6b514d46a0f6a257c55448242ecae8e952f1b19e97fab4e (258,917 rows; 100 cutoffs; 2,930 unique symbols).
- Ranked candidates SHA-256 9ef02abbaa28754d40e4b2006f4b18115214095749cac51347189ef6d11f0ac6.
- Code version pinned by commit 8b9a793c884b9895f76bfc88692f213a40627f1d; walk-forward script blob SHA-1 d085f7a2d35a88b4c4eaba65144a429a06961b09. Per-script SHA-256 was not captured.
- Separate Part-33 canonical research-only EQ panel ends 20-Nov-2026, 200 unique DATE1 sessions / 3,001 symbols, SHA-256 3346bda8a9cd8c937a6ebc94c16419a018fa4615fc1dfdbde411c0d04bfa641d. Do not silently merge these different vintages.

## Ultimate 2/5/10/15/20 Stock-Capture Alert — exploratory 100-cutoff series
All labels are future intraday-high touches. Unique-symbol counts are unions across 100 cutoffs; signal rows retain repeated cutoff occurrences. Denominator for unique capture is the unique full-universe winner-symbol union, not all symbols in the universe.

| Target / horizon | Hit rows / 3,000 | Precision | Recall (row) | F1 derived | Unique captured / unique winners | Unique missed | Excluded H+1 labels |
|---|---:|---:|---:|---:|---:|---:|---:|
| +2% H+1 | 1,938 | 64.60% | 1.85% | 3.60% | 1,002 / 2,907 (34.47%) | 1,905 | 147 |
| +5% H+1 | 688 | 22.93% | 2.95% | 5.23% | 478 / 2,659 (17.98%) | 2,181 | 147 |
| +10% H+3 | 1,258 | 41.93% | 12.33% | 19.06% | 728 / 2,046 (35.58%) | 1,318 | 0 |
| +15% H+5 | 1,027 | 34.23% | 14.94% | 20.80% | 537 / 1,574 (34.12%) | 1,037 | 0 |
| +20% H+5 | 559 | 18.63% | 25.51% | 21.54% | 303 / 759 (39.92%) | 456 | 0 |

False-positive signal rows: +2 1,062; +5 2,312; +10 1,742; +15 1,973; +20 2,441. Full-universe winner rows: +2 104,606; +5 23,303; +10 10,203; +15 6,876; +20 2,191.

Cutoff-cluster bootstrap 95% CIs (5,000 resamples; cutoff-cluster only, not symbol-cluster robust):
- +2: precision 62.03–67.10%; recall 1.77–1.94%; F1 3.44–3.77%.
- +5: precision 20.47–25.60%; recall 2.67–3.28%; F1 4.74–5.81%.
- +10: precision 38.47–45.37%; recall 11.62–13.08%; F1 18.08–20.03%.
- +15: precision 31.30–37.43%; recall 13.58–16.22%; F1 19.46–22.12%.
- +20: precision 16.43–21.03%; recall 23.37–27.83%; F1 19.66–23.35%.

**NOT VALIDATED:** CSV recomputation does not reconcile with walk_forward_metrics.json. JSON recall is +5 2.8167%, +10 11.5296%, +20 24.7986%, versus CSV-derived 2.9524%, 12.3297%, 25.5135%; JSON +20 precision 18.4667% versus CSV-derived 18.6333%. +2/+15 were derived from FUT1/FUT5 fields but are not configured probability targets in the JSON. H+1 universe has 147 missing future-high labels. No close-to-close or executable outcome fields exist. The walk-forward code's cutoff isolation, label construction and leakage prevention were not independently audited in this review; the JSON's time-split calibration description alone is insufficient for a leakage-safe PASS. No same-version fixed baseline was available, so percentage-point improvement versus the previous report is UNKNOWN and no improvement claim is made.

## Three performance tracks
- V11.4 Historical Behavioural Selector: EXPLORATORY / NOT VALIDATED. Candidate concentration exists, but row recall remains low, particularly +2/+5. H+3 state rows: 100 CONTINUATION_READY and 2,900 HIDDEN_WINNER_RECOVERY; the 50-row count floor is met only at raw row level, not accepted calibration because provenance and label reconciliation remain open.
- V11.3 Cost-aware Trade Replay: UNKNOWN / NOT_AUTHORIZED; no user-approved execution assumptions or independently reconciled executable replay.
- GCR: PAUSED / BLOCKED; no GCR work performed.

## Morning alert outcome review
For the 16-Dec 08:48 IST cohort (5 unique symbols / 5 rows), same-session close change versus 15-Dec previous close was: TATATECH -0.25%, LUPIN +2.42%, MOTHERSON -0.37%, PERSISTENT -1.78%, BAJAJ-AUTO -2.63%. Intraday high touched +2% for TATATECH (+2.19%), LUPIN (+2.90%) and MOTHERSON (+2.04%). This is H+0 only, not matured H+1/H+3/H+5 or executable return. H+1 awaits 17-Dec; H+3/H+5 remain immature.

## 16-Dec daily NSE EQ mover audit — exploratory
- 2,804 EQ symbols / 2,804 rows for 16-Dec.
- Close-to-close counts: >=2% 211; >=5% 52; >=10% 12; >=15% 6; >=20% 0.
- Intraday-high counts: >=2% 841; >=5% 175; >=10% 32; >=15% 13; >=20% 0.
- Daily mover causality is PARTIAL without the same-cutoff decision ledger and original source receipts. JAIBALAJI closed +19.99%, 95.2m shares, 4.87% delivery; a secondary announcement index reports a Maharashtra-government MoU on 15-Dec around 20:16–20:21 IST. Original NSE filing bytes not retrieved: SUPPORTED lead only, not VERIFIED cause. HPL closed +13.54%; secondary notices show price-movement clarification requests on 14/15-Dec, not a bullish fundamental catalyst. GRANDOAK +19.99% and other movers remain UNCONFIRMED / NO VERIFIED PUBLIC CATALYST FOUND in inspected evidence. No filter cause is inferred without a decision trace.

## Next-session Top-5 Prospective Watchlist — 17-Dec-2026
Cutoff: 16-Dec market close; NSE market-status record says closed 15:40 IST. Per-file retrieval timestamp unavailable. Reuses existing RISK_ADJUSTED_SCORE; no ranking logic changed. All are provisional, not qualified.

| Rank | Company / symbol | ISIN | Close | Existing score | Evidence | Main risk |
|---:|---|---|---:|---:|---|---|
| 1 | Patel Retail Ltd / PATELRMART | INE0R8B01010 | ₹253.49 | 78.06 | RVOL20 2.69; 20D +6.99%; RS5 +9.62; delivery 42.38%; close > EMA20 > EMA50 | No fresh verified catalyst; live 1m unavailable |
| 2 | Kolte-Patil Developers Ltd / KOLTEPATIL | INE094I01018 | ₹500.25 | 75.96 | RVOL20 4.14; 20D +8.74%; RS5 +7.83; delivery 21.71% | +7.20% same-day rise; gap/chase risk |
| 3 | Ravindra Energy Ltd / RELTD | INE206N01018 | ₹138.84 | 75.18 | RVOL20 3.88; 20D +5.29%; RS5 +5.70; delivery 70.78% | EMA20 below EMA50; already-expanded state |
| 4 | BLS International Services Ltd / BLS | INE153T01027 | ₹248.37 | 75.12 | RVOL20 41.55; turnover ~₹901.53cr; 20D +9.05% | Same-day delivery 6.81%; volume-spike/churn risk |
| 5 | Jaykay Enterprises Ltd / JAYKAY | INE903A01025 | ₹222.46 | 75.10 | RVOL20 6.67; 20D +25.03%; RS5 +9.00; delivery 16.14% | +9.24% same-day rise; extended |
 
Only +2% H+1 is retained as a provisional observation scenario; +5/+10/+15/+20 for these names remain UNVERIFIED / LOW EVIDENCE; probabilities UNKNOWN. All five remain provisional because live 1m access returned HTTP 403 (zero rows/symbols) and catalyst/risk gates are incomplete. ONIXSOLAR excluded due listing conflict (ISIN appears in panel, but FY2025-26 annual report says BSE-only); NIRAJISPAT excluded for liquidity (2,842 shares / ₹8.04 lakh turnover despite a 10% close move).

## Best-3 historical winners per target
All five target-specific lists remain UNKNOWN / NOT VALIDATED: no independently reconciled stock-level winner register, PIT eligible membership or corporate-action-adjusted outcomes.

## Root-cause audit and lessons
- 16-Dec morning-alert H+1/H+3/H+5 outcomes are not mature; H+0 observations are not scored.
- Full-universe missed-winner attribution is BLOCKED without the same-cutoff PIT decision ledger. Filter/CORE-672/engine blame remains UNKNOWN.
- Update existing lesson PW-LSN-20261121-002 for JSON/CSV label and denominator mismatch; retain PW-LSN-20261121-001 for session/label maturity and PW-LSN-20261125-001 for missing PIT decision ledger. No duplicate lesson ID and no production changes.

## Next research actions
1. Reconcile JSON metrics to prediction/universe CSV labels; acceptance: exact TP/FP/FN and cutoff denominators match. Artifact: walk_forward_metric_reconciliation.json. Blocker: 147 H+1 missing-label rows and unresolved JSON denominator logic.
2. Resolve source provenance/usage before reusing run498 data; acceptance: permitted official route, original per-file bytes/URLs/receipts/timestamps, manifest SHA-256, unique DATE1 and terms boundary. Artifact: run498_source_manifest_and_terms_disposition.json. Blocker: ZIP lacks per-file receipts/manifest; automated All Reports retrieval requires usage review.
3. Build cutoff-matched PIT eligible universe and decision trace; acceptance: symbol/series/ISIN denominator and all selected/rejected decision rows reconcile. Artifacts: point_in_time_decision_ledger_audit.json, universe_missed_winner_reconciliation.json, missed_winner_root_cause_audit.json. Blocker: authentic 20-Nov membership and full decision trace absent.

No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E or IPO-PLX V2.0 changes. No V11.3 trade assumptions. GCR remains paused. ₹0; no new acquisition or workflow dispatch in this nightly review.
