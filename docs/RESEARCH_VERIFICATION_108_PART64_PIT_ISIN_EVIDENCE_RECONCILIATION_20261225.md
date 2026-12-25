# PRECISION-WIRES V11.3 — Research Verification 108/64
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 Impact
Branch: `research/part64-pit-isin-evidence-reconciliation-20261225`
Base: `f265c1a170c1a0bb261ab1cff7aba38744aa8982`

## Decision
`PART64_PIT_IDENTITY_EVIDENCE_RECONCILED__ANCHOR_IDENTITY_CROSSWALK_PARTIAL__ACTIVE_MEMBERSHIP_AND_HISTORICAL_ISIN_CONTINUITY_BLOCKED__NO_BACKTEST`

## 1. Continuity preflight and PASS reuse
- Re-read current branch/Part-63 and Master Continuity Acceptance Ledger; ledger blob SHA-1 `5468ee8a8ec6edc881d00db5035d4600f188ab9f`.
- Reused Part-33 canonical 200-session EQ panel report, Part-34 exact symbol+series identity crosswalk, Part-35 corrected date spans/rename-candidate audit, RV121 corrected 20-Nov PIT master validation, and 08/09-Nov MII page-25/26 audits.
- No archive replay, raw master re-parse, crosswalk rebuild, 18-symbol retest, workflow dispatch or PASS work repeated.

## 2. Accepted source and panel identities (prior evidence)
| Item | Previously verified evidence | Scope limit |
|---|---|---|
| 20-Nov-2026 NSE CM Security Master archive | 13,617,588 bytes; SHA-256 `941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59` | Archive identity; source receipt provenance still not independently demonstrated in this Part |
| 20-Nov compressed MII member | SHA-256 `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d` | 48,153×120; prior QA PASS |
| 20-Nov decompressed master CSV | SHA-256 `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad` | Identity master, not dated active/eligible membership proof |
| Same-date 20-Nov Bhavcopy join | 3,742/3,742 matched on FinInstrmId, ISIN, TckrSymb, SctySrs | Same-date rows only |
| Canonical EQ panel | 502,866 rows; 3,001 symbols; 200 distinct DATE1; SHA-256 `3346bda8a9cd8c937a6ebc94c16419a018fa4615fc1dfdbde411c0d04bfa641d` | Research-only panel; session provenance limitations retained |
| Part-34 crosswalk | 2,958/3,001 exact SYMBOL+SERIES matches (98.57%); 43 unmatched | Anchor identity only; panel has no per-session ISIN |
| Part-35 date-span correction | 43/43 chronology fields corrected; 0 chronology violations | Corrects diagnostics; does not resolve identity mappings |

## 3. PIT and ISIN gate adjudication
### A. Identity anchor
- 20-Nov master unique SYMBOL+SERIES pairs: 48,153; duplicate pairs: 0 (prior QA).
- Part-34 exact panel crosswalk: 2,958 matched, all 2,958 ISIN values nonblank; 43 unmatched retained.
- 43 gaps: no silent deletion or symbol-only mapping. Part-35 found 37 candidate renamed-symbol rows, 20 current-symbol cross-checks against 22-Nov EQUITY_L, 17 MII-only/not present in that legacy Equity_L snapshot, 4 older unknown rows, and 2 panel gaps without a prior rename row. Historical old-to-new continuity accepted remains 0/43.
- Result: anchor identity reconciliation is PARTIAL; no historical ISIN continuity PASS.

### B. Active / eligible PIT membership
- 20-Nov master is a security identity/master snapshot. Raw fields `PrtdToTrad`, `SctyStsNrmlMkt`, `ElgbltyNrmlMkt`, `DelFlg`, `SctyTpFlg` remain distinct.
- MII-specific `DelFlg` semantics remain UNKNOWN. Do not import legacy security.txt Delete Flag meaning.
- PrtdToTrad and normal-market status/eligibility are not interchangeable; BSE-exclusive/alternative-venue conditions must not be relabelled as normal NSE tradability.
- No genuine dated active/eligible membership decision rule and validated full-universe membership snapshot was evidenced in the inspected records.
- Result: active/eligible PIT universe = BLOCKED / UNKNOWN; accepted PIT membership rows = 0.

### C. Historical per-session ISIN continuity
- Canonical EQ panel contains SYMBOL, SERIES, DATE1 and market fields, but no ISIN by session.
- A 20-Nov anchor crosswalk cannot prove the ISIN for earlier sessions; symbol renames and instrument changes remain unresolved.
- Result: accepted historical per-session ISIN continuity rows = 0; 43 unmatched anchor pairs remain UNKNOWN; historical rename acceptance = 0/43.

## 4. Full-universe decision ledger
- Prior RV104 Part-4 references an existing point-in-time decision-ledger contract branch and deterministic local mirror tests, but explicitly states that the full-universe decision ledger itself was NOT BUILT.
- No accepted 20-Nov active/eligible universe can be supplied to that contract while membership semantics remain unresolved.
- No synthetic membership rows, symbol-only joins, guessed rename mappings, or inferred tradability states are created.
- Result: full-universe PIT decision ledger = NOT_BUILT / BLOCKED.

## 5. Gate matrix
| Gate | Result |
|---|---|
| 20-Nov master archive/member hash and schema | PASS_PRIOR_EVIDENCE_REUSED |
| Same-date Bhavcopy identity join | PASS_PRIOR_EVIDENCE_REUSED (3,742/3,742) |
| 200-session research panel structural QA | PASS_PRIOR_EVIDENCE_REUSED |
| Exact anchor SYMBOL+SERIES crosswalk | PARTIAL (2,958/3,001) |
| 43 unmatched anchor pairs | UNKNOWN / RETAINED |
| 20-Nov active/eligible membership | BLOCKED / UNKNOWN |
| Historical per-session ISIN continuity | BLOCKED (0 accepted rows) |
| Historical rename mapping | NOT_ACCEPTED (0/43) |
| Full-universe PIT decision ledger | NOT_BUILT |
| G0 project-specific NSE permission | BLOCKED_NOT_ESTABLISHED |
| Fixed rolling backtest / matured H+1/H+3/H+5 | BLOCKED / NOT_RUN |
| 2%-20% stock capture | NOT_VALIDATED |

## 6. Highest-impact next admissible work
1. Recover a genuine date-aligned NSE MII/security membership source with exact report variant, source date, original bytes, permission scope and SHA-256; do not treat the 20-Nov identity master as membership proof.
2. Obtain an MII-specific authoritative field-semantics crosswalk for all status/eligibility/delete fields; until then preserve raw values and UNKNOWN states.
3. Recover dated identity snapshots or official corporate-action/symbol-change evidence sufficient to resolve historical SYMBOL+SERIES+ISIN per session; no inferred mapping.
4. Only when G0, membership, identity and session-provenance gates pass, adapt and build the isolated full-universe decision ledger; then and only then evaluate matured H+1/H+3/H+5 and fixed rolling backtest.

## 7. Actions and invariants
- No NSE contact, application, download, endpoint probe, scraping, raw data processing, simulation or backtest.
- No workflow dispatch/cancellation, code changes, PR, merge, production change or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E, CORE-672 (56×12), IPO-PLX V2.0 and GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

Final decision: Part-64 reconciles existing PIT/ISIN evidence and closes no membership or historical-continuity gate. No stock candidates are promoted. Evidence-based Final Acceptance remains NOT_YET_MET.
