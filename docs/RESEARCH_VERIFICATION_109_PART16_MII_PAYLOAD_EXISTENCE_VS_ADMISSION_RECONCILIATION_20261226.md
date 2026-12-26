# PRECISION-WIRES V11.3 — Research Verification 109, Part-16
**Date:** 26-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 — reconcile MII raw-payload existence, register admission and minimum-cohort identity evidence

**Decision:** PART16_FOUR_MII_PAYLOADS_AND_TWO_SYMBOL_IDENTITY_ROWS_REUSED_PASS__REPORT_LABEL_PROVENANCE_UNKNOWN__PIT_ADMISSION_BLOCKED__PART15_MISSING_BYTES_WORDING_CORRECTED

## 1. Mandatory GitHub preflight and no-repeat control
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; default branch: `main`.
- Current Master Continuity Acceptance Ledger read-back blob SHA-1: `07c5dec6447e22faaf724151a8595d82229cd5fe`.
- Re-read Part-109/15 report, Part-107/91 report and QA, and Part-107/98 report. Reused all prior accepted evidence; no raw file was re-downloaded, decompressed, rehashed, reparsed, or identity-joined in this part.
- Part-91 is the controlling prior payload QA; Part-98 is the controlling exact report-label provenance audit. Part-86's earlier bounded Library non-discovery is superseded for raw-byte existence by Part-91, but its provenance/admission caution remains relevant.
- No Production Selector, Engine A–E, CORE-672, RANKING_SCORE or +1 PRESSURE_FADE work was repeated or changed.

## 2. New reconciliation: physical existence is not admission
Part-91 already records four 19/20-Nov-2026 MII date-by-empirical-variant payloads, all with prior GZIP, 120-column schema, composite-key and ISIN-integrity PASS. The four compressed SHA-256 values and byte counts are preserved in the Part-91 QA and are reused, not recomputed here.

| Date | Empirical payload | Rows | Compressed bytes | Prior SHA-256 | Reused QA |
|---|---|---:|---:|---|---|
| 19-Nov-2026 | smaller | 38,487 | 1,284,829 | `75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136` | PASS |
| 19-Nov-2026 | larger | 48,144 | 1,563,770 | `d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def` | PASS |
| 20-Nov-2026 | smaller | 38,495 | 1,284,571 | `1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d` | PASS |
| 20-Nov-2026 | larger | 48,153 | 1,564,844 | `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d` | PASS |

The two renamed copies in Part-91 were byte-identical duplicates and are not additional unique payloads.

Part-98 establishes why these files are not accepted into the date-by-population PIT inventory: NSE's two official MII report labels share the same date-based basename, while the retained four files have no contemporaneous report-card label receipt, response metadata or unique official download URL tying each file to one population. The empirical smaller/larger distinction is not an official population identity.

### Corrected interpretation of the Part-86 / Part-15 register
- The 19-Nov-2026 raw payload bytes are **not absent**: Part-91 has four payloads with prior integrity PASS.
- Their official report-population identity remains UNKNOWN; therefore they remain **unadmitted for population-specific PIT coverage**.
- The Part-86 MII register's 145 dates must be described as **unresolved/unaccepted register dates**, not as 145 dates all proven to have no physical bytes. The 19-Nov entry is a demonstrated counterexample to the latter wording.
- The Part-15 sentence saying “19-Nov remains missing” is superseded: correct status is **payloads found; exact population provenance UNKNOWN; PIT admission BLOCKED**.
- Do not recalculate the 52 + 3 + 145 inventory arithmetic or claim an extra accepted date. Its arithmetic remains PASS only within the register's own recorded scope; a row-level date × artifact-family × report-label crosswalk is still required.

## 3. Minimum cohort identity disposition
Part-91's previously accepted row-level QA found, in each of the four payloads:
- SHUKRAMED — ISIN `INE551C01044`, EQ row present.
- BRAHMVIRAT — ISIN `INE467D01017`, EQ row present; BE is a separate series and is not coerced to EQ.
- Both anchors had five rows per payload across BE, BL, EQ, IQ and RL; only the EQ tuple is relevant to the EQ-only panel.

**Acceptance boundary:** these are PASS for identity tuple presence in the four supplied payloads, not PASS for official NSE report-population attribution, active/eligible membership, normal-market tradability, or full historical ISIN continuity. No full-universe PIT row is promoted.

## 4. Official population and status semantics retained
- Official NSE/MSD/67344 confirms two separate MII populations: NSE-listed only and NSE-listed plus BSE-exclusive. The same basename is used; report label/receipt is essential.
- The narrow MII `PrtdToTrad=2` BSE-exclusive rule remains limited to its official scope. It cannot be used as a substitute for the missing report receipt or to infer the other `PrtdToTrad` values.
- MII `PrtdToTrad` generic 0/1 semantics: UNKNOWN.
- MII `DelFlg` Y/N semantics: UNKNOWN.
- Status, eligibility, venue and permission remain distinct.
- Official All Reports labels alone do not prove which label generated a particular retained file.

## 5. Acceptance register
| Check | Result |
|---|---|
| Ledger preflight read-back | PASS |
| Part-91 four payload integrity/schema/composite-key evidence | PASS — reused, not rerun |
| SHUKRAMED EQ+ISIN presence across four payloads | PASS — reused |
| BRAHMVIRAT EQ+ISIN presence across four payloads | PASS — reused; BE kept distinct |
| 19-Nov physical raw payload existence | PASS — prior Part-91 evidence |
| Exact per-payload official population label | UNKNOWN |
| 19-Nov date-by-population PIT admission | BLOCKED |
| Part-86/Part-15 145-date register arithmetic | PASS within its recorded register scope only |
| “145 dates have no physical bytes” assertion | NOT SUPPORTED; superseded |
| Full-universe active/eligible PIT accepted rows | 0 |
| Historical per-session ISIN continuity accepted | 0 |
| Full PIT Decision Ledger | BLOCKED / NOT BUILT |
| G0 / data-use admissibility | BLOCKED / NOT ESTABLISHED |
| Fixed Rolling Backtest | NOT RUN |

## 6. Persistence and provenance
- Report: `docs/RESEARCH_VERIFICATION_109_PART16_MII_PAYLOAD_EXISTENCE_VS_ADMISSION_RECONCILIATION_20261226.md`.
- QA: `qa/results/part16_mii_payload_existence_vs_admission_reconciliation_20261226.json`.
- Part-91 report reused: `docs/RESEARCH_VERIFICATION_107_PART91_MII_FOUR_PAYLOAD_RECOVERY_AND_IDENTITY_QA_20261222.md`; blob SHA-1 `7a4d992ecdbb224d236c7a72b7d708b5d3c371dc`.
- Part-91 QA reused: `qa/results/part91_mii_four_payload_recovery_identity_qa_20261222.json`; blob SHA-1 `6e7ef62ce977168750dc81a1baa5beea6aea2dc8`.
- Part-98 provenance report reused: `docs/RESEARCH_VERIFICATION_107_PART98_OFFICIAL_MII_REPORT_LABEL_PROVENANCE_AUDIT_20261223.md`; blob SHA-1 `164535322ed39cfab1e21df60f631d6e968643ba`.

## 7. Next admissible action
The next blocker is not raw-byte existence for 19/20-Nov; it is original per-file All Reports population receipt/response metadata. If contemporaneous receipts were not retained, do not reconstruct the label from size, row count, raw status distribution, basename or guessed URL. Keep the four files as integrity-PASS / provenance-UNKNOWN evidence. Continue to require official MII-specific field semantics and date-aligned full-universe membership before PIT admission. No raw acquisition or backtest is authorized by this part.

## 8. Invariants
₹0. No paid APIs, external contact, member-extranet access, guessed endpoint, synthetic data, guessed mapping, fabricated receipt/timestamp, forward-fill or look-ahead. No raw payload reprocessing. No backtest, workflow dispatch, production modification or merge. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
