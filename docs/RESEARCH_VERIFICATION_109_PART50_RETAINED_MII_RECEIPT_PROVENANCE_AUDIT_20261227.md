# PRECISION-WIRES V11.3 — Research Verification 109 / Part-50
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — retained MII receipt/provenance gap audit for the minimum cohort
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | retained-evidence-only | no acquisition

## 1. Mandatory continuity preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch: main.
- Current Master Continuity Ledger fetched first; current blob SHA-1: 9b73b1e0ce4391ec9bdc199bb18d61473a0c2669.
- Latest Part-49 ledger commit: aeb103566fd7236ec7e7cd11d12082756fff3d35.
- Part-49 report blob: 6351fc7d75e6f26c4753b6815485c1f21f32810f; QA blob: 819b3e2bd82b11a6e40701445bf8bbe17973222d. Both fetched/read back before this work.
- Reused Part-49 CM byte/schema/key checks, four MII payload integrity PASS records, target row comparisons, and three cross-snapshot ISIN comparisons. No rehash, raw reprocessing, or repeated PASS work.

## 2. New bounded retained-evidence search
Searched Library and conversation files for contemporaneous NSE-origin per-file receipts, All Reports row captures, download response metadata, and category/variant bindings for 19-Nov and 20-Nov 2026. The search surfaced:
- `NSE_MII_source_discovery_checkpoint_2026-11-06.md`: official All Reports has two distinct MII report labels; circulars NSE/MSD/60315 and NSE/MSD/67344 describe daily dissemination, separate variants, and shared dated basename. It explicitly says basename alone cannot identify variant and does not establish a direct per-row download URL.
- `MII_ARCHIVE_EXISTING_FILE_AUDIT_20261225.json`: prior direct MII evidence for 20-Nov records filename `NSE_CM_security_20112026.csv.gz`, variant `NSE_ONLY`, SHA-256 `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`, but byte count is null and integrity is reused from a prior Part-34 manifest. No 19-Nov direct entry is recorded in that audit. This is an audit record, not a contemporaneous NSE response receipt.
- `NSE_MII_page23_audit_manifest.txt`: official circular distinctions and 08/09-Nov examples; it does not bind the four 19/20-Nov payloads to official per-file report rows.
- `MISSING_MII_COLLECTION_REGISTER_145_20261225.csv` and its decision record: 145 requested MII dates are marked blocked/not collected because the permission gate was not established. This is not proof NSE failed to publish any such file.
- The bounded search did not locate an NSE-origin response header/body, per-row All Reports capture, dated download receipt, or independent per-file category binding for the four 19/20-Nov payloads.

## 3. New results and limits
- NEW PASS: bounded Library/conversation evidence inventory completed and the extant 20-Nov audit record was identified. This is an evidence-inventory PASS only; it does not validate the original NSE response or variant for all four retained payloads.
- NO NEW DATA/PIT PASS: no NSE-origin receipt or variant binding was found for 19-Nov NSE-only, 20-Nov NSE-only, 19-Nov combined, or 20-Nov combined. Official per-file receipt/population/cutoff status remains UNKNOWN 4/4.
- 20-Nov audit entry is recorded as NSE_ONLY with SHA-256 above, but has null byte count and only reused prior integrity. It cannot be treated as a new hash verification or a complete original receipt.
- 19-Nov is absent from the direct-evidence subsection of the inspected archive audit; absence from that audit is not evidence that NSE did not publish the file.
- No public direct download URL or new data was guessed, probed, or fetched. No institutional permission/contact route was pursued.

## 4. Minimum cohort disposition
| Candidate | Existing content-level evidence | New Part-50 decision |
|---|---|---|
| SHUKRAMED / INE551C01044 / EQ | Four MII snapshots contain EQ/ISIN; 20-Nov CM daily file has EQ; 19-Nov CM trading file has no row | Identity/content concordance retained; PIT BLOCKED by per-file receipt/population proof and validated PIT field semantics |
| BRAHMVIRAT / INE467D01017 / BE | CM BE on 19/20-Nov; MII BE/ISIN in all four snapshots; separate EQ row exists | BE-to-BE content concordance retained; not admitted to an EQ cohort; PIT BLOCKED |
| INTERARCH / SPAL / VGL | Four MII snapshots consistently match PART34 ISINs, not RUN614 | Content-level evidence retained; authoritative adjudication BLOCKED by MII receipt and 18-Dec derived-source provenance gaps |

- Accepted PIT rows: 0.
- G0: BLOCKED.
- The smallest plausible EQ test candidate remains SHUKRAMED only, but it is not a validated PIT member. BRAHMVIRAT is BE and cannot be silently substituted into an EQ cohort. The three disputed ISIN records remain unresolved.
- No row is promoted to PASS for PIT, active membership, or authoritative ISIN solely from content concordance.

## 5. Controls
- No NSE/BSE collection, download, endpoint probing, scraping, institutional contact/application, paid route, workflow dispatch, simulation, backtest, or production modification.
- ₹0. Backtest NOT RUN; no approval inferred.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## 6. Next highest-impact action
Continue only if a contemporaneous NSE-origin receipt, report-row capture, or independent retained metadata object is found for the exact dated variant. Otherwise preserve UNKNOWN 4/4, accepted PIT 0, G0 BLOCKED, and no backtest. Do not use institutional permission as a prerequisite route.

## Decision
PART50_RETAINED_EVIDENCE_SEARCH_COMPLETED__20NOV_AUDIT_HASH_RECORD_FOUND_BUT_NO_ORIGINAL_RECEIPT__19NOV_DIRECT_AUDIT_ENTRY_NOT_FOUND__OFFICIAL_VARIANT_RECEIPTS_UNKNOWN_4_OF_4__MINIMUM_EQ_CANDIDATE_SHUKRAMED_NOT_PIT_ACCEPTED__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST.
