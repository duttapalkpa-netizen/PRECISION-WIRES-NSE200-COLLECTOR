# Research Verification 108 — Part-89 NSE Permission Response Adjudication Matrix and Inventory Scope Guard
**Date:** 25-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Branch:** `research/part89-nse-permission-response-adjudication-matrix-20261225`  
**Decision:** `PART89_OFFLINE_ADJUDICATION_MATRIX_READY__G0_BLOCKED__INVENTORY_SCOPE_RECONCILIATION_REQUIRED`

## 1. Mandatory continuity preflight and source read-back
- Re-read main Master Continuity Ledger; pre-Part-89 blob SHA-1: `36c291594c4cbc1fa44bc820125f6915cf9ef02a`.
- Read the exact Part-23 clarification package (blob `3ea0d8292fcfabe7acf381507074a74f5bfa7e55`), Part-85 G0 permission audit (blob `6e5e2a7382c030c5cb808ef1d2d2c6e82c32c1b4`) and Part-88 submission-readiness audit (blob `987bdc756a65caee02d5bcdfc94606549cb41191`).
- No earlier PASS task was repeated; this part creates a new offline adjudication control and identifies an evidence-scope ambiguity.

## 2. Permission response adjudication matrix
A future NSE response must be evaluated independently against every row below. A generic acknowledgement, public download URL, automated receipt, or "research" wording is not blanket permission.

| Gate | Evidence required in issuer-authenticated response / agreement | Fail-closed result if absent, ambiguous or narrower than project need |
|---|---|---|
| Issuer authenticity | NSE-controlled sender/domain or independently verified official agreement/contact; preserve original message headers and attachments | UNKNOWN; G0 BLOCKED |
| Applicant eligibility | Explicit eligibility for the actual applicant category; no invented institutional status | BLOCKED |
| Intended purpose | Explicit coverage of individual, trading-oriented stock-momentum research and possible personal stock-selection use | BLOCKED |
| Simulation/backtesting | Explicit permission for historical simulation and strategy backtesting | BLOCKED |
| Dataset identity | Exact report names (e.g. relevant CM bhavcopy / MII security files), segment, fields and file variants | Dataset-specific BLOCKED |
| Date range / vintage | Explicit date coverage and treatment of historical revisions/publication vintage | Dataset/date-specific BLOCKED |
| Retrieval mode | Manual versus automated access; rate limits, credentials, endpoints and permitted schedule | Retrieval-mode-specific BLOCKED |
| Storage / retention | Raw-file retention, local/private storage, retention period, deletion obligations | BLOCKED |
| Derived outputs | Permission and limits for hashes, aggregate metrics, labels and derived research artifacts | BLOCKED |
| Public GitHub / redistribution | Explicit permission for raw bytes and/or derived outputs separately; absent permission means no raw public storage | Public raw-data storage BLOCKED |
| Cost / waiver | Explicit ₹0 confirmation or written waiver for this applicant, datasets, period and use | UNKNOWN; ₹0 claim NOT_ESTABLISHED |
| Agreement / NDA / reporting | Executed agreement, NDA, reporting, audit and compliance conditions, if required | BLOCKED |
| Effective date / expiry | Approval effective date, expiry, revocation and change-control terms | BLOCKED |
| Scope conflicts | No contradiction between email, attached terms, web terms and agreement; stricter applicable condition controls pending clarification | BLOCKED |

**Decision rule:** G0 can become PASS only when issuer authenticity, applicant eligibility, intended purpose, simulation/backtesting, required dataset/date scope, retrieval mode, storage/retention, derived outputs, applicable public-sharing restrictions, cost, agreement obligations and validity are all explicitly resolved for the planned use. A field may be N/A only when NSE explicitly confirms it is not applicable. A response authorizing only download does not authorize simulation; authorization for one dataset does not authorize another; permission for private use does not authorize public GitHub publication. If any mandatory row is UNKNOWN, G0 remains BLOCKED_NOT_ESTABLISHED.

## 3. Cross-inventory scope guard — do not merge unlike denominators
Source read-back reveals two separate coverage statements:
- Part-23 critical path says the broader canonical NSE raw-session inventory is 198/200, with exact originals missing on 2026-02-01 and 2026-11-08.
- Part-86 reports the 200-session **MII security-file** spine as 52 archive-member dates + 3 prior-direct dates + 145 missing dates = 200. In that MII register, 2026-11-08 is recorded as a prior-direct MII date; 2026-02-01 is not in the stated 145 missing MII dates.
These are not automatically contradictory: they may refer to different raw artifact families (general daily raw session package versus MII security file). But the repository excerpts do not provide a shared artifact-family key or row-level join proving that. Therefore:
- Keep the two inventories separate.
- Do not use 198/200 as MII coverage or 55/200 as all-raw-session coverage.
- Do not infer that an MII file proves the full day's raw NSE package exists.
- Before final acceptance, add an artifact-family × trading-date crosswalk with exact expected filename, source route, byte-level SHA-256, receipt/publication vintage and independent verification status. Resolve 2026-02-01 and 2026-11-08 separately for each artifact family.
- Until that crosswalk is evidenced, global raw-session completeness is UNKNOWN; MII coverage arithmetic remains PASS only within Part-86's stated MII inventory.

## 4. Frozen downstream gate sequence
1. User confirms actual applicant identity/contact/country/affiliation and separately authorizes sending the exact Part-23 draft.
2. Submit only after authorization; preserve sent MIME, headers, attachments, timestamp and delivery/acknowledgement evidence.
3. Verify issuer authenticity and complete the matrix above against the actual response and terms. If unresolved, G0 stays BLOCKED.
4. Only after G0 PASS, acquire only expressly permitted official originals; preserve original bytes, exact filename, source URL/route, download receipt, publication vintage, byte count, SHA-256, DATE1, schema, duplicate keys and gzip/ZIP integrity as applicable.
5. Reconcile each session's PIT universe and `SYMBOL + SERIES + ISIN` continuity from official contemporaneous sources; no current-universe substitution or guessed crosswalk.
6. Only after source, PIT and identity gates PASS, run the frozen fixed rolling backtest. Require exact next-session entry, intraday target, 3% stop, horizon-close no-target exit; full-maturity censoring; independent reconciliation; no look-ahead.
7. Report matured H+1/H+3/H+5 target-wise sample, TP/FP/FN, precision/recall, baseline, confidence/limitations. H+3 state remains UNKNOWN unless each state has at least 50 fully matured observations. Do not publish prospective stock picks until validated.
8. Keep V11.4, V11.3 cost-aware replay and GCR separate. No production promotion.

## 5. Current statuses (no promotion)
| Item | Status |
|---|---|
| Part-89 offline adjudication matrix | PASS (document control prepared) |
| Applicant details / explicit send authorization | NOT_PROVIDED / NOT_GRANTED |
| NSE request / written response | NOT_SUBMITTED / NOT_PRESENT |
| G0 | BLOCKED_NOT_ESTABLISHED |
| MII 200-session arithmetic (Part-86 inventory only) | PASS: 55 recorded-covered + 145 missing |
| 52 archive-member variant receipts | UNKNOWN |
| Broader raw-session inventory alignment | UNKNOWN — artifact-family crosswalk absent |
| Official raw source acceptance / SHA-256 completeness | BLOCKED |
| PIT membership / session-wise ISIN continuity | BLOCKED |
| Matured H+1/H+3/H+5 fixed rolling backtest | NOT_VALIDATED |
| 2%–20% stock capture / named picks | NOT_VALIDATED |

## 6. No-go and invariants
No external email/form, NSE login/download/endpoint probe, raw MII processing, simulation, backtest, workflow dispatch, production change, merge or spend. ₹0. No synthetic data, guessed mappings, proxy substitution, fabricated timestamps, forward-fill, look-ahead or third-party mirrors. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.

**Scope completed:** Offline response-adjudication control and raw-inventory scope guard. This does not grant permission, accept raw data, validate PIT/ISIN, or validate performance.
