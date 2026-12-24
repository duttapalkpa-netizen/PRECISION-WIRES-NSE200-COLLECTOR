# Nightly Rotation Backtest & Research Performance Review — 24-Dec-2026
Timezone: Asia/Kolkata | Observation-only | ₹0

## Executive status
PARTIAL / NOT VALIDATED. No new backtest or prospective workflow dispatched. Main branch unchanged; report and ledger append isolated on research/nightly-review-20261224.

## Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert
All targets: UNIQUE HIT UNKNOWN; UNIQUE MISS UNKNOWN; eligible denominator UNKNOWN; signal-row count UNKNOWN; capture rate UNKNOWN.
- +2% H+1; +5% H+1; +10% H+3; +15% H+5; +20% H+5: BLOCKED pending same-cutoff full EQ universe, PIT/ISIN mapping, raw EOD highs/closes, corporate-action adjustment, and independent denominator reconciliation.
- Intraday high-touch, close-to-close hit and executable trade win remain separate; none is independently verified in this run.
- Historical diagnostic rates 653/2,991, 458/2,975 and 164/2,966 remain NOT VALIDATED due known label/denominator defects. Prior 7-symbol shadow cohort is not a market-wide metric.

## Track scorecard
1. V11.4 Historical Behavioural Selector — NOT VALIDATED. Main ledger Part-30 (24-Dec) confirms Run #553's original metric producer still mixes selected-subset predictions with raw date-only universe positives. Exact eligible counts were reconciled in Part-30, but no producer integration or row-level replay was authorized. Part-31 adapter is isolated; unit tests NOT_RUN, integration NOT_AUTHORIZED. Precision/recall/F1/CI and Best-3 therefore not admitted.
2. V11.3 Cost-aware Trade Replay — UNKNOWN / NOT_AUTHORIZED. No approved execution assumptions plus independent replay.
3. GCR — PAUSED / BLOCKED; untouched.

## Current-session public market context (24-Dec-2026)
- Broad-market secondary EOD summary reports Nifty 50 -0.96%, 983 advancing / 1,621 declining / 35 unchanged among 2,639 main-board names; Nifty IT -2.38%, FMCG -2.09%, Realty -1.94%. This is context only, not an admitted official dataset.
- Secondary market scan flags JUBLINGREA +14.89%, GMDCLTD +7.46%, TVSELECT +11.2%, JBMA +20.0%, RIR +14.6%, OLECTRA +14.8%, FINEORG +10.0%. These are discovery leads only; full NSE EQ series/ISIN, raw OHLC, delivery, circuit/surveillance, corporate-action and official announcement chronology are not reconciled. No causal attribution or missed-winner status assigned.
- NSE All Reports page currently surfaced 21-Dec files in the indexed result, not a verified 24-Dec final CM UDiFF Bhavcopy/MII package. Full-universe 24-Dec mover register is BLOCKED.
- 25-Dec is Christmas holiday and 26–27 Dec are weekend; next regular session is 28-Dec-2026 (secondary public calendar reporting). No official NSE calendar file was retained in this review; calendar evidence is not archive-grade.

## Morning alert outcome review
The 23-Dec alert's H+1 horizon is 24-Dec. No saved 23-Dec alert artifact/row-level decision ledger was located in the current main docs listing during this run; prior 23-Dec report says the five names were NBCC, POLYMED, CIPLA, SHALPAINTS, TATACONSUM. Current web evidence does not substitute for the original cutoff rows or independently reconciled official EOD outcomes. All five outcomes remain PENDING/UNKNOWN for accepted scoring. H+3/H+5 remain immature.

## Previous lessons applied
- PW-LSN-20261223-001: NOT_RUN; no authorized implementation/test evidence in this nightly run.
- PW-LSN-20261223-002: NOT_RUN; checkout-path parity not retested.
- Part-30 denominator defect: confirmed OPEN from main ledger; Part-31 adapter exists in isolated branch, but tests/integration NOT_RUN/NOT_AUTHORIZED.
- No duplicate lesson created; no success pattern promoted.

## Best 3 Stocks per Target
Historical winners and prospective Best-3 for +2/+5/+10/+15/+20: UNKNOWN/BLOCKED. The discovery leads above are not ranked as historical winners or prospective picks.

## Next-Session Top-5 Prospective Stock Picks — 28-Dec-2026
No five evidence-qualified candidates can be supported from the available point-in-time evidence. Discovery leads (NOT picks, not ranked): JUBLINGREA, GMDCLTD, TVSELECT, JBMA, OLECTRA. Their 24-Dec moves are already observed outcomes, not proof of future continuation; exact cutoff, official reference close, delivery, official catalyst chronology and risk gates are missing. All target probabilities UNKNOWN; +10/+15/+20 UNVERIFIED / LOW EVIDENCE. No buy recommendation. Five hard-gate-qualified candidates: 0.

## Full-universe winner / missed-winner and root-cause audit
BLOCKED for 24-Dec NSE EQ. Missing: official complete EQ final bhavcopy, security-wise delivery, MII/circuit/surveillance, date-matched ISIN/PIT universe and original 24-Dec morning point-in-time decision ledger. Thus no complete winner denominator, false-positive list, missed-winner list, failure-vs-miss contrast or verified causes. No selector/filter blame inferred.

## Bounded next actions (no workflow dispatch)
1. Reconcile Part-31 adapter contract against Part-30 exact eligible counts using existing retained rows only. Acceptance: row-level key uniqueness, selected-label parity, TP+FN=eligible positives, FP+TN=eligible negatives, CSV/JSON byte-equivalent logical rows. Artifact: part31_adapter_offline_acceptance_20261225.json. Blocker: existing source rows and explicit authorization to execute offline tests.
2. Resolve the 23-Dec alert source/decision-ledger reference and compare H+1 outcomes only if original raw source bytes and PIT rows are already retained. Acceptance: exact cutoff, unique symbols, signal rows, DATE1, ISIN and separate high/close outcomes reconcile. Artifact: alert_h1_outcome_reconciliation_20261225.json. Blocker: morning alert raw artifact and official EOD package.
3. Keep permission-gate fixture/path lessons open; no implementation until named-file authorization; no NSE acquisition without applicable written permission. Artifacts: part15_permission_gate_regression_20261224.json and part15_direct_collector_checkout_parity_20261224.json. Blocker: G0/G1.

## Daily Lessons-Learned & Research Integration Loop
No new immutable lesson warranted from secondary market scan alone. Existing PW-LSN-20261223-001/-002 remain OPEN and NOT_RUN. Part-30 denominator defect remains OPEN; Part-31 adapter is a research-only proposal with tests NOT_RUN. No research note promoted from unverified market movers. Next verification: adapter arithmetic contract, original alert recovery, official EOD and PIT reconciliation.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A–E, IPO-PLX V2.0 unchanged. No GCR work. No NSE scraping/download, no synthetic data, no forward-fill, guessed mapping, fabricated timestamps, look-ahead, backtest or production admission.