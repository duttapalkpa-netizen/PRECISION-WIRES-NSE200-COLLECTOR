# Research Verification 106 Part-7 — Exact GitHub Branch Regression PASS
**Date:** 12-Dec-2026 (Asia/Kolkata)  
**Scope:** Execute the exact nine-test Part-4 regression suite from the research branch; research-only, bounded, no production integration.

## 1. Duplicate audit and continuity preflight
- Re-read the branch Master Continuity Ledger, RV106 Part-4 and Part-5 reports, and the three exact source files.
- Reused all previously accepted work; did not repeat the separate Part-2 eight-test suite, PIT Security Master identity PASS, Bhavcopy identity PASS, or broad 20-Nov membership search.
- Part-6's local SHA-256-versus-GitHub-blob-SHA comparison was invalid because GitHub blob IDs are SHA-1; these different hash algorithms are not directly comparable. Part-7 therefore uses Git's own blob identity read-back in the exact checkout.
- Exact source blob identities required and observed:
  - `qa/point_in_time_decision_ledger.py`: `8f62d8d8466dbdb34177a2acd379e147fb66399b`
  - `qa/pit_dl_core672_adapter.py`: `775dd48bba0f65fd94dafd46964e134798ecfae1`
  - `tests/test_pit_dl_adapter_envelope.py`: `061df740250f881dcd80cce7e86d3f06c8604a77`

## 2. Exact branch execution
- A branch-restricted GitHub Actions workflow was registered and run only for `research/pit-dl-adapter-envelope-20261211`; timeout is five minutes, Python 3.12, read-only repository permission.
- Primary exact-checkout run: **48935421661**, checkout commit `5467918d3de385db47534d5ddd298fa0f8b5d987`; conclusion SUCCESS.
- Repeat run: **48935455222**, checkout commit `58fb6ffbd130e78346978a3565bd17bf1b4c8ef2`; conclusion SUCCESS.
- Both job logs show exact three Git blob IDs above, followed by all nine named test cases as `ok`.
- Command: `python -m unittest tests.test_pit_dl_adapter_envelope -v`
- Repeat run result: **Ran 9 tests in 0.004s; OK; 9 passed, 0 failures, 0 errors; exit code 0**.
- No dependency installation, market-data access, NSE acquisition, or synthetic market rows were used.
- This is a genuine exact-branch source execution. The earlier Part-6 reconstructed-copy limitation is superseded for this nine-test acceptance.

## 3. Workflow persistence and scope
- Branch-only test runner committed on research branch: `5467918d3de385db47534d5ddd298fa0f8b5d987`; follow-up branch trigger-path commit `7fbc08d30057afb3776afa06e89a732683dcb96b`; trigger marker commit `58fb6ffbd130e78346978a3565bd17bf1b4c8ef2`.
- Workflow registration on main is restricted to pushes on the research branch and performs only the read-only nine-test suite: commits `f5895ec158d405c867fb34504b93fad46ac5d2ce` and `e387f101bcfc021d22123e350b78f80dc69031bc`. No selector, ranking, data, production workflow, or trading logic was modified.
- The repository's separate `persist_imf_emde_panel.yml` workflow also ran on push and concluded FAILURE; it is not the Part-7 regression workflow and is not evidence against the nine-test suite. Its failure is kept separate and not relabelled.
- Part-7 report, JSON evidence and updated Master Continuity Ledger are to be committed on the research branch and read back.

## 4. Gate disposition
- Nine Part-4 regression tests: **PASS / EXECUTION VERIFIED**.
- 20-Nov-2026 active/eligible NSE membership: remains `UNKNOWN / BLOCKED`; exact dated membership payload/receipt not recovered.
- Full-Universe Decision Ledger: NOT BUILT. No per-symbol rows or market conclusions.
- 200-session semantic acceptance: remains BLOCKED (188 distinct DATE1 / 12 holiday duplicates).
- Part-2 eight-test PASS and all earlier PASS hashes remain preserved; no prior PASS was rerun.

## 5. Progress Log
**Completed:** continuity/duplicate preflight; exact source checkout and blob identity verification; nine regression tests; stdout/test count/exit code capture; branch-restricted runner and persistence evidence.  
**Rejected / not claimed:** NSE membership PASS; Full-Universe Ledger completion; 200-session acceptance; production integration.  
**Next action:** stop test-suite repetition. Resume only when the authentic 20-Nov-2026 NSE active/eligible membership snapshot and its original provenance receipt are supplied or located from a new exact source reference. Then perform only the bounded one-cutoff evidence intake/QA.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or paid API. No production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engines A–E changes. No PR merge or production integration. GCR/63-country cohort remains PAUSED and preserved.
