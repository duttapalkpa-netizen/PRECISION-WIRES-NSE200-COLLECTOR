# GCR Continuation 487 — Official NSE stock raw-file verification for H0 26-Oct-2026
Date: 2026-12-08
Scope: Validate the H0 26-Oct-2026 event window using the actual raw NSE Full Bhavcopy files already present in the Library and the matching GitHub Actions artifact. No new data request, no rebuild.

## 1. Sources and byte-level verification
- Library archive: `nse-200-session-raw-archive-5.zip`; 26,279,303 bytes; SHA-256 `3c15ceb5cd6cb3270515090eb8393d22f8ca609a6032d0d7e128c5b78fb57494`.
- GitHub Actions artifact: `nse-market-microstructure-200-session-partial-evidence-13210492158.zip`; 88,674,713 bytes; SHA-256 `6113181222478d2e1c9debf6204c1cd19afc83c6ff5bef0349036991aa0a50a3`.
- Compared all six target-date `sec_bhavdata_full` CSV payloads between the Library archive and the GitHub artifact. All six are byte-identical.
| Session | Rows | SHA-256 |
|---|---:|---|
| 26-Oct-2026 H0 | 3,526 | `0a6079a40b17a3bbfaeace9c5d8dfcefe2e8dbd6d4a139433c52451de2d3c235` |
| 27-Oct-2026 H+1 | 3,530 | `798c709d0a1028aca4fe4577c6363630b1e20b19ce89c7daf820601803cf8c07` |
| 28-Oct-2026 H+2 | 3,512 | `567be81b423dee706c91a1e79842ec8f875fe48a87b1212350067a2f7a62d720` |
| 29-Oct-2026 H+3 | 3,535 | `584c86f61e6bc03a6326a77be909dd67da5c936383a01b8759f1f7b7b82a189d` |
| 30-Oct-2026 H+4 | 3,503 | `f9f7c6f166980231e0bd3fc911be0773c1a5b301a41fd668f024e4cde411a7f7` |
| 02-Nov-2026 H+5 | 3,553 | `c4126082e992b68490e7571627f0bfe71a944f4f009222cea1ddb14042cbc0fd` |
- Each file contains the expected DATE1 and EQ records for BPCL, IOC and HINDPETRO. No symbol/series/date substitution.

## 2. Official raw stock closes and returns
Return formula: `(H+n EQ CLOSE_PRICE / H0 EQ CLOSE_PRICE - 1) × 100`.
| Symbol | H0 26-Oct | H+1 27-Oct | H+2 28-Oct | H+3 29-Oct | H+4 30-Oct | H+5 02-Nov |
|---|---:|---:|---:|---:|---:|---:|
| BPCL | 290.40 | 295.60 (+1.7906%) | 287.00 (-1.1708%) | 289.20 (-0.4132%) | 284.90 (-1.8939%) | 293.05 (+0.9125%) |
| IOC | 130.85 | 131.75 (+0.6878%) | 130.15 (-0.5350%) | 130.41 (-0.3363%) | 130.15 (-0.5350%) | 134.59 (+2.8582%) |
| HINDPETRO | 343.45 | 354.00 (+3.0718%) | 347.15 (+1.0773%) | 342.30 (-0.3348%) | 340.55 (-0.8444%) | 348.00 (+1.3248%) |

## 3. Prior provisional-value correction
- BPCL and IOC H+1/H+3/H+5 values from C474 diagnostic work match the official raw Full Bhavcopy calculations to 4 decimals.
- HINDPETRO C474 diagnostic H+3 +1.0773% is actually the 28-Oct H+2 return; its H+5 -0.8444% is actually the 30-Oct H+4 return.
- Correct official HINDPETRO values are H+3 (29-Oct) -0.3348% and H+5 (02-Nov) +1.3248%. The old secondary diagnostic values are superseded and must not be used for the official event window.

## 4. Index-file boundary
- The GitHub artifact's `REG_IND` and `REG1_IND` files are security surveillance/flag tables, not NIFTY 50 or NIFTY ENERGY OHLC.
- The `nse-historical-index-vix-probe` artifact contains NIFTY 50/India VIX history for 01–10-Oct-2025, not the 2026 event window.
- The `niftyindices-p0-historical-probe` artifact contains only the Historical Data landing-page HTML and metadata; it does not contain a selected index CSV.
- The existing Macro-Geo P0 normalized index-close panel ends 23-Oct-2026. It cannot provide H0 26-Oct or H+1/H+3/H+5 index returns.
- Direct retrieval of the official NSE/Nifty Indices target daily index CSV endpoints returned access errors in this session. No raw index OHLC CSV bytes or hashes were captured.
- Therefore stock raw H+1/H+3/H+5 validation is PASS, but index-adjusted returns for this 26-Oct event remain NOT_TESTED.

## 5. Output
- CSV: `data/gcr/GCR_UAE_EVENT_STOCK_RETURNS_20261026_20261102.csv`
- 3 symbols, H0 plus H+1 through H+5; SHA-256 `22ef3ee33d5a48c78080b7bb67906e6cb989df615e9d5bf9abb904e5aeda553b`.
- Commit: `762f2766423341cc57a01944af2bcdaa37b6af57`.

## 6. Updated acceptance
| Gate | Status |
|---|---|
| Six event-window official NSE Full Bhavcopy files in Library | PASS |
| Library/GitHub raw-file byte equality for all six dates | PASS |
| BPCL/IOC/HINDPETRO DATE1 + EQ validation | PASS |
| Official H+1/H+3/H+5 stock close returns for H0 26-Oct | PASS |
| HINDPETRO C474 provisional H+3/H+5 correction | PASS; official values replace misaligned secondary values |
| NIFTY 50/NIFTY ENERGY raw index OHLC for 26-Oct–02-Nov | NOT_CAPTURED |
| Index-adjusted returns for H0 26-Oct event | NOT_TESTED |
| June/July/Aug market-adjusted event windows | C485 descriptive close-panel PASS |
| TIA extraction receipt/filter/CAPTCHA/export/timezone | NOT_FOUND_IN_SEARCHED_LIBRARY/ARTIFACTS |
| Official FX raw payload for June/July/Aug | NOT_CAPTURED |
| UAE issuer-primary procurement and causal attribution | UNKNOWN / PARTIAL |

GCR remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE. The raw NSE stock data gate for the 26-Oct event is now closed; do not ask the user to re-upload these files or the 200-session archive.

## Invariants
₹0 spend; no paid data, no external contact, no synthetic rows/timestamps, no HS8 issuer imputation, no unsupported index source promotion, no production selector/ranking/CORE-672/engine/cohort changes, no workflow dispatch or PR merge; UNKNOWN neither PASS nor FAIL.
