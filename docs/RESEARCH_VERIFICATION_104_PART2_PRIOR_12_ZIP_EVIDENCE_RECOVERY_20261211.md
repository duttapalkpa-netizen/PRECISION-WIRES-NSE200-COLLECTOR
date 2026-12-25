# Research Verification 104 Part-2 — Corrected Evidence Recovery Record (11-Dec-2026)

## Correction notice
This revision supersedes the earlier version of this report. The earlier version stated three ZIP row-count results (05-Feb, 06-Feb and 09-Feb). A subsequent retrieval of the relevant prior-session record established that the 10-Dec session evidence available to this audit contained only NSE Session-Spine QA and did NOT contain the stated three ZIP row counts, individual ZIP SHA-256 values, CRC/member results, or a per-ZIP report. The three row-count claims are therefore unsupported and are withdrawn. Do not use or cite those figures.

## Continuity and evidence-recovery scope
- Re-read the current Master Continuity Ledger, including RV129–RV132 and both LFZCP-01 corrective addenda.
- Searched Library and conversation records for the original prior-day 12-ZIP QA report, 12-file SHA-256 manifest, ZIP CRC/member results, date/schema/symbol/ISIN QA, duplicate reconciliation, and provenance identifiers.
- Retrieved prior-session context: the available 10-Dec session report material concerned NSE Session-Spine QA. It did not supply the claimed RV129 12-ZIP per-file results.
- Searched the linked GitHub repository's indexed files for RV118, target archive filenames, 12-ZIP QA/hash terms and candidate report references. No exact prior 12-ZIP QA report or manifest was surfaced in the accessible indexed results.
- No ZIP was re-tested, no ZIP was re-materialized for byte-level processing, no user re-upload was requested, and no workflow was dispatched.

## Twelve-file Library inventory (presence only)
The current Ledger's RV132 inventory records these 12 target archives as present in Library metadata:
- 29-Jan: Reports-Archives-Multiple-29012026.zip — 12,217,182 bytes
- 30-Jan: Reports-Archives-Multiple-30012026.zip — 12,199,917 bytes
- 02-Feb: Reports-Archives-Multiple-02022026.zip — 12,247,281 bytes
- 03-Feb: Reports-Archives-Multiple-03022026.zip — 12,252,706 bytes
- 04-Feb: Reports-Archives-Multiple-04022026.zip — 11,877,929 bytes
- 05-Feb: Reports-Archives-Multiple-05022026.zip — 12,227,810 bytes
- 06-Feb: Reports-Archives-Multiple-06022026.zip — 11,872,197 bytes
- 09-Feb: Reports-Archives-Multiple-09022026.zip — 12,352,288 bytes
- 10-Feb: Reports-Archives-Multiple-10022026.zip — 12,259,549 bytes
- 11-Feb: Reports-Archives-Multiple-11022026.zip — 12,232,431 bytes
- 12-Feb: Reports-Archives-Multiple-12022026.zip — 12,207,340 bytes
- 13-Feb: Reports-Archives-Multiple-13022026.zip — 12,221,897 bytes

Library metadata presence does not prove the original test outcome. Duplicate copies for some dates require byte-hash identity before deduplication.

## Evidence decision
- All 12 remain: PRIOR TEST REPORTED BY USER — EVIDENCE RECOVERY REQUIRED.
- Individual hashes, ZIP integrity/CRC, member inventory, row counts, internal date checks, schema checks, symbol/ISIN checks, duplicate identity and test outcomes: NOT RECOVERED IN THE SEARCHED EVIDENCE.
- This is not evidence that tests were not performed. Do not relabel as NOT_TESTED, NOT_ACQUIRED or FAIL; do not repeat tests by default.
- The three previously stated row-count figures are withdrawn as unsupported. They must not be carried into research metrics or reports.
- No new PASS is claimed.

## Next bounded action
Continue retrieval-only for the exact original QA report or immutable artifact/commit containing the 12 per-file results. If not found after the relevant Library, conversation and GitHub scopes are exhausted, preserve the evidence-retrieval blocker. No repeat ZIP tests or re-upload request without an explicit audit reason.

## Invariants
₹0; free official sources only; no synthetic market rows, forward-fill, guessed mapping, fabricated timestamps or look-ahead. No broad collector dispatch. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. Existing PASS artifacts remain immutable.
