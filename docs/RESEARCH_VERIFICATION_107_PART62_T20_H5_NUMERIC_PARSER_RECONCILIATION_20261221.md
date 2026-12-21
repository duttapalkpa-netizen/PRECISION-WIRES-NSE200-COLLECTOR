# PRECISION-WIRES V11.3 — Part-62 T20_H5 numeric-parser reconciliation

Date: 21-Dec-2026 (Asia/Kolkata)
Status: ROOT_CAUSE_CONFIRMED — exact artifact CSV decimal text reconciles to original JSON counts.

## Scope and preservation
- Reused immutable Run #553 / ID `50098090645`, artifact #`17138800063`; ZIP 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- No workflow dispatch, NSE acquisition, 200-session rebuild, Engine A–E/CORE-672 rebuild, production change, external contact or spend.
- Source pipeline at commit `bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd`, blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`. Metrics HITS are calculated in-memory from `pred.FUT5_HIGH_PCT >= 20`; the CSV outputs are subsequently written with pandas `to_csv`.

## Exact reconciliation
| Population | CSV rows | pandas default parser >=20 | round-trip parser >=20 | Difference |
|---|---:|---:|---:|---:|
| Eligible universe | 259,326 | 2,187 | 2,083 | 104 |
| Selected predictions | 3,000 | 568 | 563 | 5 |

All 104 universe rows and all 5 selected rows that flip classification have exact stored CSV decimal text `19.999999999999996`. The default pandas parser converts these to 20.0; `float_precision='round_trip'` preserves the stored value below 20. Exact stored decimal text therefore yields 2,083 eligible positives and 563 selected TP, reconciling to the original in-memory JSON metrics.

### Five selected rows
| CUT_OFF | SYMBOL | FUT5_HIGH_PCT |
|---|---|---:|
| 2026-09-25 | REPRO | 19.999999999999996 |
| 2026-10-20 | REPL | 19.999999999999996 |
| 2026-10-26 | KRIDHANINF | 19.999999999999996 |
| 2026-10-29 | AVANCE | 19.999999999999996 |
| 2026-10-29 | ANNAPURNA | 19.999999999999996 |

### 104 eligible rows
The complete 104-key `CUT_OFF+SYMBOL` row list is preserved in `eligible_universe_parser_sensitive_rows.csv`; no keys were inferred or synthesized.

## Decision
- Part-58 accepted eligible positives / selected TP `2,083 / 563` are consistent with exact CSV decimal text and the original JSON.
- Part-61's `2,187 / 568` counts arose from default CSV float parsing, which rounds 104/5 stored values immediately below 20 to 20.0. These are parser-induced false positives, not additional market winners.
- No metrics promoted; Part-58 accepted result remains unchanged. The broader V11.4 validation, PIT/session-spine and source-permission gates remain independently open.
- Decision: `PART62_T20_H5_FLOAT_PARSER_PRECISION_ROOT_CAUSE_CONFIRMED__104_UNIVERSE_AND_5_SELECTED_FALSE_POSITIVE_PARSE_CLASSIFICATIONS__JSON_2083_563_RECONCILES_TO_EXACT_CSV_DECIMAL_TEXT__NO_PRODUCTION_CHANGE`.

## Evidence files
- Eligible parser-sensitive rows SHA-256: `2dd31734be4765577f64ae78631ed70a0e40726ce28b146ce9f378b03d54440e`
- Selected parser-sensitive rows SHA-256: `708ef8f4fe0ccd0ebd23ba7da2918b2d566648f869c01aa327632bab27bbaf6e`
- QA JSON SHA-256: `f9f9df0fb390f980f40e960d5ba9ab53093ecb724861c567e2bd468ef8f6a3be`
