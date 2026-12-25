# PRECISION-WIRES V11.3 — Research Verification 107, Part-85
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — targeted primary NSE evidence recovery for unresolved symbol transitions

Decision: PART85_TWO_PRIMARY_NSE_SYMBOL_TRANSITIONS_CONFIRMED__SHUKRA_ISIN_ANCHOR_FOUND__HISTORICAL_PER_SESSION_ISIN_AND_PIT_MEMBERSHIP_STILL_BLOCKED

## 1. Continuity preflight
- Default-branch HEAD at start: 89ccaf1ff0f18ab0fd1692e24120a3d89b44a2ee (Part-84).
- Re-read Master Continuity Ledger (blob SHA ef6a5c04658c6c07d807b6f9bdd8304401c684c2), Part-84 report/QA, Part-83 lineage report, and reused Part-34 43-pair gap, Part-35 rename audit, Part-36 official-source register, Part-37 history cross-check and Part-39 seven-record reconciliation.
- Reused prior PASS work. No repeated 37-candidate discovery, 2,958/3,001 crosswalk, 200-session panel build, 200-file rehash, Engine A-E / CORE-672 rebuild or previous circular collection.
- Part-84 already exists and remains unchanged; this is its next continuation, Part-85.

## 2. New primary-source evidence
### SHUKRAPHAR -> SHUKRAMED
- Primary NSE Listing circular NSE/CML/77446, Circular Ref. 2061/2026, dated 16-Nov-2026, confirms the symbol change effective 20-Nov-2026.
- Official NSE-hosted issuer Regulation 30 filing dated 16-Nov-2026 confirms old symbol SHUKRAPHAR, new symbol SHUKRAMED, ISIN INE551C01044, NSE approval letter NSE/LIST/418, and the same effective date.
- Official NSE-hosted issuer iXBRL filing dated 04-Nov-2026 independently identifies SHUKRAPHAR with ISIN INE551C01044.
- Exact dated symbol transition and issuer ISIN anchor are source-confirmed. This does not prove ISIN on every historical daily panel row or date-specific active/eligible status.

### VIRAT -> BRAHMVIRAT
- Primary NSE Listing circular NSE/CML/77472, Circular Ref. 2075/2026, dated 17-Nov-2026, confirms the symbol change effective 19-Nov-2026.
- The circular explicitly states VIRAT was in the NSE "Permitted to Trade" category and the change followed communication from BSE.
- An NSE-hosted issuer financial-results filing dated 06-Nov-2026 identifies BRAHM VIRAT INDUSTRIES CORPORATION LIMITED as formerly VIRAT INDUSTRIES LIMITED.
- Exact dated symbol transition is source-confirmed. No ISIN anchor was verified in this pass. "Permitted to Trade" is not promoted to ordinary active/eligible trading status.

## 3. Official source register
1. NSE Circular NSE/CML/77446: https://nsearchives.nseindia.com/content/circulars/CML77446.pdf
2. SHUKRA issuer Regulation 30 filing: https://nsearchives.nseindia.com/corporate/SHUKRA_16112026190531_Reg_30_change_of_name_shukra_sw.pdf
3. SHUKRA NSE iXBRL filing: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_209919_04112026210639_iXBRL_WEB.html
4. NSE Circular NSE/CML/77472: https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
5. VIRAT issuer filing: https://nsearchives.nseindia.com/corporate/ICEMAKE_06112026115941_NSENP061126.pdf
6. NSE Securities Available for Trading discovery page, listing Changes in Symbols (.csv), 62 KB, updated 08-Dec-2026: https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading
- The discovery page is visible in search indexing, but its page/download endpoint was not retrievable in the available reader. No bulk CSV bytes, receipt, byte count or SHA-256 were obtained; no byte comparison to the Library reference copy is claimed.

## 4. Updated status — narrow scope
- Two previously unresolved symbol-history rows now have primary NSE circular confirmation of exact old-to-new symbol and effective date.
- SHUKRA additionally has issuer ISIN anchor INE551C01044.
- VIRAT has no ISIN anchor accepted in this pass.
- Historical per-session ISIN continuity accepted: 0 (unchanged).
- Historical PIT active/eligible membership accepted: 0 (unchanged).
- Full-universe PIT decision ledger: NOT BUILT / BLOCKED.
- No aggregate 43-row acceptance count is increased: symbol-transition confirmation alone is not full identity/membership admission.
- No historical ISIN backfill, no changes to old-symbol panel rows, and no production mapping promotion.

## 5. Next actions
1. Locate date-aligned official NSE CM MII snapshots for 19-20 Nov 2026; verify exact SYMBOL+SERIES+ISIN and preserve status semantics.
2. For SHUKRA, verify SHUKRAMED + EQ + INE551C01044 in the 20-Nov MII payload. For VIRAT, obtain an official dated ISIN-bearing BRAHMVIRAT record.
3. Continue the other four unresolved rows and remaining candidate paths only from exact dated official evidence; do not repeat already retrieved circulars.
4. Do not run exact-session/PF07-PF12 tests or implement V2 without explicit test-only authorization. V11.4 remains BLOCKED until all PIT, identity, label, source-vintage and matured-sample gates pass.

## 6. Invariants
INR 0; official/free evidence only; no paid API, external contact, workflow dispatch, test execution, production integration or code change. No synthetic rows, fabricated timestamps, guessed mappings, forward-fill or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E and CORE-672 unchanged. UNKNOWN is neither PASS nor FAIL.
