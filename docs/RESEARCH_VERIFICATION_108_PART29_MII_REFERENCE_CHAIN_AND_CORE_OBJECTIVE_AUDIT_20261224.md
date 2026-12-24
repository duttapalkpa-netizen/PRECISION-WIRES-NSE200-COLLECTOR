# Research Verification 108 — Part-29: MII Primary-Document Retrieval Closure & Core-Objective Critical-Path Audit
Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Preflight Master Continuity Ledger blob SHA-1: 2b17fdc643f8ec1f6d05843fd7fc15cea5be2398
Preflight main commit: 6bf47a1ab3c570f4f6257b1fc0d91f1d8b2842ee
Decision: PART29_PUBLIC_REFERENCE_CHAIN_RECONFIRMED__ORIGINAL_55276_56654_ANNEXURES_STILL_UNAVAILABLE__CORE_VALIDATION_BLOCKED_BY_G0_PIT_AND_RAW_SESSION_GAPS

## 1. Mandatory preflight / no-repeat
- Re-fetched the main Master Continuity Ledger and re-read Part-28 report/QA before work.
- Reused Part-23 permission matrix, Part-26 MII/PIT identity boundary, Part-27 ISO-tag audit, Part-28 public-document retrieval result, and January Week-2 fixed-window gate.
- Did not repeat legacy 18-symbol reconciliation, 20-Nov identity anchor join, 2,958/43 join counts, prior raw-file hash checks, or any previously accepted UDiFF tests.
- Part-28 had already inspected NSE public circular and Forms & Formats routes. Part-29 narrowed the next step to exact reference-chain corroboration and the core-objective dependency gate; no broad Library search was repeated.

## 2. New public-document evidence
1. NSE-authored Capital Market Consolidated Circular NSE/CMTR/57270 (26-Jun-2023), hosted as a reproduction by Ricago:
   https://www.ricago.com/assets/front/base/file/file_management/449.pdf
   - Its Part-A circular index lists “Standardisation of file formats for MII-Member Interface with ISO Tags”, NSE/MSD/55276, dated 17-Jan-2023 (PDF page 3 / extracted lines 97–102).
   - This independently corroborates the circular's title/reference/date, but the consolidated index does not reproduce the missing 55276 technical annexure or its 120-column MII Security Master schema.
2. Official NSE/MSD/57416 (04-Jul-2023), official NSE archive:
   https://archives.nseindia.com/content/circulars/MSD57416.pdf
   - Explicitly references NSE/MSD/54422 (14-Nov-2022), NSE/MSD/55276 (17-Jan-2023) and NSE/MSD/56654 (09-May-2023).
   - Confirms MII file packaging/nomenclature, including the CM MII Security File compressed name. It does not reproduce the full 55276/56654 annexures.
3. NSE/MSD/56654 (09-May-2023):
   - Official reference-chain presence/date is corroborated by NSE/MSD/57416.
   - A secondary legal-update summary says the circular proposed MII format enhancements and stated that current values/content would not change. This is secondary-only corroboration, not accepted as the original annexure or as a field-level specification.
   - Its linked “View Document” route required an inaccessible viewer in the available retrieval path; no primary PDF/annexure was inspected.
4. NSE/MSD/55276:
   - Title/date/reference corroborated by the NSE-authored consolidated circular index and official NSE/MSD/57416.
   - Secondary newsletter summary states that ISO-tag headers were disseminated for Instrument Master files, all-segment Trade files, and CM/Commodity Bhavcopy, and that a table of file formats/extranet paths was attached. This remains secondary-only for technical details.
   - Original primary annexure not inspected.
5. Later NSE UDiFF Forms & Formats material remains a distinct format family; it is not substituted for legacy MII Security Master documentation.

## 3. Exact retrieval outcome
- Tested the known public archive filename locations on the alternate official NSE archive host for MSD55276.pdf and MSD56654.pdf. Both returned inaccessible responses in the web retrieval layer.
- These failures are retrieval-layer outcomes only; they do not establish a 404, document deletion, or non-existence.
- No member-extranet, authentication bypass, API/endpoint enumeration, scraping, or market-data download was attempted.
- No third-party summary was treated as an official field dictionary.

## 4. What is now confirmed vs unresolved
| Requirement | Part-29 evidence | Status |
|---|---|---|
| MSD/55276 title and date | NSE-authored consolidated circular index + official MSD/57416 reference | CONFIRMED_REFERENCE_ONLY |
| MSD/56654 date/reference | Official MSD/57416 reference | CONFIRMED_REFERENCE_ONLY |
| MSD/55276 full primary circular/annexure | Not inspected | NOT_RETRIEVED |
| MSD/56654 full primary circular/annexure | Not inspected | NOT_RETRIEVED |
| Full 120-column MII Security Master schema | No primary annexure | UNKNOWN / NOT_BUILT |
| Ordinal-to-ISO-tag map | Not established | UNKNOWN |
| Datatype/width/nullability/allowed values | Not established | UNKNOWN |
| Effective date / version transition | Not established | UNKNOWN |
| Generic PrtdToTrad / MII DelFlg semantics | Not established | UNKNOWN |
| PIT accepted rows | 0 | BLOCKED |
| Historical per-session ISIN continuity accepted | 0 | BLOCKED |
| Project-specific NSE permission G0 | Not established | BLOCKED_NOT_ESTABLISHED |

## 5. Core research objective — hard dependency audit
Objective remains: source-backed NSE stocks with potential +2% to +20% movement over 1–5 trading sessions. Part-29 does not claim that objective is empirically achieved.

The controlling acceptance dependencies are:
1. G0: written, project-specific NSE data-use permission covering intended trading-oriented research, access mode, storage/retention and internal simulation/backtesting. Current status BLOCKED_NOT_ESTABLISHED.
2. Raw session provenance: exact original official session files, source URL/receipt/publication vintage, byte count, SHA-256, embedded DATE1, schema and duplicate-key reconciliation. The canonical Feb–Nov archive is 198/200, but this does not fill January 2026 Week-2 0/30 raw-file evidence.
3. PIT identity: date-aligned CM MII membership and exact SYMBOL+SERIES+ISIN continuity. Existing 20-Nov-2026 snapshot is a single-date anchor (2,958 matched / 43 unmatched in the historical symbol-series panel), not a historical daily membership series. PIT accepted rows remain 0.
4. Session spine and maturity: exchange-wide ordered sessions and exact H+1/H+3/H+5 outcomes per eligible symbol; censored/missing labels remain UNKNOWN. H+3 state calibration requires at least 50 fully matured observations per State.
5. Evaluation: only after gates 1–4 pass, run frozen research-only protocol (next_open entry, intraday_high target, 3% stop, horizon_close no-target exit), independently reconcile target-wise precision/recall/false positives/misses/sample sizes, and keep V11.3 replay, V11.4 selector and GCR separate.

### January 2026 Week-2 frozen window
- Existing Part-2 frozen interpretation: target cutoffs 05–09 Jan 2026; 20-session warm-up 05-Dec-2025 to 02-Jan-2026; forward maturity through 16-Jan-2026; total required raw sessions 30.
- Existing acceptance: raw files 0/30 evidenced in that workstream; source receipts, byte/hash, DATE1/schema/duplicate QA not run; PIT/ISIN not established; matured H+1/H+3/H+5 labels not run; fixed rolling backtest BLOCKED / NOT RUN.
- This status is reused, not recomputed. No February–November data, merged workbook, current master, or proxy is substituted.

## 6. Permission-independent work that remains admissible
- Preserve and reconcile existing manifests, source receipts, hashes and reports already retained; do not repeat broad searches absent a newly surfaced exact artifact identity.
- Perform read-only static audits of code, report arithmetic, schema contracts and documentation, without running NSE-dependent simulation or processing restricted payloads.
- Continue official public circular/document retrieval only when a direct public index entry or exact artifact identifier becomes available.
- Maintain engine separation, source-vintage rules, immutable lessons, and exact PASS/FAIL/BLOCKED/UNKNOWN/NOT_DONE states.
- Do not initiate external NSE contact or application: Part-23 request remains NOT SUBMITTED and no new approval was provided in this task.

## 7. 31-Dec-2026 feasibility decision
Under the currently evidenced conditions, a fully validated 2%–20% stock-capture research result by 31-Dec-2026 is NOT currently achievable without resolving G0 and obtaining admissible raw/PIT/maturity evidence. A documentation milestone can be completed; the empirical research objective cannot honestly be marked PASS merely to meet the date.
- If G0 remains blocked: NSE-dependent raw acquisition/processing and simulation/backtest remain BLOCKED.
- If G0 changes only after written evidence: independently assess exact scope first; do not assume it authorizes every dataset, automated access, public GitHub storage, or backtesting.
- If any raw/PIT/maturity gate is still UNKNOWN on 31-Dec: final report must say PARTIAL / BLOCKED / NOT VALIDATED, not 100% complete.

## 8. Actions not performed / invariants
No NSE email/application, external contact, data download, raw MII processing, endpoint probing/enumeration, member-extranet access, scraping, simulation/backtest, workflow dispatch, production modification or spend. ₹0.
No paid API, synthetic data, guessed mapping, fabricated timestamp, forward-fill, date substitution, look-ahead or proxy promotion.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.

Final decision: Part-29 completed the bounded reference-chain and critical-path audit. It did not retrieve either missing original annexure and did not satisfy the empirical stock-capture objective. The core validation remains BLOCKED by G0, PIT identity and raw-session/maturity evidence; no unsupported performance claim is made.
