# GCR C512-E — Codelco-Specific Procurement Allocation / Final Gate
Date: 2026-12-10 (Asia/Kolkata)
Research verification: 103
Status: BLOCKER CONFIRMED — Codelco-specific allocation remains UNKNOWN; C512 NOT_ACCEPTED.
Scope: final bounded C512 supplier-allocation check. Reuse C512-B qualitative supplier relationship, C512-C shipment search, and C512-D aggregate procurement evidence. Do not repeat accepted checks or start C513.

## 1. Continuity preflight
Re-read current Master Continuity Ledger, GCR Priority Queue and C512-D report. C511 NO_QUALIFIED_CHAIN remains controlling. C512-C has no Codelco-specific tonnes/grade/contract period or shipment identifier. C512-D has issuer-primary aggregate KCL procurement coverage but no named supplier split.

## 2. Primary-source checks and findings
A. AEL official Q2 FY27 earnings-call transcript (28-Oct-2026):
https://www.adanienterprises.com/-/media/project/enterprisesv1/investors/investor-downloads/earnings-call-transcripts/ael_q2fy27earningscall_transcript.pdf
At PDF pages 12–13, management states approximately 50%–60% of KCL's requirement is tied up on a long-term basis and another approximately 20% contracted short-term. The transcript does not name Codelco or allocate either procurement bucket among suppliers. The 12%–15% figure is copper-tube JV offtake assurance, not raw-material procurement. Thus it cannot be used as Codelco procurement share.

B. Codelco official 1-Apr-2025 release:
https://www.codelco.com/maximo-pacheco-se-reunio-con-el-presidente-del-grupo-adani-en-india-y
Confirms Codelco agreed to supply concentrates to KCL starting in 2025, but publishes no volume, grade, tenor, value, pricing/delivery terms or shipment identifier.

C. Codelco official 11-Nov-2026 exploration MoU:
https://www.codelco.com/en/prensa/2026/codelco-y-grupo-adani-firman-mou-para-avanzar-en-una-alianza
This concerns an exploration alliance at Kaburkaala; it is not proof of production, offtake tonnage or delivered cargo.

D. Adani official 12-Nov-2026 Kaburkaala release:
https://www.adani.com/newsroom/media-releases/adanis-kutch-copper-and-chiles-codelco-sign-strategic-mou-for-exploration-of-kaburkaala-project
Describes potential exploration partnership, not supplier allocation or achieved shipment.

E. Adani official 6-Nov-2025 Caravel Minerals MoU:
https://connect.adani.com/media/2025/nov25/ael2/
This is a separate potential Australian supply route. The announcement describes a non-binding MoU and framework to negotiate a possible life-of-mine offtake for up to 100% of Caravel project concentrate output, with estimated payable copper of about 62,000–71,000 tonnes annually in early years. This is not Codelco supply, not a current delivered volume, and not a binding executed offtake. It demonstrates that aggregate procurement coverage cannot be assigned to Codelco without named supplier-level allocation.

F. Caravel 2026 annual report:
https://investors.caravelminerals.com.au/announcements/jznpYp-annual-report-to-shareholders
Confirms Caravel remains pre-revenue and the KCL MoU remains non-binding / under commercial development. It is not evidence of current supply or Codelco procurement.

## 3. Final C512-E evidence matrix
| Question | Result | Status |
|---|---|---|
| Does Codelco publicly confirm supply relationship with KCL? | Yes, from 2025 | PRIMARY QUALITATIVE PASS |
| Does AEL disclose KCL aggregate procurement coverage? | 50–60% long-term + another 20% short-term | PRIMARY AGGREGATE PASS |
| Does AEL identify Codelco's share of that coverage? | No supplier allocation | UNKNOWN |
| Codelco contracted/delivered tonnes | Not disclosed | UNKNOWN |
| Codelco concentrate grade/specification | Not disclosed | UNKNOWN |
| Codelco contract duration/value/pricing/delivery basis | Not disclosed | UNKNOWN |
| Codelco shipment / vessel / B/L identifier | Not found | NOT_FOUND |
| Chile export → India import/discharge → KCL receipt chain | Not found | NOT_FOUND |
| Caravel potential offtake | Separate non-binding Australia project MoU | NOT Codelco evidence |

## 4. Final gate decision
- C512-E supplier-allocation search: COMPLETE; no Codelco-specific allocation found in the reviewed public primary disclosures.
- C512 qualitative relationship: PASS.
- C512 aggregate KCL procurement coverage: PASS (issuer-primary aggregate only).
- C512 Codelco-specific quantitative exposure: UNKNOWN / NOT_FOUND.
- Overall C512 phase: NOT_ACCEPTED; blocker is not a failure of the search process but an absence of public supplier-level detail.
- C511 NO_QUALIFIED_CHAIN remains controlling.
- C513 HOLD: no Codelco-specific contract/cargo/production identifier chain. Do not advance to cargo validation on aggregate coverage alone.
- C514 HOLD: C508 official raw NSE/index/commodity/FX payload acceptance gaps remain.
- C515 not started. No stock-impact causality, event-study acceptance or predictive-lift claim authorized.

## 5. Progress Log
Completed:
- Re-read current ledger, queue and C512-D report.
- Read the exact AEL official Q2 FY27 transcript at the procurement Q&A (PDF pp. 12–13).
- Rechecked Codelco official supply announcement and separate 2026 exploration MoU.
- Checked Adani's separate Caravel non-binding offtake MoU and Caravel 2026 annual report to prevent supplier conflation.
- Closed the bounded C512-E allocation search and documented the final blocker.
Rejected:
- Assigning KCL's 50–60% long-term or 20% short-term aggregate coverage to Codelco.
- Treating Caravel's potential Australian offtake as a Codelco supply or current shipment.
- Treating exploration MoUs as production/offtake/cargo evidence.
- Inferring tonnes, grade, contract value or shipment IDs.
Next:
- C512 remains NOT_ACCEPTED unless new dated issuer/counterparty-primary disclosure provides Codelco supplier allocation or official Codelco-specific shipment identifiers.
- C513 must not start under the current NO_QUALIFIED_CHAIN gate. Do not proceed to C514 while C508 raw-market payload gaps remain.

## 6. Fixed controls
₹0; free official/public sources only; no paid APIs, synthetic data/timestamps, guessed mapping, forward-fill, look-ahead or external contact. Fixed 63-country cohort unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, merge or production integration.
