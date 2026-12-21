# PRECISION-WIRES V11.3 — Research Verification 107, Part-67
Date: 21-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — PIT active/eligible membership and per-session ISIN identity hard-gate contract
Decision: PART67_PIT_GATE_EVIDENCE_BOUNDARIES_FORMALIZED__2958_IDENTITY_ANCHORS_ONLY__0_ACTIVE_MEMBERSHIP_ACCEPTED__0_HISTORICAL_ISIN_CONTINUITY_ACCEPTED__NO_PROMOTION

## 1. Mandatory preflight and no-repeat control
- Re-read Master Continuity Ledger through Part-66; pre-task ledger blob SHA-1: 9500070959392f8cb40196b5f658deee7a1c3185.
- Reused Library Part-34 QA/crosswalk/gap evidence, Part-35 rename audit/QA, Part-39 unresolved reconciliation and Part-41 official identity-route triage.
- Reused Part-34 source identity and panel artifacts unchanged: 20-Nov-2026 MII master decompressed SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad; 48,153 rows × 120 columns; Part-33 EQ panel 502,866 rows / 200 distinct dates, SHA-256 3346bda8a9cd8c937a6ebc94c16419a018fa4615fc1dfdbde411c0d04bfa641d.
- No prior accepted PASS calculations, archive replay, symbol crosswalk, 43-row rename audit, Engine A–E, CORE-672 or production logic were repeated or rebuilt.

## 2. Reconciled identity evidence (research-only)
- Part-34 exact composite key TckrSymb+SctySrs matched 2,958 of 3,001 distinct EQ symbol-series pairs (98.5671%); matched ISINs were nonblank and unique (2,958/2,958).
- 43 symbol-series pairs remain unmatched in the 20-Nov master. Unmatched means only “no exact pair in this dated master”; it does not mean delisted, suspended or non-tradable.
- Part-35 found 37 proposed rename candidates and current-symbol anchor consistency for some candidates, but accepted historical old-symbol→new-symbol continuity remains 0/43. Current-symbol ISIN presence does not prove historical identity.
- The Part-33 historical EQ panel has no per-session ISIN field. Consequently, historical per-session ISIN continuity accepted remains 0.

## 3. PIT active/eligible membership evidence boundary
The 20-Nov-2026 MII security master is a dated security identity/master snapshot, not a complete dated active/eligible membership decision source. Raw status distributions among the 2,958 matched rows are retained as evidence only:

| Raw field | Values/counts | Accepted semantic interpretation |
|---|---|---|
| PrtdToTrad | 0: 2,711; 1: 247 | Raw-only; no project-level membership rule accepted |
| SctyStsNrmlMkt | 6: 2,463; 1: 486; 3: 9 | Raw-only; no documented project-level state mapping accepted |
| ElgbltyNrmlMkt | 1: 2,778; 0: 180 | Raw-only; no accepted universe inclusion rule |
| DelFlg | N: 2,951; Y: 7 | MII CSV semantics unresolved; do not import legacy security.txt meanings |
| SctyTpFlg | 0: 2,595; 4: 363 | Raw-only; no accepted type filter mapping |

- Official legacy/vendor security.txt specifications cannot be transferred to the distinct MII CSV schema without an authoritative field crosswalk.
- Part-41 documented the vendor master-data product as SFTP-distributed to vendors after EOD, not an evidenced free-public no-agreement route. The public listing of symbol-change CSV does not establish a public historical MII active/eligible dataset.
- Prior 23-row NSETEST exclusion boundary remains unchanged; no row was silently reclassified.

## 4. Gate contract (fail closed)
| Gate | Evidence required | Current state |
|---|---|---|
| Dated membership | Official date-specific full-universe source defining inclusion/active/eligible status for each relevant session | BLOCKED / UNKNOWN |
| MII field semantics | Official MII CSV data dictionary/circular explicitly defining PrtdToTrad, SctyStsNrmlMkt, ElgbltyNrmlMkt, DelFlg and SctyTpFlg | BLOCKED / UNKNOWN |
| Historical identity | Per-session ISIN or authoritative dated symbol-change/ISIN continuity evidence for each mapped security | 0 accepted; BLOCKED |
| Unmatched 43 | Date-aligned official identity records; no absence-based delisting inference | UNKNOWN |
| Canonical PIT adapter | Versioned mapping rules + row-level reason codes + fail-closed regression tests against authoritative examples | NOT BUILT / BLOCKED |

No active=true, eligible=true, tradable=true, historical ISIN backfill or production inclusion decision may be emitted from the current evidence. Presence in the 20-Nov master is identity-anchor evidence only.

## 5. Deadline-oriented critical path (21–31 Dec 2026)
1. Recover the two exact canonical raw files from Part-65/66; verify byte count, SHA-256, embedded DATE1 and source provenance. This remains a separate hard gate.
2. Obtain a genuinely public, official, date-specific membership/identity source and authoritative MII field semantics; do not substitute vendor SFTP or a current snapshot.
3. Only after sources are available, build and test a versioned PIT adapter with row-level UNKNOWN reasons and explicit inclusion/exclusion evidence.
4. Reconcile the 43 unmatched pairs and historical per-session ISIN continuity; no inferred rename mappings.
5. Re-run only the authorized downstream validation after raw session, PIT, identity and source-permission gates all pass. Otherwise issue a precise BLOCKED/UNKNOWN research conclusion by 31-Dec, not a false completion claim.

## 6. Constraints / preservation
₹0; free official sources only; no external contact; no paid API; no workflow dispatch or fresh NSE acquisition. No synthetic data, guessed mappings, fabricated timestamps or unsupported schema promotion. No backtest, 200-session rebuild, selector/ranking/threshold change, production integration, Engine A–E or CORE-672 rebuild. UNKNOWN remains neither PASS nor FAIL.

## 7. Reproducibility references
- Part-34 QA JSON SHA-256: 0273ff53385eb9b22cbaf97922d3fa6b2d6fab62ec4bedf0c30b96ebdc1556c9.
- Part-34 crosswalk SHA-256: e7eaa97af57314bf11420599ac7b97c8b5f388d4cc6ee1ff0e48013f21bcbb4b.
- Part-34 unmatched gap CSV SHA-256: 9ddc6e25ef6ccae77b69b12c5a0e5b2aa76b106b7cc834dbb34fd69163a1fe1d.
- Part-35 candidate audit SHA-256: 1c2eedf00397b24d8ed7700b9df63ad6546910ea326bb58df436b4dbb843434a.
- Part-41 official identity-route decision: vendor MII SFTP route not established as free public; public symbol-change listing bytes/receipt unavailable.
