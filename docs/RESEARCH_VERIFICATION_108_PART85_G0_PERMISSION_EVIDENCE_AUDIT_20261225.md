# Research Verification 108 — Part-85 G0 Permission Evidence Audit (25-Dec-2026)

**Priority:** 100/100  
**Branch:** `research/part85-g0-permission-evidence-audit-20261225`  
**Base:** `main` at `ff6a9c9c4696c5bbfa566479198089541a698ff9`  
**Decision:** `PART85_G0_PERMISSION_NOT_ESTABLISHED__NO_EXTERNAL_CONTACT_OR_NSE_DATA_ACCESS__OFFLINE_EVIDENCE_AUDIT_COMPLETE`

## 1. Mandatory continuity preflight
- Re-read the current main Master Continuity Ledger; blob SHA-1 `11b9fd5573e0d916af30bb530b3f3f8d1a4235a2`.
- Reused Part-23 permission clarification package and the Part-83 exact-session/PIT audit. Part-83 corrected labels and tests were not rerun.
- Reused Part-84 G0 status from the current conversation: clarification draft is prepared but NOT SUBMITTED; project-specific written permission is not established.
- Historical Part-85 entries under Research Verification 106/107 were not treated as the current Research Verification 108 Part-85 task. The old Part-85 producer-shadow and symbol-transition work is not repeated.

## 2. Evidence audit performed
- Repository main ledger and Part-23 clarification package were inspected.
- Connected mailbox search was run for:
  - messages addressed to `nseri@nse.co.in`;
  - sent messages addressed to NSE domains;
  - messages from NSE domains containing permission / “Data for Research” terms.
- No matching project-specific clarification submission, NSE response, written permission, licence, agreement, fee waiver, or approval scope was returned by those searches.
- Ordinary NSE investor/trading notifications were not accepted as permission evidence.
- The Part-23 document explicitly labels its email/form narrative **NOT SUBMITTED** and requires the user's approval before external contact.

## 3. G0 acceptance matrix
| Gate | Evidence required | Current status |
|---|---|---|
| Applicant eligibility | Truthful individual/institutional eligibility and any required accreditation | UNKNOWN / NOT ESTABLISHED |
| Intended use | Written confirmation that this trading-oriented stock-momentum research and strategy evaluation are permitted | BLOCKED |
| Simulation/backtesting | Explicit written permission covering historical simulation/backtesting | BLOCKED |
| Dataset scope | Exact approved NSE datasets, segments, fields and date range | BLOCKED |
| Access mode | Permission for manual or automated retrieval, as applicable | BLOCKED |
| Retention and derived outputs | Written rules for private raw-file retention, hashes, derived metrics and deletion | BLOCKED |
| Public repository | Explicit permission for any public redistribution; default remains NO | BLOCKED |
| Cost | Written confirmation of ₹0 access / waiver for the precise scope | UNKNOWN |
| Approval validity | Issuer-authenticated written response, conditions, effective dates and expiry | NOT ESTABLISHED |

**G0 result:** `BLOCKED_NOT_ESTABLISHED`. A prepared draft, a public download link, a generic NSE investor email, or a sent request would not itself constitute permission.

## 4. No-go boundary
- No email or form was sent; no external contact was made.
- No NSE login, data download, automated collection, endpoint probe, raw MII processing, simulation or backtest was performed.
- No fee, paid API or licence was incurred; ₹0.
- No production code, workflow, selector, ranking, Engine A–E, CORE-672, IPO-PLX V2 or GCR component was changed.
- No stock pick or 2%–20% performance claim is validated by this task.

## 5. Next mandatory dependency
The Part-23 clarification draft remains the controlled submission artifact. External submission requires the user's explicit authorization and accurate applicant details. After any reply, independently verify issuer authenticity and the exact intended-use, simulation, dataset, retrieval, retention, public-sharing, cost, effective-date and expiry scope before changing G0. If written permission is refused, absent, ambiguous or too narrow, retain BLOCKED/UNKNOWN and exclude the affected data use.

Only after G0 passes may the project proceed to permitted original NSE raw-file receipts, publication-vintage and per-file SHA-256 verification, dated PIT membership, session-wise SYMBOL+SERIES+ISIN continuity, and then the fixed rolling backtest with fully matured H+1/H+3/H+5 outcomes.

## 6. Invariants
No synthetic data, guessed mappings, proxy substitution, fabricated timestamps, forward-fill, look-ahead or third-party mirror substitution. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.

**Scope of completion:** The offline G0 evidence audit is complete. G0 itself, NSE data acquisition, PIT/ISIN acceptance, matured backtest and final research acceptance remain BLOCKED/NOT_VALIDATED.
