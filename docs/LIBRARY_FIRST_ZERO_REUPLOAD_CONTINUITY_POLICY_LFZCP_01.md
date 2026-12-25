# PRECISION-WIRES — Library-First & Zero-Reupload Continuity Policy (LFZCP-01)

**Status:** Mandatory operating policy  
**Effective:** 2026-12-11  
**Scope:** All PRECISION-WIRES research continuations, especially NSE/GCR raw-data intake, validation, audit and reporting.

## 1. Non-negotiable preflight (must happen before every task)
1. Read the latest GitHub Master Continuity Ledger and the immediately relevant prior research report/addenda.
2. Search the user's Library for every named file, exact filename, date range, archive family and plausible renamed/duplicate copy. Search relevant prior conversation uploads when needed.
3. Inspect prior PASS artifacts, run IDs, commit SHAs, manifests, hashes and validation reports.
4. Build an evidence-backed inventory: FOUND, NOT_FOUND_IN_SEARCHED_SCOPE, DUPLICATE, ALREADY_VALIDATED, or UNKNOWN. Never collapse these states into a generic "missing".
5. Select only unfinished work. Reuse accepted PASS evidence; repeat it only for a specifically documented audit/revalidation reason.
6. If Library listing/search is incomplete or a traversal limit/warning is returned, disclose the limitation and continue targeted searches. Do not infer absence from an incomplete listing.

## 2. Missing-file declaration gate
A file may be reported as missing only after:
- exact and normalized filename searches;
- date-specific and archive-family searches;
- Library listing/search across relevant folders and prior upload dates;
- prior conversation/attachment and ledger/report cross-checks;
- duplicate/alternate-copy check.
The report must state the search scope and evidence. If any search is incomplete, label NOT_FOUND_IN_SEARCHED_SCOPE or UNKNOWN, not MISSING.

## 3. Zero-reupload rule
- Never ask the user to upload a file again if an accessible Library or conversation copy is already present.
- Prefer the existing original bytes; use the exact Library file reference and materialize only when byte-level processing is required.
- Ask for a new upload only after the missing-file gate passes and the searched scope is clearly disclosed.
- Do not make the user repeat work caused by assistant retrieval or continuity failures.

## 4. Separate file presence from validation
FOUND in Library does not mean integrity or schema PASS. Report distinct states:
- Library presence / filename / size / path;
- raw-byte availability;
- SHA-256;
- ZIP CRC/integrity and member inventory;
- decompression;
- schema/header/row/date/ISIN/symbol validation;
- acceptance into a canonical dataset.
Never infer a validation result from a filename, metadata listing, or prior discussion.

## 5. Mandatory evidence ledger
For each intake task record:
- exact filename, Library path/reference, upload/created timestamp when available, byte size;
- duplicate relationships and exact-byte identity only when independently checked;
- original-byte SHA-256 and ZIP/member checks;
- source/vintage and target trading date;
- QA outcome and explicit UNKNOWN/BLOCKED items;
- report path, commit SHA, workflow run/artifact IDs and hashes where applicable.
Preserve prior PASS artifacts, Run IDs, commit SHAs and hashes unchanged.

## 6. Progress reporting and user interaction
Every research part begins with a concise preflight summary: checked ledger/reports, Library search scope, reused PASS items, and selected unfinished task.
Never claim a file is absent merely because it is not attached to the current chat or a narrow search result.
Do not ask the user for a link/source when the relevant file is already in Library.
If a mistake is discovered, acknowledge it, search the existing records immediately, correct the ledger, and continue without shifting the recovery burden to the user.

## 7. Project invariants remain in force
₹0 spend; free official sources only; no synthetic market rows, fabricated timestamps, guessed mappings, forward-fill, look-ahead or unsupported source promotion. UNKNOWN is neither PASS nor FAIL. Do not change Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX or production workflows without the required explicit approval. Preserve all accepted evidence.

## 8. Acceptance test for LFZCP-01
Before any future "file missing" statement, the researcher must demonstrate:
- Master Ledger and relevant prior report read;
- Library and relevant conversation sources searched;
- exact/normalized/date/archive-family searches completed;
- duplicates and previously validated artifacts checked;
- search warnings/limits disclosed;
- only then a justified status assigned.
Failure of any item means the missing-file declaration is NOT ACCEPTED and the task must return to preflight.

**Rule:** Library-first. Ledger-first. Reuse PASS. Zero unnecessary re-upload requests.
