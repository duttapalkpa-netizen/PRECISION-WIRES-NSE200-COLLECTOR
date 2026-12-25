# PRECISION-WIRES V11.3 — Research Verification 108, Part-2
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — live official MII publication-route and receipt-provenance gate

Decision: PART2_LIVE_ALL_REPORTS_DUAL_MII_LABELS_CONFIRMED__STATIC_CAPTURE_DOES_NOT_EXPOSE_DATE_SELECTED_DOWNLOAD_RECEIPTS__PART91_POPULATION_BINDING_UNKNOWN__PIT_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched default-branch Master Continuity Acceptance Ledger: blob SHA 762f9a4d286d799ad4e780846502f5b71a252ac2.
- Re-read the Part-1 report and QA at commit 47c7b33a58da7d19bf91f58fa1ede20df349d05d (report blob bf6ea1caba8e9e206b24d0da2506133f34c2bba8; QA blob ad7d7ff68b3cc60116b6834ebcb2876517bc7edb).
- Reused Part-91 four-payload gzip/schema/composite-key PASS, Part-97 MII PrtdToTrad=2 correction, Part-98 dual-label boundary and Part-100 Annexure-10 index audit. No payload parsing, rehashing, joins, distributions, Engine A–E or CORE-672 work repeated.

## 2. New live official-page inspection
- Opened official NSE All Reports page: https://www.nseindia.com/all-reports (page resolves to nseindia.in in the browser capture).
- Current readable page representation explicitly lists:
  1. "CM - MII - Security File (.gz) (NSE Listed securities)"
  2. "CM - MII - Security File (.gz) (NSE Listed and BSE Exclusive securities)"
- These are separate report selectors, not a single interchangeable population. This corroborates the two-label boundary already established in MSD/67344 and Part-98.
- The captured page text exposes date inputs and report selectors but does not expose the generated per-row download href, response status/headers, downloaded bytes, or a retained per-file receipt. The browser's text representation cannot operate the date selector/download control. This is a capture/tool limitation only; it is not proof that NSE's interactive page cannot download the reports.
- No direct URL was constructed from the shared basename. No download or receipt is claimed.

## 3. Library exact-name/title search delta
Searched Library title scope for:
- NSE_CM_security_19112026.csv.gz
- NSE_CM_security_20112026.csv.gz
- NSE/MSD/55276
- NSE/MSD/56654
- Annexure 10 MII Security File structure
Also searched content for the original circular attachments and the four 19/20-Nov Part-91 per-file receipts/population bindings.
- No original MSD/55276 or MSD/56654 attachment surfaced.
- No separate Annexure-10 field-level MII specification surfaced.
- No original Part-91 per-file All Reports download receipt/response metadata surfaced.
- Existing MSD60315.pdf and older MII discovery checkpoints were found and reused; they do not contain the missing per-file receipts or MII DelFlg codebook.

## 4. Source-boundary findings
- NSE/MSD/60315 confirms daily website dissemination of CM MII Security File under All Reports and the date-based compressed basename pattern.
- NSE/MSD/57416 confirms the MII ISO-tag circular chain references MSD/55276 and MSD/56654 and documents the compressed CM MII filename/member path.
- NSE/MSD/67344 distinguishes NSE-only and NSE+BSE-exclusive MII labels/populations.
- The four Part-91 files remain empirically parsed and schema/composite-key PASS, but their exact official report-label bindings remain UNKNOWN. Do not assign them by size, row count, filename, status distribution, or inferred endpoint.
- MII PrtdToTrad=2 remains VERIFIED as BSE-exclusive with alternative-venue invocation condition; 0/1 UNKNOWN; MII DelFlg N/Y UNKNOWN. Legacy security.txt mappings are not transferred.

## 5. Acceptance state
| Gate | State |
|---|---|
| Live All Reports dual-label text inspection | PASS |
| Public page capture yields generated date-specific download receipt | NOT_EXPOSED |
| Original MSD/55276 attachment | NOT_RECOVERED |
| Original MSD/56654 attachment | NOT_RECOVERED |
| Separate Annexure-10 MII field-level table | NOT_RECOVERED |
| Part-91 four payload-to-label receipts | NOT_FOUND |
| MII PrtdToTrad=2 | VERIFIED |
| MII PrtdToTrad=0/1 | UNKNOWN |
| MII DelFlg N/Y | UNKNOWN |
| Accepted full-universe PIT rows | 0 |
| Full PIT Decision Ledger | BLOCKED_NOT_BUILT |
| V11.4 | BLOCKED_NOT_ADMISSIBLE |

## 6. Bounded next dependency
Obtain the original NSE member-side Annexure-10 / MSD/55276 / MSD/56654 ISO-tag specification and the original four Part-91 download receipts or response metadata from the source location. If the user has those original items, inspect the actual bytes, document version/date, hashes and exact field definitions; independently bind each Part-91 payload to its official report label. Until those dependencies are evidenced, preserve UNKNOWN and do not construct/promote PIT acceptance rows.

## 7. Invariants
- Spend INR 0; free official sources only.
- No paid APIs, external contact, synthetic data, guessed mappings, fabricated timestamps or receipts.
- No guessed direct download URL or population assignment.
- No workflow dispatch, tests, production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engine A–E or IPO-PLX V2 changes.
- UNKNOWN is neither PASS nor FAIL.
