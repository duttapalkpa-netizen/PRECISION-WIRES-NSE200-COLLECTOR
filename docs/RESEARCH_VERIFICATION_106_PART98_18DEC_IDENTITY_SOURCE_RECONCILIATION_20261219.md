# PRECISION-WIRES V11.3 — Research Verification 106, Part-98
**Date:** 19-Dec-2026 | **Priority:** 98/100  
**Decision:** `PART98_EXACT_18DEC_EQ_TO_PART34_JOIN_2767_MATCHES__36_UNMATCHED__3_ISIN_CONFLICTS__PIT_MEMBERSHIP_NOT_ACCEPTED`

## 1. Continuity preflight and reuse
- Re-read Master Continuity Ledger through Part-97 and Part-97 report/QA.
- Reused Part-34 accepted 20-Nov-2026 PIT CM Security Master crosswalk, Part-75 18-Dec Full Bhavcopy/Run-614 parity evidence, and existing Run-614 artifact #17294002956.
- No 200-session rebuild, no repeat of Part-75's 2,803-row parity, no Engine A–E / CORE-672 rebuild, no workflow dispatch.

## 2. Inputs and byte integrity
| Input | Bytes / rows | SHA-256 |
|---|---:|---|
| 18-Dec Full Bhavcopy | 405,026 bytes; 3,582 rows; 2,803 EQ | `f483a67f0bff49c691be457e2910642993dd1d942a0584563191ac7b1f146ed2` |
| Part-34 exact symbol+series crosswalk | 477,861 bytes; 3,001 rows | `e7eaa97af57314bf11420599ac7b97c8b5f388d4cc6ee1ff0e48013f21bcbb4b` |
| Run-614 security_master.csv | 59,068 bytes; 2,658 rows × 3 columns | `e8ef9c99ba115c4a314a5d98d1eb914d7fd6846e0bcf1ea643affd793db10f7f` |
| Run-614 artifact #17294002956 ZIP | 63,819,010 bytes | `c8e632e4c816b9d48696cf8300d0341942e93c94749be8b3be61013a8a287722` |

Run-614 artifact was reused, not regenerated. Its security-master hash matches Part-75 QA. The Part-34 crosswalk is a 20-Nov identity anchor, not a 18-Dec active-membership snapshot.

## 3. Exact-key join
- Trimmed CSV header/value whitespace only; source files unchanged.
- Filtered 18-Dec Full Bhavcopy to `SERIES=EQ`.
- Verified 2,803 unique `SYMBOL+SERIES` keys, zero duplicates; Part-34 crosswalk has 3,001 rows and zero duplicate `TckrSymb+SctySrs` keys.
- Joined on exact composite `SYMBOL+SERIES`, with one-to-one validation.

| Part-34 20-Nov anchor result | Rows |
|---|---:|
| Exact matches with nonblank ISIN | 2,767 |
| Unmatched keys retained | 36 |
| Total 18-Dec EQ rows | 2,803 |

All 2,767 matched ISINs are nonblank and unique within the matched subset. No symbol-only primary join or guessed mapping was used.

## 4. Run-614 cross-source comparison (diagnostic only)
Run-614 `security_master.csv` has no SERIES field. Its symbol-only comparison is diagnostic only, not primary identity acceptance.

| Category | Rows |
|---|---:|
| Both sources agree on ISIN | 2,409 |
| Both sources contain ISIN but conflict | 3 |
| Part-34 only | 355 |
| Run-614 only | 26 |
| Neither source has ISIN | 10 |
| **Total** | **2,803** |

All 355 Part-34-only rows have raw `SctyTpFlg=4` in the 20-Nov crosswalk. Preserve this raw flag; do not infer instrument eligibility from it.

### Three ISIN conflicts — unresolved
| Symbol | Part-34 ISIN | Run-614 ISIN |
|---|---|---|
| INTERARCH | `INE00M901018` | `INE00M901026` |
| SPAL | `INE212I01016` | `INE212I01024` |
| VGL | `INE273D01027` | `INE273D01035` |

No precedence rule is assumed; all three remain UNKNOWN pending date-aligned official NSE MII/UDiFF evidence.

### Ten symbols with no ISIN in either available source
`BIRLALIQID, EENERGY, IVZBSEBK10, MO10YGSEC, MOGROWTH, MOMID100, MONIFTY, MOPSUBANK, MOPVTBANK, MOREIT`.

### Twenty-six Run-614-only symbols
`ATOMBERG, BAJAJNIV, CRYSTALCP, ENCUBE, FIBE, FOODLINK, GUJVICTORY, HEGRAPHITE, INCRDFIN, INTEGRIS, JKSHAH, KRISHNAGVK, LALBABA, MAHACOAL, MILEGEARS, MITSU, MROTEK, PRISMOYO, RAJCC, SKCIL, SPECTSTM, SWARA, TANFACIND, TMCINDIA, TRAVELPLUS, VERITASFIN`.

Their Run-614 ISINs are preserved in the row-level CSV. Absence from the 20-Nov crosswalk does not prove listing date, membership or eligibility.

## 5. Interpretation and blockers
- The earlier 365 blank-ISIN count in Run-614 is partitioned as 355 rows with a Part-34 20-Nov anchor ISIN but absent from Run-614 security_master (all raw `SctyTpFlg=4`), plus 10 rows with no ISIN in either available source.
- This reconciles the discrepancy; it does **not** accept the 355 as eligible ordinary shares or establish 18-Dec ISIN continuity.
- The 26 Run-614-only rows and 3 conflicts require date-aligned official evidence.
- 20-Nov security master cannot prove 18-Dec active/eligible membership or per-session historical continuity.
- Part-97 confirms 18-Dec NSE-listed MII, expanded MII, UDiFF and MTO catalogue cards; direct raw downloads still failed at DNS/network resolution. No new raw payload or hash is claimed.
- Raw MII status fields remain raw; none are translated into PASS/FAIL eligibility.

## 6. Acceptance
| Gate | Result |
|---|---|
| Source-file byte hashes | PASS |
| 18-Dec EQ key uniqueness | PASS (2,803/2,803) |
| Part-34 crosswalk key uniqueness | PASS (3,001/3,001) |
| Exact SYMBOL+SERIES join | PASS (2,767 matched; 36 retained unmatched) |
| Cross-source count conservation | PASS (2,409+3+355+26+10=2,803) |
| 3 ISIN conflicts / 10 neither-source rows | UNKNOWN / BLOCKED |
| 26 Run-614-only rows | UNKNOWN pending dated MII |
| PIT active/eligible membership | NOT ACCEPTED |
| Historical ISIN continuity | NOT ESTABLISHED |
| Fixed Rolling Backtest | NOT READY |
| Same-universe missed-winner audit | BLOCKED |

## 7. Artifacts
- `research/results/part98_18dec_identity_source_reconciliation_20261219.csv`
- `qa/results/part98_18dec_identity_source_reconciliation_qa_20261219.json`
- `docs/RESEARCH_VERIFICATION_106_PART98_18DEC_IDENTITY_SOURCE_RECONCILIATION_20261219.md`

## 8. Invariants
₹0; free official sources only. No paid APIs, external contact, synthetic rows, guessed mappings, fabricated timestamps, forward-fill, date relabelling, workflow dispatch, merge or production integration. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
