# PRECISION-WIRES V11.3 — Research Verification 107, Part-97
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — PIT gate correction from authoritative MII field-17 evidence

Decision: PART97_PIT_GATE_CORRECTED_FOR_MII_PRTDTOTRAD_2_BSE_EXCLUSIVE__ZERO_AND_ONE_AND_DELFLG_REMAIN_UNKNOWN__PIT_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Acceptance Ledger; pre-Part-97 blob SHA: 63b3e77ae60d98af9da7acc7374ea783e472401f.
- Re-read Part-96 report and QA (Part-96 report blob f167eb1e27df2fff99768385577215e7f383daff; QA blob 8562908c2f2faab75d1b07a961282e37499b9ccd).
- Re-read Part-92 PIT gate specification; blob SHA: 5598c1c70f4db5609207358e5c5e4c1fc0d36f41.
- Reused prior PASS: Part-91 four-payload gzip/schema/composite-key QA, Part-92 raw status distributions, and Part-96 direct official circular visual inspection. No repeated raw parsing, hashing, identity joins or status distributions.

## 2. Authoritative correction applied to the PIT specification
Official source: NSE/MSD/67344 dated 28-Mar-2025, page 2, Section C.2 and C.3:
https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- The merged value/description cells apply to both legacy security.txt field 6 and MII CSV field 17.
- MII field 17 PrtdToTrad value 2 = BSE listed / BSE-exclusive.
- Section C.3: BSE-exclusive securities are in Eligible state but tradeable only upon invocation of the alternative trading venue mechanism.
- This is a direct MII-specific definition; it is not an inferred transfer from legacy security.txt.
- The prior Part-92 statement that MII PrtdToTrad=2 was uninterpreted is superseded by this Part-97 addendum. The historical Part-92 record is retained for audit traceability.

## 3. Corrected PIT field treatment
| MII field/value | Evidence state | PIT treatment |
|---|---|---|
| PrtdToTrad=2 | VERIFIED — BSE listed / BSE-exclusive | Keep separate venue condition; do not classify as unconditional normal NSE tradability |
| PrtdToTrad=0 | UNKNOWN | Preserve raw value; no PASS/FAIL mapping |
| PrtdToTrad=1 | UNKNOWN | Preserve raw value; no PASS/FAIL mapping |
| DelFlg=N | UNKNOWN | Preserve raw value; no active/deleted inference |
| DelFlg=Y | UNKNOWN | Preserve raw value; no active/deleted inference |
| Market-specific status / eligibility | Field-specific evidence required | Keep distinct; do not equate eligible with currently tradeable |

## 4. PIT acceptance gate — corrected
A date-level PIT row may be ACCEPTED only if every applicable condition passes:
1. Original daily MII bytes, SHA-256 and session date are independently evidenced.
2. Exact official All Reports population label is established by original retained download receipt/response metadata; never infer from filename, row count, or PrtdToTrad values.
3. Every status field used by the inclusion rule has a date-applicable official MII definition. The verified value-2 special-venue condition must be modelled; unknown values remain UNKNOWN.
4. Raw values are preserved exactly. PrtdToTrad 0/1 and DelFlg Y/N remain UNKNOWN pending authoritative definitions.
5. Identity key is date + TckrSymb + SctySrs + ISIN. No symbol-only join, BE-to-EQ coercion, forward-fill or guessed rename.
6. Active, eligible, permitted-to-trade, normal-market status and venue-specific tradeability remain separate concepts.
7. Full-universe denominator, excluded and unknown rows are reconciled in a reproducible row-level decision ledger with independent QA.

## 5. Current status after correction
- Part-91 raw payload/schema/composite-key checks: PASS (reused, not rerun).
- Official meaning PrtdToTrad=2: PASS (BSE-exclusive, alternative venue invocation condition).
- PrtdToTrad=0/1: UNKNOWN.
- MII DelFlg semantics: UNKNOWN.
- Exact Part-91 payload-to-official All Reports label provenance: UNKNOWN.
- Accepted full-universe PIT rows: 0.
- Full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- V11.4: BLOCKED_NOT_ADMISSIBLE.
- No row-level acceptance or universe membership is promoted by this specification correction alone.

## 6. Invariants
- INR 0; official/free sources only.
- No paid APIs, external contact, synthetic rows, guessed mappings, fabricated receipts/timestamps, workflow dispatch or tests.
- No production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engine A–E changes.
- Research-only specification update; no V11.4 admission.
- UNKNOWN is neither PASS nor FAIL.

## 7. Next highest-impact work
1. Recover exact original NSE/MSD/55276 and NSE/MSD/56654 attachments or NSE-issued MII ISO-tag catalogue.
2. Recover original per-file All Reports receipts proving the Part-91 population labels.
3. Obtain MII-specific definitions for PrtdToTrad 0/1 and DelFlg Y/N.
4. Only after all gates are evidenced, construct and independently reconcile the full PIT Decision Ledger.
