# PRECISION-WIRES Research Verification 106 — Part-47
Date: 17-Dec-2026 (Asia/Kolkata)
Scope: refresh prior 3,027-row NSE swing candidate universe with user-uploaded 17-Dec Full Bhavcopy; research-only.

## 1. Mandatory continuity preflight and reuse
- Re-read GitHub Master Continuity Ledger through Part-46 (pre-Part-47 blob SHA `68f095dc09233be64fb57ab00897111c7e80f353`), Part-46 report and QA, Part-44 checkpoint, Part-42 report/QA/shortlist CSV.
- Re-downloaded existing Run #498 / artifact #17017842403. ZIP SHA-256 matches retained Part-42 value: `6da4f120ff24a0a8742830d32625a7ec73f98b4aca3f38a9db9790b5c8b2af99`; CRC test PASS; 25 members.
- Reused `outputs/finalists/ranked_candidates_all.csv` (3,027 rows / 3,027 unique symbols), existing 200-session panel and security master. No 200-session rebuild, no CORE-672 rerun, no live feed retry, no production/workflow changes.
- Reapplied Part-42 exact filter to 16-Dec rows: DATA_CONFIDENCE=HIGH; HISTORY_DEPTH>=150; EXPANSION_READY; EMA20>EMA50; RVOL20>=1.5; RS5>0; RET20_PCT<=12; DELIV20_AVG>=30. Result: 22 names; all 22 matched 17-Dec EQ rows.

## 2. Uploaded 17-Dec file: raw-byte and schema QA
- Exact original-filename Library file: `/sec_bhavdata_full_17122026.csv`; 403428 bytes; SHA-256 `0c2e574dd74e833b28dff49faea05664358cd9191cb99c5f4ea8847c36992b14`.
- A second Library copy under `/PRECISION-WIRES/Raw_NSE_Market_Data/` is byte-identical (same 403428 bytes and SHA-256); treated as duplicate, not a second source.
- Parsed rows: 3,573; columns: 15; every DATE1 is 17-Dec-2026; duplicate SYMBOL+SERIES keys: 0; blank symbols: 0; EQ rows: 2,808; no OHLC range inconsistencies; no numeric parse failures in price/volume/trade fields.
- 208 all-series rows use `-` for delivery; 0 EQ rows have delivery `-`. Missing markers were preserved, not converted to zero. Delivery percentages are within 0–100 where supplied.
- Important provenance boundary: user-uploaded file bytes and internal structure are verified; original NSE URL, download receipt and retrieval timestamp are not present, so official origin is NOT independently verified. Do not claim an NSE-source provenance PASS.
- Separate expected `MTO_17122026.DAT` was not identified. A Library item `upload-08.dat` is actually an OOXML workbook (62 sheets) whose NSE DATA CENTRE history ends 15-Oct-2026; it is not the 17-Dec MTO file. The uploaded 17-Dec Full Bhavcopy itself includes `DELIV_QTY` and `DELIV_PER` for all 2,808 EQ rows, so same-day delivery measures are available in this combined file.

## 3. Refreshed 22-candidate snapshot
- Joined exact 17-Dec EQ SYMBOL rows to the 22 Part-42 filtered candidates and reused their ISIN anchors. Five of the 22 have no ISIN in the retained security master; their identity gate remains UNKNOWN and they are not promoted.
- Recomputed 17-Dec close-to-previous-close return, intraday high-touch and low adverse excursion, current volume vs the prior 20-session average, delivery percentage vs prior 20-session baseline, and 20-/60-session prior high/low levels. These are descriptive EOD measures, not future probabilities.
- Candidate refresh CSV contains all 22 rows, original and refreshed features, resistance room and explicit gate outcome.

### Target-specific conditional watchlist (not actionable signals)
| Target scenario | Conditional watch rank | Symbol | 17-Dec close | Target price | Nearest prior resistance room | Key condition |
|---|---:|---|---:|---:|---:|---|
| +2% H+1 | 1 | SAMHI | ₹158.73 | ₹161.90 | 2.78% to prior 20D high | Hold above EMA20/50; reclaim/hold trigger; fresh intraday confirmation required |
| +2% H+1 | 2 | TARC | ₹127.55 | ₹130.10 | 6.23% to prior 20D high | Hold above EMA20/50; reclaim/hold trigger; fresh intraday confirmation required |
| +5% H+1/H+3 | 1 | TARC | ₹127.55 | ₹133.93 | 6.23% to prior 20D high | Breakout/hold; no gap chase; intraday confirmation required |
| +10% H+3 | — | None qualified | — | — | — | No verified candidate with acceptable current continuation and room |
| +15% / +20% H+5 | — | None qualified | — | — | — | No defensible target-specific evidence in this refresh |

### Five previous provisional names — 17-Dec EOD read-through
| Symbol | 16-Dec close | 17-Dec close | Close return | Intraday high-touch | 20D avg delivery | 17-Dec delivery | Delivery delta |
|---|---:|---:|---:|---:|---:|---:|---:|
| PATELRMART | ₹253.49 | ₹250.30 | -1.26% | +1.27% | 37.29% | 55.35% | +18.06 pp |
| KOLTEPATIL | ₹500.25 | ₹479.70 | -4.11% | -0.48% | 43.14% | 39.22% | -3.92 pp |
| BLS | ₹248.37 | ₹280.50 | +12.94% | +16.36% | 44.44% | 10.01% | -34.43 pp |
| MARATHON | ₹429.80 | ₹427.10 | -0.63% | +0.20% | 59.99% | 57.35% | -2.64 pp |
| CENTUM | ₹4738.90 | ₹4895.10 | +3.30% | +5.72% | 35.91% | 33.28% | -2.63 pp |

- PATELRMART: close -1.26%, RVOL20 refreshed 0.78x; delivery improved but no volume/price continuation. Not promoted.
- KOLTEPATIL: close -4.11%, RVOL20 0.29x; weak close and low volume. Not promoted.
- BLS: close +12.94%, intraday high +16.36%, but delivery fell to 10.01% from 44.44% baseline (-34.43 pp), with refreshed RVOL20 16.89x. Treat as high churn/exhaustion risk; reject continuation promotion despite headline return.
- MARATHON: close -0.63%, refreshed RVOL20 0.28x; no continuation confirmation.
- CENTUM: close +3.30%, intraday high +5.72%; delivery 33.28% vs 35.91% baseline (-2.63 pp), refreshed RVOL20 1.15x; price exceeded prior 20D high intraday but closed below it, leaving only 0.55% to that level. Do not assume another +2% without a sustained breakout.

## 4. High-Impact-First and decision
- 60–100 priorities remain ACTIVE; 41–59 DEFERRED; 1–40 PARKED. Source provenance, symbol+ISIN identity, data integrity, corporate-action, liquidity/execution and material downside remain mandatory hard gates.
- Two pullback names remain conditional watch-only for +2% H+1; TARC alone appears in the +5% H+1/H+3 conditional list. Both +2% names must first reclaim the 16-Dec close and then hold the required breakout level. This is a scenario/room screen, not calibrated probability or a buy signal. No +10/+15/+20 target rank is supported.
- Actionable finalists = 0 because the original NSE retrieval receipt/URL is absent, the live intraday feed remains blocked from Run #498, and no confirmed trigger/entry/invalidation/order-book evidence exists. Keep candidate release blocked.
- No automated NSE collection, endpoint probing, paid data, external contact or workflow dispatch. ₹0 spend.

## 5. Outputs and hashes

- Candidate CSV SHA-256: `96663eddeaa3a956b08ef83bceb32167d24937c1c6725bdb93121e9f846ce035`
- QA JSON SHA-256: `6f731878ff94f890d481b1d4d27530880f1ac433e86e1a7109e80cadc597a137`
