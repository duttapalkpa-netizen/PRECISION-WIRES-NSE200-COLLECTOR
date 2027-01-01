# PRECISION-WIRES V11.3 — PART-111/59
Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0

## Scope and preflight
- Main Continuity Ledger fetched from `main`, blob `56be15d6ec3f8430556112c34daa28fbf48530c5`; latest completed entry before this work: PART-111/58.
- G0 permission register fetched, blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`, approval provenance `UNVERIFIED`, issuer/authorized entity/datasets/purposes/retrieval/workflow scopes empty.
- No new data collection, endpoint probe, workflow dispatch, replay/backtest, production edit, or spend.
- Reused existing Run #553 Actions artifact #17138800063 / workflow run 50098090645, downloaded read-only. ZIP bytes 63,733,200; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Archive contains 259,326 cutoff-symbol universe rows, 510,916 historical rows, 3,030 symbols and 3,000 stored Top-30 predictions across 100 cutoffs. Historical coverage is 200 observed sessions per available symbol.

## New candidate-level output
Recomputed the PART-111/51 feature definitions from prior-only 20-session windows and joined the features to the exact Top-30 membership and future-high labels:
- `VOLUME_EXPANSION`: current traded quantity / mean of previous 20 observed sessions >= 1.5.
- `PRICE_STRUCTURE`: positive 5- and 20-session close returns, each above the same-cutoff universe median.
- `BREAKOUT_CONFIRMED`: current close >= maximum high of previous 20 observed sessions.
- Feature patterns are the eight mutually exclusive V/P/B combinations: NONE, VOLUME_ONLY, PRICE_ONLY, BREAKOUT_ONLY, VOLUME_PRICE, VOLUME_BREAKOUT, PRICE_BREAKOUT, TRIPLE_CONFLUENCE.
- 332 universe rows lacked the required historical feature window and were excluded, not imputed. H+1 has a further 152 unknown future labels; H+3/H+5 have no unknown labels in this archive. Eligible rows: 258,842 (H+1) and 258,994 (H+3/H+5).
- Produced 72 feature-pattern × target/horizon rows, 27 individual-feature attribution rows and 9 missed-winner coverage summaries.

## Key findings
- Top-30 membership has the same feature-pattern composition for all target labels: NONE 339, VOLUME_ONLY 2,638, PRICE_ONLY 9, VOLUME_PRICE 14; zero selected candidates in BREAKOUT_ONLY, VOLUME_BREAKOUT, PRICE_BREAKOUT and TRIPLE_CONFLUENCE patterns.
- Therefore all 5,850 triple-confluence candidates in the eligible universe are outside the stored Top-30 set. Their future high-touch outcomes include 3,047 +2% H+1 winners, 2,134 +3% H+1 winners, and 1,149 +5% H+1 winners; these are candidate-level missed high-touch outcomes, not executable trades.
- Across the nine target/horizon cells, the union of the three individual features is present in 27.49%–38.87% of missed winners. It is not a proposed ranking/selection rule and does not establish incremental winner capture at a fixed candidate budget.
- At +5% H+1, 8,771 of 22,566 missed winners have at least one of the three features (38.87%); 1,149 are triple-confluence (5.09% of missed winners). 13,795 missed winners have none of the three features.
- Triple-confluence candidates are all outside Top-30; within that feature pattern at +5% H+1, 1,149 are winners and 4,701 are non-winners (19.64% high-touch precision if the pattern is treated as a standalone flag). This does not imply a profitable strategy.

## Independent reconciliation and reproducibility
- Reconstructed confusion matrices for the five applicable PART-111/51 feature rules (Volume Expansion, Price Structure, Breakout Confirmed, Volume+Price Structure, and triple confluence) across all nine target/horizon cells: 45/45 exact TP/FP/FN/TN reconciliations. `VOLUME_NEAR_BREAKOUT` was excluded from this cross-check because it requires the separate 0–2% near-high condition, not represented by the three-bit pattern alone.
- Pattern matrix accounting reconciles for all 9 cells; each cell has 8 exhaustive mutually exclusive patterns and TP+FP+FN+TN equals the eligible population.
- Two independent clean runs produced byte-identical CSV and QA outputs.
- This is candidate-level attribution, not a correction or refit. No independent holdout, before/after selector comparison, fixed-budget reranking, or executable return validation was performed. Predictive accuracy improvement: NOT PROVEN.

## Artifact SHA-256
- Source Run #553 ZIP: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`
- Reproduction script: `13153e45ffe728f5af96cffae8a412a2b0f9891a85b842f45a4e5829db861575`
- Feature-pattern error-class CSV: `07971058443db6aebba308818af45ed8b47e0f15334d78e80d9322344a7002d7`
- Missed-winner coverage CSV: `07e22cd4c7ba976b7b7c0070c62c71ca94ef2889e9116b4eeb52aa0cc9555104`
- Individual feature attribution CSV: `193fa540891e54458904f00914ad5aaa31b80fe52f1e511e95a0f1868de7b1ad`
- QA JSON: `42d796b15ddc2abc75a821d6d6784cadeae9f1461afe0fa9d2bcbde0652298c2`

## Acceptance
- New candidate-level three-feature pattern attribution: PASS.
- 45/45 independent feature confusion-matrix reconciliation: PASS.
- 9×8 pattern exhaustiveness and accounting: PASS.
- Two-run byte-identical reproduction: PASS.
- Predictive accuracy improvement: NOT PROVEN.
- PIT/ISIN: NOT ESTABLISHED.
- G0: BLOCKED; approval provenance UNVERIFIED.
- Production acceptance: NOT ACCEPTED. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

Decision: `PART111_59_CANDIDATE_FEATURE_PATTERN_ATTRIBUTION_PASS__45_OF_45_FEATURE_METRIC_RECONCILIATION__TRIPLE_CONFLUENCE_ABSENT_FROM_TOP30__NO_ACCURACY_LIFT_PROOF__G0_BLOCKED__INR0`