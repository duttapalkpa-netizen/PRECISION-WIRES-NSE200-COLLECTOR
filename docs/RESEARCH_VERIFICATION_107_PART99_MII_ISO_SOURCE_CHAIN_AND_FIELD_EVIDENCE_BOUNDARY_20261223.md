# PRECISION-WIRES V11.3 — Research Verification 107, Part-99
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — MII ISO-tag source-chain closure and official-definition boundary

Decision: PART99_OFFICIAL_MSD57416_CONFIRMS_ISO_TAG_CHAIN_AND_MEMBER_EXTRANET_PATH__NO_PUBLIC_FIELD_VALUE_CODEBOOK_RECOVERED__PIT_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Acceptance Ledger; pre-Part-99 blob SHA: f0046a76dab40aac69fead754a38529cd6200413.
- Re-read Part-98 report and QA; report blob SHA 164535322ed39cfab1e21df60f631d6e968643ba; QA blob SHA 591b7d3ae1d180bcfc356356c8b28cdf38d2bc81.
- Re-searched Library for exact original MSD/55276, MSD/56654 attachments, Part-91 receipts, MII codebook, raw November payloads and prior DelFlg boundary. Reused prior PASS evidence; no raw payload parsing, hashing, identity joins, status distributions, Engine A–E or CORE-672 work.

## 2. Official circular chain confirmed
- Official NSE/MSD/57416, dated 04-Jul-2023, explicitly references:
  - NSE/MSD/54422 dated 14-Nov-2022
  - NSE/MSD/55276 dated 17-Jan-2023
  - NSE/MSD/56654 dated 09-May-2023
  It describes these as circulars on standardisation of MII-Member Interface files with ISO Tags.
- MSD/57416 confirms the CM MII Security File current CSV nomenclature NSE_CM_security_ddmmyyyy.csv, compressed nomenclature NSE_CM_security_ddmmyyyy.csv.gz, and member extranet path /common/ntneat.
- Official NSE/MSD/60315, dated 19-Jan-2024, confirms daily website dissemination on All Reports using the compressed MII filename.
- Official sources:
  - https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
  - https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- These official public circulars establish source-chain references, file naming and member extranet route. They do NOT provide the missing field-value codebook for MII PrtdToTrad values 0/1 or MII DelFlg Y/N.

## 3. Access boundary and evidence classification
- Original MSD/55276 and MSD/56654 attachments: NOT RECOVERED in Library or the bounded public official-source search.
- The July 2023 circular states the MII Security File resides on member extranet /common/ntneat; this is an access-path fact, not proof that this user has access or that the circular attachments are present there.
- Third-party mirrors, summaries and scraped tables are not accepted as official field semantics. No value mapping is taken from them.
- Part-91 exact per-file All Reports population receipts remain NOT FOUND; no population assignment by size, row count, filename or status distributions.
- The Library evidence-boundary record continues to show legacy security.txt Delete Flag N=Active/Y=Deleted as PASS for that legacy file only and NOT PROVEN for MII CSV DelFlg.

## 4. Field decisions carried forward
| MII field/value | Evidence state | Safe use |
|---|---|---|
| PrtdToTrad=2 | VERIFIED BSE-listed/BSE-exclusive by NSE/MSD/67344 | Special alternative venue condition; not normal NSE tradability by default |
| PrtdToTrad=0 | UNKNOWN | Preserve raw value |
| PrtdToTrad=1 | UNKNOWN | Preserve raw value |
| DelFlg=N | UNKNOWN | Preserve raw value; no active inference |
| DelFlg=Y | UNKNOWN | Preserve raw value; no deleted inference |

## 5. PIT and V11.4 gate
- Part-91 four-payload schema/composite-key PASS: reused.
- Official dual MII report labels and shared basename ambiguity: PASS (Part-98).
- Part-91 exact file-to-population receipt: UNKNOWN.
- MII PrtdToTrad=2: VERIFIED; 0/1 UNKNOWN.
- MII DelFlg Y/N: UNKNOWN.
- Accepted full-universe PIT rows: 0.
- Full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- V11.4: BLOCKED_NOT_ADMISSIBLE.
- No row-level acceptance promoted.

## 6. Invariants
- Research spend INR 0; official/free sources only.
- No paid APIs, external contact, synthetic data, guessed mapping, fabricated receipts/timestamps, workflow dispatch or tests.
- No production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engine A–E changes.
- UNKNOWN is neither PASS nor FAIL.

## 7. Next highest-impact task
1. User supplies original NSE/MSD/55276 and NSE/MSD/56654 PDFs or official member-interface ISO-tag specification obtained from the member extranet.
2. User supplies original Part-91 per-file All Reports download receipts/response metadata identifying exact display label.
3. Only then map remaining MII field values and build the full PIT Decision Ledger. No access is assumed and no external contact is initiated.
