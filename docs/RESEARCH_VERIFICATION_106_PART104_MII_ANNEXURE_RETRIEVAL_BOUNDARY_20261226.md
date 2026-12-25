# Research Verification 106 — Part-104: MII Annexure Retrieval Boundary & DelFlg Applicability Audit
Date: 2026-12-26 (Asia/Kolkata)
Base: Part-103 branch HEAD dc494e11fc7f5d74f2ed3301996ab50e6cfd920b
Branch: audit/part104-annexure-retrieval-boundary
Decision: PART104_55276_56654_ANNEXURES_NOT_RECOVERED__56654_SCOPE_NOT_SECURITY_MASTER__DELFLG_UNKNOWN__PIT_BLOCKED

## Objective
Continue the Part-94/Part-103 mandatory work without repeating PASS items: recover original NSE/MSD/55276 and NSE/MSD/56654 annexures or an NSE-issued CM MII Security Master ISO-tag catalogue; establish authoritative MII field definitions and permitted values for PrtdToTrad and DelFlg; keep PIT/ISIN acquisition separate and fail-closed.

## Preflight and reuse
- Re-read Part-103 report, QA and Continuity Acceptance Ledger from branch audit/part103-mii-iso-tag-evidence-retrieval. Exact read-back blob SHAs: report a950bb457945d1cabf3e557f707b3bf86cda1ff5; QA 18284e4aad6213c3f8eef1986af0a32b6f4177fa; ledger ec8ef68571df7ceabf84f319648f51b65e29f6c6.
- Reused Part-101 canonical raw file integrity 200/200 byte/hash/DATE1 PASS; Part-102 population and PrtdToTrad=2 boundary; Part-103 circular reference-chain audit. No repeat of raw-file hashes, DATE1 checks, PrtdToTrad=2 validation or prior library evidence.
- Library semantic search for 55276, 56654, MII Security Master ISO-tag catalogue and DelFlg surfaced the previously retained NSE/MSD/60315 PDF, legacy security.txt evidence boundary, 08/09-Nov MII comparison and Part-98 identity reconciliation. It did not surface original 55276/56654 attachment bytes or an MII Security Master field dictionary. Search hits are not substitutes for the missing annexures.
- Official circular archive search reconfirmed NSE/MSD/57416 references 54422, 55276 and 56654 and identifies the CM MII Security File compressed filename/path. It does not publish DelFlg code values.
- The TeamLease RegTech record for 55276 says the circular started ISO-tag headers for Instrument Master files, Trade files and specified Bhavcopy files and that a format/path table was attached. Its “View Document” link resolves to an inaccessible fileviewer route in the retrieval environment; the annexure bytes were not returned.
- The TeamLease RegTech record for 56654 says the May 09 2023 circular concerned ISO-tag file-format enhancements for Currency Derivatives and Capital Market (Equities) Trade, and states there was no change in the values/content then provided. Its “View Document” link also resolves to an inaccessible fileviewer route. This is not evidence of a CM MII Security Master DelFlg definition or permitted-value table.
- Official NSE/MSD/57416 confirms the circular reference chain and compressed MII file naming, but does not reproduce the 55276/56654 annexures or define DelFlg.
- No authorized member-extranet document package was present in the accessible Library evidence. No login, endpoint probing, external contact, or access-control bypass was attempted.

## Findings and acceptance matrix
| Check | Status | Evidence / boundary |
|---|---|---|
| Part-103 reference chain 54422 → 55276 → 56654 → 57416 | PASS (reused) | Circular references independently reconfirmed |
| 55276 original circular + annexure bytes | BLOCKED_NOT_RECOVERED | Public notice confirms attached format/path table; actual document attachment unavailable |
| 56654 original circular + annexure bytes | BLOCKED_NOT_RECOVERED | Public notice content visible; “View Document” attachment inaccessible |
| 56654 applicability to CM MII Security Master DelFlg | NOT_APPLICABLE / NOT_PROVEN | Available notice describes CD and CM Equity Trade enhancements, not CM Security Master field semantics |
| MII Security Master ISO-tag catalogue / DelFlg permitted values | UNKNOWN | No authoritative field dictionary/value table recovered |
| MII DelFlg = legacy security.txt Delete Flag | NOT_PROVEN; prohibited mapping | Legacy definition remains scoped to security.txt only |
| PrtdToTrad=2 | PASS (reused) | Official NSE/MSD/67344 interpretation from Part-102 |
| PrtdToTrad=0/1 full MII-specific semantics | UNKNOWN | No new authoritative MII field dictionary |
| Date-aligned NSE-listed-only MII PIT snapshots | BLOCKED | No newly acquired authorized dated raw MII payloads/receipts |
| Full-universe PIT membership and per-session ISIN continuity | BLOCKED / NOT_ACCEPTED | Accepted PIT rows remain 0 in Part-102/103 evidence; Part-98 18-Dec cross-source identity extract is not a 200-session MII PIT ledger |
| Matured H+1/H+3/H+5 | NOT_VALIDATED | Upstream PIT/source-vintage/identity gates unresolved; do not promote processed-panel diagnostics |
| Fixed rolling backtest | NOT_READY / BLOCKED | Do not run/admit until permission, raw source, PIT, ISIN, session and maturity gates pass |
| Final Acceptance | BLOCKED | Multiple mandatory gates unresolved |

## G0 authorization boundary
The current main-ledger Research Verification 108 Part-85/88/89 records G0 as BLOCKED_NOT_ESTABLISHED. Part-88 records the existing Part-23 draft as not submitted and requires user-confirmed applicant legal name, contact email, country, actual affiliation (or no affiliation), and explicit authorization to send to NSE. The user's instruction to continue research is not outbound-contact authorization. No email/form was sent and no NSE response exists. Accordingly, no MII data acquisition or member-extranet access is claimed or attempted.

## Impact / disposition
The annexure retrieval subtask is fully re-audited, but the required primary documents remain unavailable in the accessible sources. The correct result is a documented evidence boundary, not a semantic PASS. Keep raw DelFlg values uninterpreted; do not infer active/deleted/tradable status. Do not substitute the legacy security.txt Delete Flag or UDiFF Bhavcopy schema. PIT acquisition remains a separate hard gate and cannot be inferred from a one-day identity reconciliation.

## Next mandatory action
1. Obtain the original 55276 and 56654 attachment bytes from an authorized NSE circular archive or already-authorized member documentation; preserve original metadata, exact retrieval context and SHA-256.
2. Inspect only CM MII Security Master-specific field dictionary / ISO-tag table / permitted-value table. If no DelFlg code-value semantics are defined, keep UNKNOWN.
3. Independently resolve the G0 authorization gate before any NSE data acquisition: user-confirmed applicant details and explicit authorization are required for any outbound submission; an NSE reply must explicitly cover the intended data, purpose, retrieval, storage, retention, derived outputs, public sharing and cost.
4. After G0 and lawful source access pass, collect exact NSE-listed-only MII snapshots with date, variant, URL, retrieval/publication metadata, raw bytes and SHA-256; reconcile TckrSymb + SctySrs + ISIN by session before PIT acceptance.
5. Only after PIT/ISIN, original-source provenance, session-spine and maturity gates pass, resume fixed rolling backtest and matured H+1/H+3/H+5 evaluation. No 2%–20% stock pick is validated by this Part.

## Invariants
₹0; free official evidence only; no paid APIs, synthetic rows, guessed URLs/mappings, fabricated timestamps, forward-fill, date relabelling, look-ahead leakage, automated scraping, unauthorized access, workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
