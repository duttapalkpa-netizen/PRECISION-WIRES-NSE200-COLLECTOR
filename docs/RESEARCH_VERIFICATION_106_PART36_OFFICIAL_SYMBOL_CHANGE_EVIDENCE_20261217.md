# PRECISION-WIRES Research Verification 106 — Part-36
Date: 17-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight
- Read current GitHub Master Continuity Ledger and Part-35 GitHub report.
- Read Part-35 Library folder; confirmed report, candidate CSV, QA, SHA-256 manifest and ZIP bundle exist.
- Reused Part-35's 43-row candidate audit and its 37 proposed rename paths; did not rebuild the 200-session panel, repeat Part-34's 2,958 matched identity checks, or replay source archives.
- Preserved the six unresolved records and all UNKNOWN states.

## 2. Bounded official-source evidence recovery
- NSE's official "Securities available for Trading" page explicitly lists a downloadable "Changes in Symbols (.csv)" file (62 KB). The page is an authoritative discovery point, but the CSV bytes, retrieval receipt and SHA-256 were not obtained in this part; therefore no bulk CSV-based acceptance is claimed.
- Direct official NSE listing circular / approval evidence found for 4 of the 37 candidate rename paths:
  1. ABCOTS -> ABCIND; NSE approval notice quotes NSE/LIST/420; notice 27-Oct-2026; effective 02-Nov-2026.
  2. AKZOINDIA -> JSWDULUX; NSE/CML/73652, Circular Ref 0592/2026; dated 08-Apr-2026; effective 15-Apr-2026.
  3. ARISINFRA -> ARIS; NSE/CML/72592, Circular Ref 0166/2026; dated 03-Feb-2026; effective 09-Feb-2026.
  4. LTIM -> LTM; NSE/CML/72948, Circular Ref 0300/2026; dated 23-Feb-2026; effective 27-Feb-2026.
- One additional corroborative source found: NSE Clearing circular NCL/CMPT/72587 (02-Feb-2026) states INFIBEAM -> CCAVENUE for SLB effective 03-Feb-2026 and explicitly references NSE listing circular NSE/CML/72519 dated 29-Jan-2026. The primary listing circular itself was not retrieved in this pass; keep this one corroborative-only.
- Thus 4/37 candidate paths have direct NSE listing/approval evidence retrieved; 1/37 has official NSE Clearing corroboration with the primary NSE listing circular cited but not retrieved; 32/37 remain without a retrieved official source in this bounded search. The other 6/43 records remain the prior unresolved/unknown set.

## 3. Acceptance boundaries
- The four direct-source records are SOURCE_LEVEL_PASS only. Their Part-35 current-symbol ISIN anchors are retained in the evidence CSV, but the old-symbol daily rows do not contain per-session ISIN. Historical old-to-new identity continuity is therefore NOT YET ACCEPTED.
- The INFIBEAM record is corroborative-only, not a direct primary listing-circular pass.
- No symbol mapping is promoted into the canonical production universe. No ISIN is backfilled onto historical rows.
- Active/eligible membership remains UNKNOWN/BLOCKED; a symbol-change circular does not establish date-specific membership eligibility.
- No production code, selector, ranking, CORE-672, Engines A-E, workflow, or acquisition changed.

## 4. Evidence output
- Evidence CSV: PRECISION_WIRES_PART36_OFFICIAL_SYMBOL_CHANGE_EVIDENCE_20261217.csv
- The CSV records source type, reference, issue/effective dates, official URL, current-symbol ISIN anchor from Part-35, and the remaining acceptance condition.
- Official NSE source discovery page: https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading
- Source page states "Changes in Symbols (.csv)" (62 KB), but the downloadable file itself was not captured or hashed in Part-36.

## Decision
`PART36_OFFICIAL_SYMBOL_EVIDENCE_RECOVERED__4_DIRECT_NSE_SOURCES__1_NCL_CORROBORATION__32_CANDIDATES_UNVERIFIED__HISTORICAL_IDENTITY_AND_ACTIVE_MEMBERSHIP_STILL_BLOCKED`

₹0 spend; free official sources only. No synthetic rows, fabricated timestamps, guessed mappings, unsupported source promotion, or production changes.
