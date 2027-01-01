# PRECISION-WIRES V11.3 — PART-111/56
Date: 2027-01-01 (Asia/Kolkata) | Cost ₹0

## Preflight
- Main Ledger freshly fetched; latest blob `0665ba783e05bf89a6b9df60680bb9ff17f1674f`; PART-111/55 present.
- G0 register blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`: BLOCKED; approval provenance UNVERIFIED; authorized scopes empty.
- Existing Run #553 archive only. No new NSE collection, endpoint probe, workflow dispatch, backtest/replay, production edit or spend.

## Source and exact population
- Run #553 artifact #17138800063 / workflow run 50098090645; 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Universe 259,326 cutoff-symbol rows; Top-30 predictions 3,000; 100 cutoffs; exactly 30 predictions per cutoff.
- Duplicate universe/prediction keys: 0; prediction keys outside universe: 0.
- Candidate classification uses the Top-30 prediction membership as the positive prediction and future high-touch labels `FUT1_HIGH_PCT`, `FUT3_HIGH_PCT`, `FUT5_HIGH_PCT` at thresholds +2%, +3%, +5%. These are high-touch outcomes, not close returns or executable trade results.
- 152 H+1 labels per target are UNKNOWN; excluded from valid denominators. H+3/H+5 labels complete in this archive.

## Full-universe false-positive / missed-winner results
| Target | Horizon | Valid n | Unknown | TP | FP | FN | TN | Precision | Recall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| +2% | H+1 | 259,174 | 152 | 1,943 | 1,057 | 102,757 | 153,417 | 64.7667% | 1.8558% |\n| +2% | H+3 | 259,326 | 0 | 2,935 | 65 | 179,967 | 76,359 | 97.8333% | 1.6047% |\n| +2% | H+5 | 259,326 | 0 | 2,974 | 26 | 205,465 | 50,861 | 99.1333% | 1.4268% |\n| +3% | H+1 | 259,174 | 152 | 1,491 | 1,509 | 60,662 | 195,512 | 49.7000% | 2.3989% |\n| +3% | H+3 | 259,326 | 0 | 2,867 | 133 | 126,869 | 129,457 | 95.5667% | 2.2099% |\n| +3% | H+5 | 259,326 | 0 | 2,951 | 49 | 163,064 | 93,262 | 98.3667% | 1.7776% |\n| +5% | H+1 | 259,174 | 152 | 693 | 2,307 | 22,614 | 233,560 | 23.1000% | 2.9734% |\n| +5% | H+3 | 259,326 | 0 | 2,523 | 477 | 57,048 | 199,278 | 84.1000% | 4.2353% |\n| +5% | H+5 | 259,326 | 0 | 2,817 | 183 | 91,950 | 164,376 | 93.9000% | 2.9726% |\n
## Interpretation
- H+1 Top-30 misses most full-universe high-touch winners: recall ranges 1.86%–2.97%; +5% H+1 has 2,307 false positives and 22,614 missed winners.
- H+3/H+5 precision is high because the future maximum-high label is easier to touch over longer horizons; recall remains low (1.43%–4.24%). This must not be presented as executable-trade profitability.
- This is a candidate-level attribution of the existing retained predictions, not a correction of the selector. The archive has no independent new holdout; no before/after model comparison was run.
- Candidate Error Register contains Top-30 TP/FP, outside-Top30 FN, and UNKNOWN rows with cutoff, symbol, label, ranking score, probability and state.

## Reproducibility and acceptance
- Two independent clean runs produced byte-identical candidate register and summary CSV.
- Candidate-level FP/FN attribution: PASS. Predictive accuracy improvement: NOT PROVEN.
- Production acceptance: NOT ACCEPTED. G0 BLOCKED. PIT/ISIN NOT ESTABLISHED.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

## Compressed candidate register
- Full CSV: 87,353,752 bytes; SHA-256 `b8f8fb5a6282fff7a963699fa205e82e7e53d9625dbcb70759312ea90e9735a6`.
- Gzip copy: 28165501 bytes; SHA-256 `608f40ea79aa7ec9ecfc3df63bc43856b87ccd82cddf91ed2c8f64c523dce779`.