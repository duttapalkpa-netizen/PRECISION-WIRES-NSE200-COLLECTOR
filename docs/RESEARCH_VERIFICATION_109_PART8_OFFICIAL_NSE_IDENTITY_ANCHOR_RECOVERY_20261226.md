# Research Verification 109 — Part-8: Bounded Official NSE Identity-Anchor Recovery for Remaining Symbol Gaps
Date: 2026-12-26 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Branch: research/part109-3-explicit-session-spine-fix-20261226

## Preflight and reuse
- Re-read the Master Continuity & Acceptance Ledger at Part-109/7 commit `9048daf30f3cfb722f6e3f687fa219e4d716b38c`, plus Part-109/7 report, QA and five-row crosswalk.
- Reused Part-34's 43-row gap file and Part-109/7's 5/43 exact overlap; did not rebuild the 200-session panel, repeat 2,958 identity matches, re-download NSE raw data, or repeat prior MII/SHA/gzip tests.
- Confirmed repository is public and branch is `research/part109-3-explicit-session-spine-fix-20261226`.

## Bounded official-source search result
- Searched NSE-hosted corporate filings and listing circulars for the remaining 38 Part-109/7 gap symbols.
- Located 12 official NSE document observations covering 11 gap-symbol rows, including a two-date same-ISIN observation for `AMIRCHAND` and `AEROPLANE`.
- These are issuer/symbol/ISIN identity anchors, not necessarily symbol-change notices. The AMIRCHAND/AEROPLANE same-ISIN evidence is a candidate bridge only: the exact NSE symbol-change circular and effective date were not retrieved.
- Other identity anchors found: EXCEL, GFSTEELS, HEG, ICICIPRULI, LYPSAGEMS, MIRCELECTR, SANGINITA, SBINEQWETF, SBINMID150 and SILLYMONKS.
- Two anchors are ETFs (`SBINEQWETF`, `SBINMID150`); preserve instrument-type distinctions. Do not assume the 20-Nov PIT mismatch is a rename.
- All URLs point to official NSE archive domains. Search/indexed document content was inspected; original PDF/HTML bytes were not separately downloaded, captured as raw files, or SHA-256 hashed in this bounded pass.

## Classification and acceptance boundary
- Official current/dated symbol-to-ISIN anchor discovery: 12 observations / 11 gap-symbol rows.
- Exact old-to-new symbol-change event with effective date from this pass: 0 accepted.
- Historical session-wise ISIN continuity accepted: 0.
- Date-specific active/eligible PIT membership accepted: 0.
- No ISIN backfill, guessed effective date, symbol promotion, ETF reclassification, delisting/suspension inference or canonical-universe change.
- Remaining gap symbols without a located official identity anchor in this bounded search remain UNKNOWN. A search miss is not proof of absence.

## Artifacts
- Crosswalk: `data/research/PART109_8_OFFICIAL_NSE_IDENTITY_ANCHOR_CROSSWALK_20261226.csv`
- QA: `qa/results/PART109_8_OFFICIAL_NSE_IDENTITY_ANCHOR_QA_20261226.json`
- Report: `docs/RESEARCH_VERIFICATION_109_PART8_OFFICIAL_NSE_IDENTITY_ANCHOR_RECOVERY_20261226.md`

## Gate status
- Bounded official-source identity-anchor discovery: PASS (12 observations / 11 symbols; discovery only).
- Old-to-new symbol-change acceptance from Part-8: NOT_ESTABLISHED (0).
- Historical ISIN continuity: BLOCKED / 0 accepted rows.
- PIT active/eligible membership: BLOCKED / 0 accepted rows.
- MII population identity: UNKNOWN/BLOCKED (52 variants); 55/200 covered, 145/200 missing.
- Fixed Rolling Backtest: NOT_READY/BLOCKED.
- Matured H+1/H+3/H+5 and 2%-20% capture: NOT_VALIDATED.
- Final Acceptance: BLOCKED.

## Next highest-impact action
Use only retained official source artifacts to test exact date-aligned old/new ISIN continuity for the 4 direct Part-36 symbol-change records and the AMIRCHAND/AEROPLANE same-ISIN candidate; if date-aligned official master evidence is absent, preserve UNKNOWN. Do not run the Rolling Backtest before MII population, PIT, ISIN and session-source gates pass.

₹0 spend. No new NSE download/acquisition, login, endpoint probing, external contact, paid API, workflow dispatch, synthetic data, fabricated timestamp, forward-fill, merge or production edit. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.
