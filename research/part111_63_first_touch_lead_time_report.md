# PRECISION-WIRES V11.3 — PART-111/63
Date: 2027-01-02 | ₹0 | retained Run #553 offline only

## Preflight
- Main Ledger current blob: `d4b873983b2c13adfd156ccf3607264e958b37b1`; PART-111/62 is the latest recorded entry. No later PASS repeated.
- G0 current blob: `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision BLOCKED, approval provenance UNVERIFIED, all authorization scopes empty. No collection, endpoint probe, workflow dispatch, replay or production change.
- Library search confirmed PART-111/62 report, script, QA and hash manifest; its stage census is not repeated here.

## New measurement: first-touch lead-time audit
- Source: Run #553 artifact #17138800063, ZIP 63,733,200 bytes, SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Rebuilt future first-touch directly from observed daily HIGH_PRICE. For each cutoff-symbol, the cutoff session is excluded; a hit is the first of the next five observed sessions whose high reaches cutoff CLOSE_PRICE × (1 + target%). This yields a measurable 1–5-session touch distribution, independent of stored future-high summary labels.
- Population 259,174 cutoff-symbol rows with H+1 labels valid; 332 feature-history rows excluded; duplicate cutoff-symbol keys 0. Two clean runs produced byte-identical CSV and QA output.

## +5% H+5 first-touch distribution
- All universe: 82,804 hits / 259,174; precision 31.95%. Among hits, first touch occurred on session 1/2/3/4/5 in 28.11%/24.73%/19.26%/15.10%/12.80%.
- Early Accumulation: 28,729 hits / 85,294 candidates; coverage 34.70%, precision 33.68%, 56,565 false positives.
- Pre-breakout confluence: 3,693 / 9,972; coverage 4.46%, precision 37.03%, 6,279 false positives.
- Triple confirmation: 2,526 / 5,850; coverage 3.05%, precision 43.18%, 3,324 false positives.
- Thus stricter rules raise precision but miss 65.30% (early), 95.54% (pre-breakout) and 96.95% (triple) of all observed +5% first-touch events. This confirms the coverage/false-positive trade-off; it does not establish signal lead-time before move onset because all features are measured at the cutoff and touch is observed after cutoff.

## Critical reconciliation HOLD
The newly derived first-touch series does NOT reconcile to the archive's `FUT5_HIGH_PCT` labels. For +5%, stored label count >=5 is 94,281 on matched 258,486 rows, while direct next-five-session high vs cutoff close gives 82,520; 11,761 threshold classifications differ (among matched rows). The denominator/definition mismatch is material. Therefore the new first-touch timing distribution is a provisional independently-derived diagnostic, NOT accepted as a corrected ground-truth label. Exact lead-time, precision and recall against a trusted reconciled outcome definition remain HOLD until source label formula, date window, corporate-action treatment and universe matching are reconciled.

## Decision
- PASS: direct first-touch computation, stage attribution, deterministic reproduction, duplicate-key check.
- HOLD: outcome-label reconciliation, exact predictive lead-time claim, final false-positive calibration, PIT/ISIN and prospective validation.
- No accuracy lift claimed. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2 and GCR unchanged. G0 BLOCKED. No spend.

Decision: `PART111_63_FIRST_TOUCH_DERIVATION_PASS__OUTCOME_LABEL_RECONCILIATION_HOLD__NO_PROSPECTIVE_LEAD_TIME_PROOF__G0_BLOCKED__PRODUCTION_UNCHANGED__INR0`.