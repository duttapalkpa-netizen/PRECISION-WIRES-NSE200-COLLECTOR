# PRECISION-WIRES Research Verification 106 — Part-48
Date: 17-Dec-2026 (Asia/Kolkata)
Scope: High-Impact-First post-refresh risk gate audit of the 22 Part-47 candidates; research-only.

## 1. Mandatory continuity preflight
- Re-read current GitHub Master Continuity Ledger through Part-47 (blob `038f5884de60e30515a78142868ed13aad6bf164`), Part-47 report, QA, 22-row refresh CSV and SHA-256 manifest.
- Reused Run #498 / artifact #17017842403; ZIP SHA-256 `6da4f120ff24a0a8742830d32625a7ec73f98b4aca3f38a9db9790b5c8b2af99`; 3,027 ranked candidate universe and 200-session panel ending 16-Dec-2026.
- Reused the user-uploaded 17-Dec Full Bhavcopy; SHA-256 `0c2e574dd74e833b28dff49faea05664358cd9191cb99c5f4ea8847c36992b14`.
- No 200-session rebuild, CORE-672 rerun, live-feed retry, NSE endpoint probing, new raw data acquisition, workflow dispatch or production change.
- Library search did not surface a distinct 18-Dec-2026 EOD file. Part-48 therefore uses only verified-internal 17-Dec rows and does not infer a later session.

## 2. High-Impact-First selection
- 21 of 22 refreshed candidates have prior risk-adjusted score 60–100 (ACTIVE); 1 candidate INFRAIETF scores 59.59 (DEFERRED); none are in 1–40.
- The active 21 names were screened on current EMA20/EMA50 structure, refreshed RVOL20, delivery change vs 20-session baseline, room to prior 20-session high, retained ISIN and downside stress.
- Before downside stress, only SAMHI passes the combined structural screen (EMA20 & EMA50, RVOL20 >=1.5, delivery not below its 20D baseline, >=2% room to prior 20D high, ISIN anchor present). This is a research filter, not a calibrated probability.
- Five of the 22 retain no ISIN anchor and remain identity UNKNOWN; they are not eligible for promotion.
- The other high-scoring names fail one or more high-impact gates: insufficient RVOL, delivery fade, EMA structure, tight resistance, or identity.

## 3. Re-check of Part-47 watch names

### SAMHI
- 17-Dec close ₹158.73; previous close ₹159.53; reclaim needed +0.504%.
- 17-Dec high ₹161.78, low ₹156.80; refreshed RVOL20 1.60x; delivery 74.57% vs 20D baseline 52.81% (+21.76 pp).
- EMA20 ₹157.20 and EMA50 ₹156.81; close above both.
- Prior 20D high ₹163.15; 17-Dec-close-to-resistance room 2.78%; +2% target from 17-Dec close ₹161.90, still below that prior high.
- Conservative same-session low stress proxy: distance from 17-Dec close to low = 1.216%; theoretical +2% reward / this stress distance = 1.645:1. This does NOT meet the project's minimum 1:2 reward/risk gate. It is only a stress proxy; the intraday low may have occurred before a hypothetical entry and is not a validated stop.
- Decision: retain SAMHI as a high-priority observation only; do not call it a qualified +2% setup or actionable finalist. A +5% scenario would require a breakout above the prior 20D high and a newly validated executable risk plan; not qualified here.

### TARC
- 17-Dec close ₹127.55; previous close ₹127.83; reclaim needed +0.220%.
- 17-Dec high ₹130.00, low ₹122.70; refreshed RVOL20 1.58x; delivery 44.45% vs 20D baseline 49.20% (-4.75 pp).
- EMA20 ₹124.90 and EMA50 ₹124.00; close above both.
- Prior 20D high ₹135.50; 17-Dec-close-to-resistance room 6.23%; +5% target from 17-Dec close ₹133.93 remains below that prior high.
- Conservative same-session low stress proxy: distance from 17-Dec close to low = 3.802%; theoretical +2% reward / stress distance = 0.526:1; +5% reward / stress distance = 1.315:1. Neither meets minimum 1:2. Same caveat: this is not a validated stop or executable trade replay.
- Decision: downgrade Part-47's conditional +5% H+1/H+3 tag to observation-only. No qualified +5% setup.

## 4. Full 22-row risk screen and correction
- A complete row-level CSV is supplied with each candidate's score band, 17-Dec EOD levels, RVOL, delivery deviation, resistance room, target prices and target-specific conservative stress proxies.
- Target prices are scenario arithmetic from the 17-Dec close, not predictions. Intraday highs on the same date are not counted as forward target hits.
- SAMHI and TARC remain the two most relevant high-impact names to monitor, but both fail the 1:2 downside stress gate for the proposed near-term targets. No candidate is promoted to a target-qualified watchlist in Part-48.
- +2%, +5%, +10%, +15% and +20% target-wise actionable qualified counts: all zero. No calibrated probability claim.

## 5. Acceptance and remaining blockers
- Part-47 raw CSV structural QA remains accepted as byte/schema validation only. Official NSE origin is still UNKNOWN because original source URL, retrieval receipt and timestamp were not supplied.
- Run #498 live 1-minute feed remains blocked from prior evidence; no retry was performed. No fresh intraday trigger, order-book depth, spread, entry, stop or execution-cost replay is available.
- The 17-Dec same-day Full Bhavcopy contains delivery fields for EQ rows; a separate `MTO_17122026.DAT` was not verified.
- Actionable finalists = 0. Candidate release remains blocked. Do not use a 17-Dec EOD-only screen as a next-session order instruction.
- High-Impact-First unchanged: 60–100 ACTIVE; 41–59 DEFERRED; 1–40 PARKED. Mandatory provenance, identity, integrity, liquidity/execution and downside gates override score.

## 6. Persistence and invariants
- Report, QA, risk-screen CSV and SHA-256 manifest are committed to GitHub and read back after commit.
- Master Continuity Ledger appended with Part-48 and read back from GitHub.
- ₹0 spend; no automated NSE collection, paid API, external contact, synthetic row, fabricated timestamp, guessed mapping or workflow dispatch.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.

## Decision
`PART48_HIGH_IMPACT_RISK_GATE_AUDIT_COMPLETE__SAMHI_AND_TARC_OBSERVATION_ONLY__BOTH_FAIL_MINIMUM_1_TO_2_STRESS_RISK_GATE__NO_TARGET_QUALIFIED_CANDIDATES__ACTIONABLE_FINALISTS_ZERO__RUN498_AND_17DEC_EOD_REUSED__NO_PRODUCTION_CHANGE`
