# Research Verification 108 — Part-28: Primary Circular Retrieval & MII Schema Evidence Boundary
Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Preflight ledger blob SHA-1: be384b2240159d141345d1b1894ca8ee98ab6f4e
Preflight main commit: 2434d2f417d7a195a5be6029a088354dfb19a4fa
Decision: PART28_PRIMARY_55276_56654_ANNEXURES_NOT_RETRIEVED__OFFICIAL_CHAIN_AND_SCOPE_RECONFIRMED__SCHEMA_AND_PIT_GATES_REMAIN_BLOCKED

## 1. Mandatory continuity preflight and no-repeat
- Re-fetched the current main Master Continuity Ledger and re-read the complete Part-27 report and QA before starting Part-28.
- Reused Part-27's official circular-chain evidence, Part-24/26 dissemination and identity evidence, and prior no-repeat controls.
- Did not repeat the 18-symbol reconciliation, 20-Nov-2026 identity anchor join, 2,958 matched / 43 unmatched result, or any historical MII snapshot processing.

## 2. Part-28 scope
A narrowly bounded public-document retrieval audit for the original NSE/MSD/55276 (17-Jan-2023) and NSE/MSD/56654 (09-May-2023) circulars and annexures, using public NSE pages and official archive document locations only. No member extranet, private/member route, endpoint enumeration, automated scraping, NSE contact, or market-data download was attempted.

## 3. Evidence retrieved / reconfirmed
1. Official NSE/MSD/54422 (14-Nov-2022), primary PDF:
   https://nsearchives.nseindia.com/content/circulars/MSD54422.pdf
   - Confirms initial standardisation of MII-Member Interface file formats.
   - States ISO tags for new files would be published separately, and header-tag enhancement was under development.
   - Requires market participants to prepare for standardised formats; old/new file coexistence was described through 31-Mar-2023.
   - This is a predecessor circular, not the missing 55276/56654 annexure.
2. Official NSE/MSD/57416 (04-Jul-2023), primary PDF:
   https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
   - Explicitly cites 54422, 55276 (17-Jan-2023) and 56654 (09-May-2023) as the ISO-tag standardisation chain.
   - Confirms compressed MII file dissemination nomenclature; it does not reproduce the complete 55276/56654 field annexures.
3. Official NSE/MSD/60315 (19-Jan-2024), primary PDF:
   https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
   - Confirms daily website dissemination of CM MII Security File via All Reports effective 05-Feb-2024.
4. Official NSE Forms & Formats page:
   https://www.nseindia.in/static/resources/forms-formats-members
   - Provides public UDiFF guidance/catalogue and UDiFF Trade/Bhavcopy formats with ISO tags.
   - These are later UDiFF files, not the missing MII Security Master annexures. They are not used as substitutes.
5. Official NSE circulars page:
   https://www.nseindia.in/resources/exchange-communication-circulars
   - Public circular index route was inspected, but the page content available in this retrieval did not expose a directly inspectable original 55276/56654 annexure.

## 4. Retrieval outcome for the two target circulars
- NSE/MSD/55276: date and title/reference chain corroborated, but original NSE-hosted PDF/annexure was not retrieved in inspectable form in this audit.
- NSE/MSD/56654: date and title/reference chain corroborated, but original NSE-hosted PDF/annexure was not retrieved in inspectable form in this audit.
- Direct public archive document locations matching the official circular-number filename pattern were attempted through the browser retrieval layer but returned inaccessible responses. This is a retrieval limitation, not proof that the documents do not exist.
- Secondary legal-update summaries were not promoted to primary evidence and were not used to build field definitions.

## 5. Schema / PIT acceptance boundary
| Item | Part-28 result | Status |
|---|---|---|
| 54422 predecessor context | Primary circular inspected | CONFIRMED |
| 55276 circular identity/date | Referenced by official NSE circular chain | CONFIRMED_REFERENCE_ONLY |
| 55276 original annexure | Not retrieved in inspectable primary form | NOT_RETRIEVED |
| 56654 circular identity/date | Referenced by official NSE circular chain | CONFIRMED_REFERENCE_ONLY |
| 56654 original annexure | Not retrieved in inspectable primary form | NOT_RETRIEVED |
| Complete 120-column MII schema | No complete primary annexure | UNKNOWN / NOT_BUILT |
| Ordinal-to-ISO-tag mapping | Not established | UNKNOWN |
| Datatype, width, nullability, allowed values | Not established | UNKNOWN |
| Effective-date/version transition matrix | Not established | UNKNOWN |
| Generic PrtdToTrad semantics | Not established | UNKNOWN |
| MII DelFlg semantics | Not established | UNKNOWN |
| PIT accepted rows | 0 | BLOCKED |
| Historical per-session ISIN continuity accepted | 0 | BLOCKED |
| Project-specific NSE permission G0 | Not established | BLOCKED_NOT_ESTABLISHED |

## 6. Why later UDiFF material is not a valid replacement
The NSE Forms & Formats page publishes later UDiFF guidance, catalogues and Trade/Bhavcopy format files. These are distinct artefacts and do not, without an explicit official mapping, prove the older MII Security Master 120-column field ordinals, tags, datatypes, null handling, allowed values or effective dates. No cross-version schema inference is made.

## 7. Operational guardrails / actions not performed
- No NSE email/application or external contact.
- No NSE market-data download, raw MII acquisition or processing.
- No endpoint probing, member-extranet access, scraping, or automated collection.
- No simulation, backtest, workflow dispatch, or production modification.
- Spend INR 0.
- No synthetic data, guessed mapping, fabricated timestamps, forward-fill, date substitution, or look-ahead leakage.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.

## 8. Next admissible action
Continue only through an official public NSE index/document route if a directly inspectable 55276/56654 original PDF or annexure becomes available. Once retrieved, produce a page-cited dictionary containing exact column ordinal, ISO tag, field description, datatype/length, allowed values, null handling, effective date and applicable file variant. Until then retain UNKNOWN/NOT_BUILT. Any raw MII acquisition/processing remains prohibited absent independently established project-specific written permission and separate user authorisation. PIT admission and Fixed Rolling Backtest remain blocked pending permission, date-aligned coverage, field semantics, identity continuity and matured-label gates.

Final decision: Part-28 completed the bounded official-public-source retrieval audit and clarified that later UDiFF materials cannot fill the missing legacy MII schema. It did not complete the MII field dictionary or PIT gate; no unsupported PASS is claimed.
