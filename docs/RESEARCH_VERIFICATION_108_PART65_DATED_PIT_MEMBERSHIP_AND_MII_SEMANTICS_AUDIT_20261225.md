# PRECISION-WIRES V11.3 — Research Verification 108, Part-65
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — dated PIT membership evidence and authoritative MII field-semantics source audit
Branch: research/part65-pit-membership-source-audit-20261225
Base: research/part64-pit-isin-evidence-reconciliation-20261225 (Part-63 permission gate retained)

## Decision
PART65_OFFICIAL_SOURCE_BOUNDARY_VERIFIED__DATED_MII_DISTRIBUTION_CONFIRMED_BUT_ACTIVE_ELIGIBLE_PIT_MEMBERSHIP_NOT_PROVEN__MII_FIELD17_VALUE_MAPPING_AND_DELFLG_SEMANTICS_UNKNOWN__PIT_ACCEPTED_ROWS_0

## 1. Continuity / no-repeat preflight
- Reused Part-63 permission evidence commit f265c1a170c1a0bb261ab1cff7aba38744aa8982 and the Part-63 ledger blob 5468ee8a8ec6edc881d00db5035d4600f188ab9f.
- Reused the existing Part-67 gate contract, Part-89 official MII field-semantics correction, Part-34 identity crosswalk, Part-65 raw-session recovery follow-up, and the retained 20-Nov-2026 MII identity snapshot.
- Did not repeat raw-session SHA-256/DATE1 verification, the 2,958/3,001 crosswalk, 43-row gap audit, rename candidate audit, archive rehash, or prior PASS tests.
- Scope is source interpretation and retained evidence only; no new NSE request, download, endpoint probe, or raw MII processing.

## 2. Official-source review
A. NSE Capital Market Consolidated Circular NSE/CMTR/73927, 28-Apr-2026, Part C, Item 5.9 II, pp. 90–93:
https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf
- Confirms BSE-exclusive securities are provisioned as an alternative trading venue; NSE trading depends on invocation communication from BSE.
- The circular table assigns value '2 – BSE listed' to legacy security.txt / nnf_security.dat field 6 PermittedToTrade.
- The separate MII file row names NSE_CM_security_ddmmyyyy.csv.gz field 17 PrtdToTrad, but the published new-value and description cells for that MII row are blank.
- Therefore the legacy field-6 value mapping is NOT transferable to MII field 17 on this source alone.

B. NSE Data & Analytics, Master Data Technical Specifications v1.5:
https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_MasterData_Technical_Specifications.pdf
- Describes the separate legacy security.txt master and its fields. Its Delete Flag definition is specific to security.txt; it does not establish MII CSV DelFlg semantics.
- No MII-specific authoritative crosswalk for PrtdToTrad, SctyStsNrmlMkt, ElgbltyNrmlMkt, DelFlg and SctyTpFlg was found in the reviewed material.

C. NSE circular NSE/MSD/60315, 19-Jan-2024 (daily MII dissemination):
- Identifies the daily MII Security File nomenclature NSE_CM_security_ddmmyyyy.csv.gz and website dissemination effective 05-Feb-2024.
- Establishes daily file publication, not a project-level active/eligible membership decision rule or a historical membership ledger.

D. NSE official consolidated/master circular index:
https://www.nseindia.in/static/resources/consolidated-master-circulars
- Confirms NSE/CMTR/73927 as the 28-Apr-2026 Capital Market Consolidated Circular.

## 3. Dated membership evidence boundary
- Retained 20-Nov-2026 MII master: 48,153 rows × 120 columns; decompressed CSV SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad. It is accepted as a single-date security identity/master snapshot only.
- Part-34 exact TckrSymb + SctySrs join: 2,958/3,001 matched; 43 unmatched retained. No new join or recount was performed.
- Part-65 raw-session follow-up independently records the two missing Security Bhavcopy CSVs as byte/hash/DATE1 PASS and raw-session integrity 200/200. Those files have no ISIN column and are not MII Security Masters; they do not close PIT membership or ISIN continuity.
- A genuine date-specific MII series would require both distinct official report populations to be retained for each date (NSE Listed securities; NSE Listed and BSE Exclusive securities), with original report-label/receipt/bytes and date identity preserved. The existing single 20-Nov identity anchor is not a time-series ledger.
- Reviewed retained evidence does not establish complete dated Active/Eligible decisions for the research universe on every historical session. No dated membership source or decision semantics were accepted.

## 4. Field-level disposition (fail closed)
| MII field | Source-level finding | Project disposition |
|---|---|---|
| PrtdToTrad (field 17) | MII row is named, but CMTR/73927 leaves new-value/description cells blank; legacy field-6 mapping belongs to security.txt / nnf_security.dat | UNKNOWN; raw-only |
| SctyStsNrmlMkt | Market-specific status field; no accepted MII-specific project mapping | UNKNOWN; raw-only |
| ElgbltyNrmlMkt | Market-specific eligibility field; not equivalent to current tradability or historical active membership | UNKNOWN; raw-only |
| DelFlg | security.txt Delete Flag semantics cannot be transferred to MII CSV | UNKNOWN; raw-only |
| SctyTpFlg | No accepted MII-specific project inclusion mapping | UNKNOWN; raw-only |

BSE-exclusive 'Eligible' state is conditional on invocation of the alternative trading venue; it is not unconditional normal-market NSE tradability. No cross-field inference is permitted.

## 5. QA result / acceptance
- Official daily MII publication route/nomenclature: SOURCE-CONFIRMED.
- CMTR/73927 legacy-vs-MII field-17 boundary: SOURCE-CONFIRMED.
- MII PrtdToTrad numeric mapping: UNKNOWN.
- MII DelFlg semantics: UNKNOWN.
- Other MII status/eligibility/type project mappings: UNKNOWN.
- Full dated Active/Eligible membership evidence: NOT_FOUND_IN_REVIEWED_RETAINED_SCOPE / BLOCKED.
- PIT accepted membership rows: 0.
- Historical per-session ISIN continuity accepted rows: 0.
- 43 unmatched pairs: remain unresolved; no absence-based delisting, suspension or rename inference.
- Canonical raw-session integrity: 200/200 per Part-65; source receipt/provenance remains UNKNOWN as recorded there.
- G0 project-specific written permission: BLOCKED_NOT_ESTABLISHED.
- Fixed Rolling Backtest and matured H+1/H+3/H+5: BLOCKED / NOT_RUN; 2%–20% stock capture: NOT_VALIDATED.

## 6. Next admissible action
Only if a genuinely public official date-specific MII source or an authoritative MII-specific field dictionary becomes available: capture exact report label/date/URL/receipt/raw bytes and hashes, preserve both report populations separately, then test row-level dated identity and membership semantics. Until then keep the PIT adapter/decision ledger unbuilt and fail closed. No NSE email/application is submitted by this audit.

## 7. Preservation / invariants
₹0; no paid APIs, synthetic data, guessed mappings, fabricated timestamps, forward-fill, workflow dispatch, backtest, merge, production change or Engine rebuild. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.
