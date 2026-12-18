# PRECISION-WIRES Research Verification 106 — Part-66
Date: 18-Dec-2026 (Asia/Kolkata)
Scope: continue Part-65 audit of the push-event failures associated with `persist_imf_emde_panel.yml`.

## 1. Mandatory continuity preflight
- Read main Master Continuity Ledger; pre-Part-66 blob SHA: `99fde5873dee95b0a4315c47443876c798f71bb8`.
- Read Part-65 report and QA from GitHub. Part-65 decision and evidence were reused; no repeated file audit beyond confirming the exact YAML blobs at the relevant commit heads.
- Searched Library for Part-65, Part-64 and related earlier reports. Search returned older Part-34/35/36/41/42 materials and no dedicated Part-65 Library record. GitHub ledger/report remain the current durable record.
- Reused Part-64 CI result 50235522357 (7/7 PASS); did not rerun it. No Engine A–E, CORE-672, collector, or 200-session rebuild.

## 2. New run-event evidence
Queried GitHub commit-associated workflow runs with the explicit `event=push` filter:
- Commit `2a0761b17e05de05c569b424aaa871d1c45cdcb7` returned failed workflow run `50235219637`, workflow ID `423501026`, run number 3418; the same commit query returned Part-64 CI run `50235221824` as success.
- Commit `3e0000271660320b5ec546a3539e08197718b005` returned failed workflow run `50235520655`, workflow ID `423501026`, run number 3423; the same commit query returned Part-64 CI run `50235522357` as success.
- Because the endpoint was queried with `event=push`, these two returned workflow runs are evidence of push-event association (stronger than Part-65's earlier commit-association-only evidence).

## 3. Trigger-definition contradiction
Fetched `.github/workflows/persist_imf_emde_panel.yml` at:
- Main branch: blob `0dae40f9b3715caeba8d3160f53325c42aa5ec37`.
- Commit `2a0761b17e05de05c569b424aaa871d1c45cdcb7`: same blob.
- Commit `3e0000271660320b5ec546a3539e08197718b005`: same blob.
The exact file contents declare only `workflow_dispatch`; no `push`, `pull_request`, `workflow_run`, or `schedule` trigger is present.
Thus a material contradiction is now evidenced: GitHub's event=push-filtered run lookup returns these runs, while the workflow file at both associated commit heads is manual-dispatch-only. Possible explanations are not established by the available evidence; do not guess.

## 4. Remaining limits and decision
- Job-list lookup for runs `50235219637` and `50235520655` again returned empty arrays. No job logs, run-level actor, event payload, or failure step were available.
- Run-level cause and mechanism behind the event/definition contradiction remain UNKNOWN.
- No workflow edit, dispatch, rerun, push, merge, or production change was made.
- Part-64 CI success remains accepted and was not repeated.
- No Engines A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, NSE collection, or 200-session rebuild touched.
- ₹0 spend; no paid APIs, external contact, synthetic market rows, fabricated timestamps or unsupported source promotion.

## 5. Next bounded high-impact action
Acquire authoritative run-detail/job data for the two IDs (run event, actor, head SHA, workflow path/version, jobs and logs). Reconcile the discrepancy between the push-event run lookup and the manual-only YAML before proposing any change. Do not modify the workflow until the exact mechanism is established.

Decision:
`PART66_PUSH_EVENT_ASSOCIATION_CONFIRMED_BY_EVENT_FILTER__WORKFLOW_FILE_AT_BOTH_HEADS_MANUAL_ONLY__TRIGGER_CONTRADICTION_UNRESOLVED__JOB_DETAILS_UNAVAILABLE__NO_CHANGE_OR_RERUN`
