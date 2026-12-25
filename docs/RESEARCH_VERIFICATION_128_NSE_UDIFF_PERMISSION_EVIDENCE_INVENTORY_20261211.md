# Research Verification 128 — NSE UDiFF Permission-Evidence Inventory Gate (11-Dec-2026)

## Scope
- Continue strictly from the Master Continuity Ledger through RV127 and its final validator correction.
- Bounded task: inspect the Library for already-existing documentary evidence of NSE institutional eligibility, written approval, automated collection consent, raw-file retention rights, or an authorized browser/download session.
- No external contact, new download, endpoint probing, workflow dispatch, raw-data acquisition, or production change.

## Method and findings
- Queried the Library for:
  1. NSE written permission / institutional eligibility / automated collection consent / retention agreement;
  2. NSE Data for Research application approval / NDA / access permission;
  3. authorized browser-session evidence for NSE Bhavcopy/UDiFF.
- Search returned the UDiFF format workbook and unrelated historical NSE schema/research artifacts. No permission letter, approval, NDA, retention authorization, or authorized-session receipt was surfaced by these searches.
- The UDiFF workbook is a technical format/nomenclature document. It documents BhavCopy filename conventions, segments and the NSE All Reports page; it does not establish this project's institutional eligibility, written automated-collection consent, or raw-file retention permission.
- This is a bounded search result, not proof that no such document exists anywhere in the Library or outside it.

## Decision
- Existing UDiFF sample validation (RV127): retain PASS as recorded.
- Permission evidence located in searched Library results: NOT_FOUND / NOT_VERIFIED.
- Institutional eligibility: UNKNOWN.
- Written permission for automated/systematic collection: NOT_GRANTED / UNKNOWN.
- Raw-file retention/redistribution permission: UNKNOWN.
- Exact date-specific 12-session request contract: NOT_STARTED; do not infer from format nomenclature.
- 12 missing-session raw files: NOT_ACQUIRED.
- Canonical 200-distinct-session panel: BLOCKED.
- No permission is inferred from public report visibility or possession of the format workbook/sample.

## Next gate / required evidence
Before any automated or bulk acquisition, the user must provide an existing written NSE approval/permission document or an already-authorized session/receipt that establishes the applicable scope and retention boundary. Alternatively, the user may explicitly authorize external contact with NSE; no contact is made by this report. Once evidence is available, review its scope and expiry, then define only the 12-date request contract and a dedicated <=10-minute research-only acquisition job. Do not dispatch the existing broad collector.

## Invariants
- ₹0; no paid API or subscription.
- No third-party mirror, scraping, undocumented endpoint probing, or synthetic market rows.
- No forward-fill, guessed mapping, fabricated timestamps, or look-ahead.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 and GCR remain unchanged.
- UNKNOWN remains neither PASS nor FAIL.
