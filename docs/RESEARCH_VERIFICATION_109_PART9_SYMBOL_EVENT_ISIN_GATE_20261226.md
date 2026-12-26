# Research Verification 109 — Part-9: Official Symbol-Event Reconciliation and Data-Use Gate
Date: 2026-12-26 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Branch: research/part109-3-explicit-session-spine-fix-20261226

## Preflight
- Re-read the Part-109/8 continuity ledger, crosswalk, QA and report. Prior accepted PASS work was reused; no raw Bhavcopy/MII downloads, repeated hashes, gzip tests, panel rebuild, or 2,958-row rematch.
- Prior state: Security Bhavcopy integrity 200/200; MII 55/200 dates covered, 145/200 missing; 52 archive variant identities UNKNOWN; PIT accepted rows 0; historical session-wise ISIN accepted rows 0; Rolling Backtest NOT_READY; matured H+1/H+3/H+5 NOT_VALIDATED.

## Symbol-event evidence recovered
- Direct NSE circulars verified for ABCOTS→ABCIND (NSE/CML/77131; effective 2026-11-02), AKZOINDIA→JSWDULUX (NSE/CML/73652; effective 2026-04-15), ARISINFRA→ARIS (NSE/CML/72592; effective 2026-02-09), and LTIM→LTM (NSE/CML/72948; effective 2026-02-27).
- AMIRCHAND→AEROPLANE (NSE/CML/75196; effective 2026-07-20) is corroborated by two independent announcement/index records reproducing NSE circular text; the primary NSE archive PDF URL and raw bytes were not independently retrieved in this pass.
- INFIBEAM→CCAVENUE remains corroborative-only; primary NSE/CML/72519 circular not retrieved.
- These results establish dated symbol-event mappings, not date-by-date ISIN continuity or PIT active/eligible status.
- AKZOINDIA/JSWDULUX requires a dedicated ISIN conflict investigation: retained current anchor INE133A01029 differs from a prior retained anchor INE133A01011. No resolution or historical backfill is made.
- Source URLs for four direct NSE PDFs are recorded in the crosswalk. No source PDF/HTML bytes were downloaded or SHA-256 hashed in Part-9; therefore source-file SHA-256 remains NOT_GENERATED, not PASS.

## NSE data-use / collection gate
- Current NSE Terms of Use state that copying/storing website content requires prior written permission unless content is made available for download; they prohibit use of website data for simulation and systematic/automated collection.
- NSE's current disclaimer limits no-cost research-oriented data access to accredited academic institutions, recognized research organizations and think tanks, and expressly excludes commercial, speculative or investigative purposes.
- Project context is individual speculative stock research/backtesting; no institutional eligibility or written permission is established. Following the user's standing instruction, no institutional application, outbound contact, login, scraping, endpoint probing, or further MII acquisition is pursued.
- Therefore 145 MII rows remain BLOCKED_PERMISSION_NOT_ESTABLISHED; existing archive variant identity remains UNKNOWN where receipts are absent. Security Bhavcopy is not a substitute for MII. Existing 200/200 Bhavcopy hash PASS is retained, not repeated.

## Gate status
- Four direct NSE symbol-change circular events: PASS (event mapping only).
- AMIRCHAND/AEROPLANE: SUPPORTED/CORROBORATED; primary NSE file retrieval pending.
- INFIBEAM/CCAVENUE: CORROBORATIVE_ONLY.
- Historical session-wise ISIN continuity: BLOCKED / 0 accepted rows.
- PIT active/eligible membership: BLOCKED / 0 accepted rows.
- MII: 55/200 covered; 145/200 blocked; 52 variant identities UNKNOWN.
- Rolling Backtest: NOT_READY/BLOCKED; not run.
- Matured H+1/H+3/H+5: NOT_VALIDATED.
- 2%-20% capture: NOT_VALIDATED; no stock picks released.
- Final Acceptance: BLOCKED.

## Artifacts
- Crosswalk: data/research/PART109_9_SYMBOL_EVENT_ISIN_GATE_CROSSWALK_20261226.csv
- QA: qa/results/PART109_9_SYMBOL_EVENT_ISIN_GATE_QA_20261226.json
- Report: docs/RESEARCH_VERIFICATION_109_PART9_SYMBOL_EVENT_ISIN_GATE_20261226.md

## Decision / next permissible work
- Treat the four direct circulars as event-level symbol mapping only. Do not infer historical ISIN continuity, PIT membership, tradability or eligibility.
- If the user later supplies legitimately held source files or an explicit permission basis, independently hash and inspect those bytes and proceed only within that authorization. Until then, do not acquire the blocked MII files or run the backtest.
- No 2%-20% stock recommendations can be validated from this evidence state.

₹0. No new NSE acquisition, external contact, institutional application, paid API, scraping, endpoint probe, synthetic data, fabricated timestamp, forward-fill, or production edit. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.
