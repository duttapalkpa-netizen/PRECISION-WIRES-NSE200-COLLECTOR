# PRECISION-WIRES V11.3 — Research Verification 107, Part-98
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Official MII report-population label and payload-provenance reconciliation

Decision: PART98_OFFICIAL_DUAL_MII_REPORT_LABELS_CONFIRMED__SHARED_BASENAME_NOT_UNIQUE_PROVENANCE__PART91_PAYLOAD_BINDING_UNKNOWN__PIT_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Acceptance Ledger; pre-Part-98 blob SHA: 612f3a353b9214271a9bebaceb29590ed6b56896.
- Re-read Part-97 report (blob SHA 3b187151dfba03f6e519ff4cb50cd8310f141fb4) and Part-92 PIT gate specification with Part-97 addendum (blob SHA 0a5880bf947ef1cbfeaba2cad57e9c16f1c5b9f2).
- Library search checked original NSE/MSD/55276 and NSE/MSD/56654 attachments, MII codebook, All Reports receipts and Part-91 provenance. Existing Library evidence reused: source-discovery checkpoint (2026-11-06), official MSD60315 PDF, Part-23/25/26 MII audits and DelFlg evidence-boundary file. No original MSD/55276 or MSD/56654 PDF, no exact Part-91 per-download receipt, and no MII field-value codebook located.
- PASS work reused; no raw payload parsing, SHA recomputation, identity joins, raw status distributions, Engine A–E or CORE-672 work.

## 2. New authoritative report-label finding
- Official NSE/MSD/67344, page 3, Section D, explicitly lists two distinct CM MII report display names:
  1. CM- MII- Security File (.gz) - (NSE Listed securities)
  2. CM- MII- Security File (.gz) - (NSE Listed and BSE Exclusive securities)
- Both rows show the same date-based basename pattern NSE_CM_security_ddmmyyyy.csv.gz; therefore basename alone is not a unique population identifier.
- The same official page places the two rows under separate dissemination paths/sections for NSE securities and NSE & BSE securities. Section E separately describes the BSE-exclusive alternative trading venue invocation condition.
- Official NSE/MSD/60315 (19-Jan-2024) documents daily All Reports dissemination and the generic compressed MII security filename. It predates the later dual-population display-name clarification; use MSD/67344 as the controlling dual-label reference.
- Official sources:
  - https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf (page 3)
  - https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf (page 1)
- The Library source-discovery checkpoint independently recorded the two distinct official All Reports labels and same basename on the 2026-10-30 indexed snapshot, with differing displayed sizes. Those sizes are discovery metadata only, not proof of any Part-91 file's population.

## 3. Provenance boundary — what is and is not resolved
- Official population label vocabulary: VERIFIED (two exact display labels above).
- Date-based MII filename convention: VERIFIED.
- Same basename used by both report rows: VERIFIED.
- Part-91 exact per-file population binding: UNKNOWN. No retained original browser/download receipt, response metadata, row-level report identifier, or official per-row unique download URL was found in Library or current evidence.
- Do not assign the four 19/20-Nov payloads to either population using file size, row count, PrtdToTrad distribution, DelFlg distribution, filename, or guessed URL.
- The two populations are not interchangeable; exact report receipt/metadata is still a mandatory PIT gate.

## 4. Field semantics carried forward without regression
- MII PrtdToTrad=2: VERIFIED BSE-listed/BSE-exclusive; alternative trading venue invocation required (Part-96/97 official visual evidence).
- MII PrtdToTrad=0/1: UNKNOWN.
- MII DelFlg=N/Y: UNKNOWN; legacy security.txt Delete Flag semantics are not transferred.
- Status, eligibility, permission, and venue-specific tradability remain distinct.
- No row-level PIT acceptance promoted.

## 5. Current gate state
| Gate | State |
|---|---|
| Part-91 four-payload schema/composite-key QA | PASS (reused) |
| Official dual MII report labels | PASS |
| Same-basename ambiguity identified | PASS |
| Exact Part-91 file-to-population receipt | UNKNOWN |
| PrtdToTrad=2 interpretation | PASS |
| PrtdToTrad=0/1 interpretation | UNKNOWN |
| MII DelFlg semantics | UNKNOWN |
| Accepted full-universe PIT rows | 0 |
| Full PIT Decision Ledger | BLOCKED_NOT_BUILT |
| V11.4 | BLOCKED_NOT_ADMISSIBLE |

## 6. Invariants
- INR 0; official/free sources only.
- No paid APIs, external contact, synthetic rows, guessed mappings, fabricated receipts/timestamps, workflow dispatch or tests.
- No production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engine A–E changes.
- No row acceptance from file size or distribution heuristics.
- UNKNOWN is neither PASS nor FAIL.

## 7. Next highest-impact task
1. Obtain original NSE All Reports download receipts/response metadata for each Part-91 payload, including the exact display label.
2. If the original receipts were not retained, require the user-provided original downloaded file plus contemporaneous browser/download evidence; do not reconstruct provenance from filename or file size.
3. Obtain original NSE/MSD/55276 and NSE/MSD/56654 or NSE-issued MII ISO-tag field catalogue for remaining field semantics.
4. Only after provenance and field gates pass, build/reconcile the full PIT Decision Ledger. Keep V11.4 blocked until then.
