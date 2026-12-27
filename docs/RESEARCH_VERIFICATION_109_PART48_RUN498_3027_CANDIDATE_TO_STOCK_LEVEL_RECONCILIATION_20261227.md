# PRECISION-WIRES V11.3 — Research Verification 109 / Part-48
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — reconcile retained Run #498 3,027 candidate rows to 18-Dec stock-level identity inventory
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | bounded offline evidence reconciliation

## 1. Mandatory continuity preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch: main.
- Master Continuity Ledger fetched from main before work; blob SHA-1: cc24aef93cf817ef7476e5b930fd67c109716069. Latest Part-47 ledger commit observed: 191f51b9bc7198b069af80d0ebe30f01ea7d2137.
- Part-47 report blob: 902b173927739d658e138619527e2a3b26ef5ebe; Part-47 QA blob: 1ffa0bc900bd9d7d57f890a73a06bc8e061828a9; both fetched/read back.
- Part-46 report and QA blobs reused: 225cd3b51904b6194fbc6d01231a730b7657e390 and 721ae0022cb4992447963efb5c0bef898777e68a.
- Part-47 PASS tasks were not repeated. Run #498 was not replayed. No new NSE/BSE acquisition, raw MII reprocessing, endpoint probing, permission retry, workflow dispatch, simulation or backtest.

## 2. Retained Run #498 candidate artifact — verified extraction
- Existing Run #498 ID: 49834373981; Artifact ID: 17017842403.
- Downloaded retained ZIP; size 63,663,858 bytes; ZIP SHA-256: 6da4f120ff24a0a8742830d32625a7ec73f98b4aca3f38a9db9790b5c8b2af99.
- outputs/finalists/ranked_candidates_all.csv: 3,027 data rows, 43 columns, 3,027 unique SYMBOL values, no duplicate symbols. Extracted-file SHA-256: 9ef02abbaa28754d40e4b2006f4b18115214095749cac51347189ef6d11f0ac6.
- outputs/finalists/v11_3_candidates.csv: 3,027 data rows, 29 columns, 3,027 unique SYMBOL values. SHA-256: c0546d6624335f890e5552e18d5e21e1bcde4242c1976700ceb09826f1c88b9f.
- data/processed/symbol_session_coverage.csv: 3,027 data rows, 3,027 unique SYMBOL values. SHA-256: 1ff5374d75ef316046ffac620cd107cfd9c9c86c339b8f324d664a5a212c4dfa.
- data/reference/security_master.csv: 2,654 data rows, 2,654 unique SYMBOL values. SHA-256: 09a3ee0b45e1c4265218f66e7f460ed8c26893e9ca13d3019f86e7043af9fa2b.
- final_selection_status.json says PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED, candidate_count=3027, blocker LIVE_INTRADAY_1M_FEED_MISSING. These are historical artifact contents, not a current live-data verification.
- Candidate artifact's security-master and listing-date fields do not prove date-specific official PIT active/eligible membership. LISTING_DATE_SOURCE is FIRST_OBSERVED_SESSION_PROXY in the coverage extract; it is not an official listing-date receipt.

## 3. Exact symbol-set reconciliation to retained 18-Dec inventory
- Input Library file: part98_18dec_identity_source_reconciliation.csv; 278,142 bytes; SHA-256 e43ca88790d788f4b8bfae883d705fbac83d706f53c85ac0ca48c823b948b3c3. Its Part-47 inventory facts are reused; its raw source receipt, raw-input manifest and derivation provenance remain UNKNOWN.
- The 18-Dec inventory has 2,803 unique SYMBOL values, all EQ. The candidate set has 3,027 unique SYMBOL values.
- Exact set join on SYMBOL: intersection 2,798; candidate-only 229; inventory-only 5. No duplicate SYMBOL values on either side.
- Inventory-only symbols: ATOMBERG, FIBE, KRISHNAGVK, LALBABA, PRISMOYO. All five are RUN614_ONLY_NOT_IN_20NOV_PIT_CROSSWALK in the 18-Dec inventory.
- Candidate-only symbols are not automatically omissions or invalid stocks. The datasets have different date/population scopes (candidate rows are not a canonical 18-Dec EQ universe). Do not infer 224 missing members from 3,027 minus 2,803.

## 4. ISIN join within the 2,798-symbol intersection
- BOTH_SOURCES_ISIN_MATCH: 2,409; candidate coverage ISIN equals both PART34 and RUN614.
- RUN614_ONLY_NOT_IN_20NOV_PIT_CROSSWALK: 21 of the 26 total rows overlap the candidate set; candidate coverage ISIN equals RUN614 for all 21. The other five are the inventory-only symbols above.
- PART34_ONLY: 355; candidate coverage extract has no ISIN for these rows.
- NEITHER_SOURCE_HAS_ISIN: 10; candidate coverage extract has no ISIN for these rows.
- BOTH_SOURCES_ISIN_CONFLICT: 3 (INTERARCH, SPAL, VGL); candidate coverage ISIN equals RUN614, not PART34. This does not adjudicate which source is authoritative.
- Thus 2,433 intersecting candidate rows have a nonblank candidate-coverage ISIN equal to at least one of the two inventory source fields (2,409 dual-match + 21 RUN614-only + 3 conflict). This is cross-file identity concordance only, not official-source confirmation, PIT admission, or eligibility PASS.
- 365 intersecting rows have no candidate-coverage ISIN (355 PART34-only + 10 neither-source). Three conflict rows remain explicitly unresolved.

## 5. Minimum-cohort PIT gate — no promotion
- SHUKRAMED / INE551C01044: retained candidate coverage shows only 19 available sessions from 20-Nov to 16-Dec and LISTING_DATE_SOURCE=FIRST_OBSERVED_SESSION_PROXY. Part-46 records 20-Nov CM EQ symbol/series concordance PASS_REUSED, but 19-Nov date conflict means no PIT admission. Four MII payload byte-integrity checks remain PASS_REUSED only; official per-file population/cutoff receipts remain UNKNOWN 4/4. Accepted PIT rows remain 0.
- BRAHMVIRAT / INE467D01017: Part-46 records CM BE versus MII EQ; these are not equivalent series. It is absent from the retained 3,027 candidate coverage and 18-Dec EQ inventory. No ISIN/series substitution is allowed.
- INTERARCH, SPAL and VGL: source ISIN conflicts remain unresolved; exclude from any accepted identity/PIT cohort until independently sourced contemporaneous official evidence resolves them.
- No smallest PIT-accepted cohort can be admitted from the inspected evidence. PIT G0 remains BLOCKED; accepted PIT rows = 0.
- The 18-Dec inventory is a derived CSV with provenance UNKNOWN, not an official per-file receipt. No new raw MII file was parsed or rehashed in this part.

## 6. Official source / rights boundary
- Part-46 official NSE research-data basket classification is reused: daily reports/Bhavcopy discovery is distinct from historical securities/contracts master and does not create blanket authorization for systematic archive or simulation.
- Part-42–45 operational restrictions remain: project-specific eligibility/permission basis is not established; user's standing instruction excludes institutional applications and outbound contact. No permission route pursued.
- Retained MII integrity PASS is not the same as proof of each file's official population/cutoff receipt or project use entitlement.
- No legal conclusion is made. No new NSE/BSE collection or backtest is authorized.

## 7. Acceptance matrix
| Work item | Result | Evidence / limitation |
|---|---|---|
| Run #498 ZIP byte integrity | PASS | 63,663,858 bytes; SHA-256 above |
| 3,027 candidate CSV row/unique-symbol count | PASS | 3,027 rows; 3,027 unique symbols |
| 2,803-to-3,027 exact symbol join | PASS | 2,798 intersection; 229 candidate-only; 5 inventory-only |
| Cross-file ISIN equality for 2,433 rows | PASS — identity concordance only | Matches at least one retained inventory source field |
| Three source ISIN conflicts | BLOCKED | INTERARCH, SPAL, VGL |
| Raw receipt / derivation provenance for 18-Dec CSV | UNKNOWN | Not located in retained evidence |
| Official MII population/cutoff receipts | UNKNOWN 4/4 | No per-file receipt evidence |
| SHUKRAMED PIT admission | BLOCKED | 19-Nov date conflict; 20-Nov concordance is not PIT |
| BRAHMVIRAT PIT admission | BLOCKED | CM BE vs MII EQ not equivalent |
| Accepted PIT rows / G0 | 0 / BLOCKED | No row admitted |
| Backtest / simulation | NOT RUN | No authorization; no approval inferred |

## 8. Controls and next action
- ₹0. No paid API, external contact, institutional application, new data collection, raw MII reprocessing, raw-file rehash, workflow dispatch, backtest or simulation.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR remain unchanged.
- Next highest-impact task: resolve the three identity conflicts and SHUKRAMED 19-Nov date discrepancy only if retained contemporaneous official receipts/source files already exist and can be lawfully used; otherwise preserve BLOCKED/UNKNOWN. Do not reattempt NSE permission or automated collection. No backtest until PIT G0 and explicit approval.
- Decision: PART48_RUN498_3027_ROW_EXPORT_RETRIEVED_AND_SYMBOL_JOIN_COMPLETED__2433_ISIN_IDENTITY_CONCORDANCES__394_IDENTITY_EXCEPTIONS_OR_SOURCE_GAPS__PIT_G0_BLOCKED__NO_BACKTEST.
