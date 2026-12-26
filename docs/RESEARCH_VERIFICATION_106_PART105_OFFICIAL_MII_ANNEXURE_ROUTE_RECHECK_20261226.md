# Research Verification 106 — Part-105: Official MII Annexure Route Recheck & Acceptance Boundary
Date: 2026-12-26 (Asia/Kolkata)
Base branch: audit/part104-annexure-retrieval-boundary
Base HEAD: f4d27c25af95151e17a1b7da4822824dbf0ef3e1
Preflight ledger blob SHA-1: a866d8982786450b8cafb983fbe502df53c099e2
Decision: PART105_OFFICIAL_DAILY_MII_ROUTE_RECONFIRMED__55276_56654_ATTACHMENT_BYTES_NOT_RECOVERED__DELFLG_UNKNOWN__G0_PIT_BLOCKED

## Objective
Continue the highest-impact unfinished Part-97 chain without repeating completed PASS work. Recheck official NSE publication/format routes for the original 55276/56654 annexures or an NSE-issued CM MII Security Master field dictionary. Keep raw-data acquisition, G0 permission, PIT/ISIN, and performance validation as separate gates.

## Mandatory continuity preflight and reuse
- Re-read the Master Continuity Acceptance Ledger through Part-104 and the complete Part-104 report/QA.
- Reused Part-97 authoritative MII field-17 correction: PrtdToTrad=2 is BSE-exclusive and subject to the alternative trading venue invocation condition; PrtdToTrad=0/1 and MII DelFlg remain UNKNOWN.
- Reused Part-101 canonical session raw integrity: 200/200 byte/hash/DATE1 checks PASS; original NSE receipt/source-vintage remains UNKNOWN for 12 entries.
- Reused Part-102/103/104 evidence boundaries; did not repeat raw payload parsing, hashing, identity joins, or status distributions.

## New official-source route checks
1. Official NSE/MSD/60315 (19-Jan-2024), direct NSE archive copy:
   https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
   It confirms daily website dissemination from 05-Feb-2024 for the CM MII Security File, filename pattern NSE_CM_security_ddmmyyyy.csv.gz, display name "CM - MII - Security File (.gz)", and All Reports route https://www.nseindia.com/all-reports. It does not contain the ISO-tag field dictionary or DelFlg permitted-value table.
2. Official NSE/MSD/57416 (04-Jul-2023):
   https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
   It references 54422, 55276 and 56654, confirms compressed MII filename NSE_CM_security_ddmmyyyy.csv.gz and member path /common/ntneat. It does not reproduce the missing annexures or define DelFlg.
3. Official NSE Forms & Formats page:
   https://betanseapi.nseindia.com/static/resources/forms-formats-members
   The indexed page (updated 18-Dec-2026) exposes UDiFF guidance/catalogue versions and ISO-tagged UDiFF Trade/Bhavcopy formats and sample files. These are not evidence of a CM MII Security Master DelFlg codebook and are not substituted.
4. Exact official archive URL attempts:
   https://nsearchives.nseindia.com/content/circulars/MSD55276.pdf
   https://nsearchives.nseindia.com/content/circulars/MSD56654.pdf
   Both direct open attempts returned an inaccessible/internal retrieval result in this environment. This is NOT a 404, NOT proof of non-existence, and yielded no original file bytes. No SHA-256 can truthfully be reported for either missing attachment.
5. NSE/MSD/56654 remains scoped by its public notice to Currency Derivatives and Capital Market (Equities) Trade ISO-tag enhancements; it is not established as the CM MII Security Master DelFlg definition. The notice's statement of no change in then-current values/content is not a permitted-values table.

## Acceptance matrix
| Gate | Result | Boundary |
|---|---|---|
| Part-97 PrtdToTrad=2 correction | PASS_REUSED | BSE-exclusive; venue invocation condition |
| Official daily CM MII publication route | PASS | NSE/MSD/60315 identifies website path, filename pattern and display name |
| Compressed MII filename/member path | PASS_REUSED | NSE/MSD/57416 |
| 55276 original annexure bytes | BLOCKED_NOT_RECOVERED | Direct official URL inaccessible in retrieval environment; no bytes |
| 56654 original annexure bytes | BLOCKED_NOT_RECOVERED | Direct official URL inaccessible in retrieval environment; no bytes |
| NSE-issued CM MII Security Master ISO-tag field dictionary | UNKNOWN | No matching dictionary/value table surfaced |
| MII DelFlg N/Y semantics | UNKNOWN | No MII-specific authoritative permitted-value definition |
| PrtdToTrad 0/1 semantics | UNKNOWN | No additional MII-specific definition |
| G0 project-specific NSE permission | BLOCKED_NOT_ESTABLISHED | Applicant details and explicit outbound-send authorization absent |
| Date-aligned NSE-listed-only MII raw snapshots/receipts | BLOCKED | No authorized new payload/receipt acquired |
| Full PIT Decision Ledger / accepted PIT rows | BLOCKED / 0 accepted | Exact date + TckrSymb + SctySrs + ISIN reconciliation not admitted |
| Historical per-session ISIN continuity | NOT_ESTABLISHED | No full date-aligned MII evidence |
| Matured H+1/H+3/H+5 | NOT_VALIDATED | Upstream provenance/PIT/ISIN gates unresolved |
| Fixed Rolling Backtest | NOT_READY / BLOCKED | Must not run/admit before upstream gates pass |
| 2%-20% stock-capture / Best-3 claims | NOT_VALIDATED | No stock recommendations promoted |
| Final Acceptance | BLOCKED | Mandatory gates remain open |

## G0 and permission boundary
Part-104 records G0 as BLOCKED_NOT_ESTABLISHED. No user-confirmed applicant details and explicit authorization to send an NSE request were present in this work. Research-continuation wording is not authorization to contact NSE. No email/form was sent, no NSE contact made, no login/member-extranet access attempted, and no data acquisition was attempted.

## Result / next action
This bounded official-route recheck is complete. It improves provenance clarity but does not recover the original attachments or resolve field semantics. The correct acceptance is BLOCKED/UNKNOWN, not PASS.
- For documentary closure: user must upload the original 55276/56654 annexure PDF/ZIP or an already-authorized NSE member document package.
- For an outbound permission request: obtain the applicant legal name, contact email, country, actual affiliation (or no affiliation), and explicit send authorization first. Do not send without all required details and approval.
- After permission and a lawful zero-cost route are established, acquire exact NSE-listed-only dated MII payloads with exact report label, URL, receipt, retrieval/publication metadata, raw bytes and SHA-256; reconcile date + TckrSymb + SctySrs + ISIN in a full row-level PIT Decision Ledger.
- Only after PIT, source-vintage, session, identity and maturity gates pass may fixed rolling backtest and matured H+1/H+3/H+5 be accepted.

## Invariants
INR 0; official/free evidence only; no paid APIs, third-party mirror promotion, synthetic rows, guessed URLs/mappings, fabricated timestamps, forward-fill, date relabelling, look-ahead, automated scraping, unauthorized access, workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A-E, IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
