# GCR Continuation 305 — CCIL Data Sharing Policy and automated-collection Terms gate
Date: 28-Nov-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Scope: legal/permission boundary for the already user-uploaded CCIL FX-Clear files; no new data acquisition.

## Preflight / duplicate prevention
- Re-read the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, immutable 63-country Q2-2026 matrix, Library Mother File Continuations 1–53, and C303/C304 CCIL reports.
- C303's five raw CSV hashes, row counts, duplicate groups, invalid-price counts, coverage observations, and C304's IFN300 cancellation findings were reused; no repeated materialization, row scan, deduplication, OHLC, IMF query, cohort rebuild or country-matrix change.
- Selected the unresolved official terms/licensing gate before any proposed recurring or automated use of CCIL data.

## First-party policy evidence
### CCIL Data Sharing Policy, October 2025
Official PDF: https://www.ccilindia.com/documents/d/ccil/ccil_datasharing_policy_oct25
- The policy says it applies to non-confidential data in the Forex Settlement Segment, including USD-INR (p.5; lines 124–135).
- Public website visitors may use website data for non-commercial purposes; the policy discourages extracting it using data-streaming methods (p.5; lines 136–157).
- Non-commercial users are described as entities requiring data for research/internal analysis or other permitted non-commercial purpose. Such access is generally one-time/bespoke/ad-hoc; further re-dissemination or redistribution in any form is not permitted; data use must be acknowledged/cited (p.7; lines 225–229).
- Non-commercial users seeking data are required to submit a Data Undertaking. A formal request/data form and approval by CCIL's Appropriate Authority precede signing the Undertaking (p.7; lines 230–246).
- Policy states data requestors may not use data, in whole or part, to create a financial index or financial instruments unless stated in the agreement or otherwise (p.9; lines 255–267).
- The policy's definition of Non-Commercial User includes accredited academic institutions, academia, not-for-profit institutions/entities, researchers and students (p.10; lines 328–334). The user's project classification is not assumed by this audit.

### CCIL Website Terms of Use
Official PDF: https://dr.ccilindia.com/documents/d/ccil/terms-of-use
- Terms apply to users of CCIL website content/services (p.1; lines 3–7).
- Commercial use of website content is prohibited without express written consent (p.2; lines 41–45).
- Terms explicitly prohibit systematic or automated data collection activities, including scraping, data mining, data extraction and harvesting (p.2; lines 62–64).
- Terms say content not available in downloadable form shall not be copied, scraped, modified, reproduced, uploaded, disseminated, hyperlinked, stored, broadcast, transmitted, displayed or used (p.3; lines 81–90).
- Terms say CCIL may monitor access and may deny access for violations (p.2; lines 68–75).

### Cross-check: public page disclaimer
CCIL Forex Trading Summary and other public data pages display: CCIL does not authorize commercial use of website data without written permission.
- Forex Trading Summary: https://www.ccilindia.com/forex-trading-summary
- FX-Clear page: https://www.ccilindia.com/en/fx-clear

## Adjudication / project boundary
| Proposed use | Evidence-based status |
|---|---|
| One-off non-commercial research use of publicly downloadable CCIL data | Policy permits non-commercial website use in principle, subject to disclaimers and other terms; classification and exact conditions must be respected |
| Formal non-commercial bespoke data request | Undertaking + formal request + approval are required by the policy |
| Re-distribution/re-dissemination of supplied non-commercial data | Prohibited by policy |
| Use to create a financial index or financial instrument | Prohibited unless explicitly stated in agreement or otherwise |
| Systematic/automated collection from CCIL website | Prohibited by published Website Terms; no scraper, streaming collector, scheduled downloader or automated extraction may be built/run against CCIL website |
| Commercial use | Express written consent / applicable agreement required |
| Manual analysis of the five already user-uploaded CSVs | No new permission conclusion is made here; their provenance, the exact acquisition route, user's end-use classification and any undertaking/approval are not evidenced in this repository audit |

## Decision
- A public download link is not blanket permission for automated acquisition, redistribution, commercial use, or index creation.
- The CCIL automated-collection route is now explicitly CLOSED / NOT_ADMISSIBLE under the published Terms of Use unless CCIL supplies a different written authorization or applicable agreement.
- Do not build or execute any scraper, API poller, scheduled CCIL downloader, streaming extraction, bulk crawling or unattended re-acquisition. Do not attempt to bypass rate limits, access controls, or website restrictions.
- Do not redistribute the uploaded CCIL CSVs or publish row-level extracts. Do not build a financial index from these data unless an applicable agreement explicitly permits it.
- C303's raw files remain unchanged and preserved as user-provided evidence; this report does not certify the user's prior download route or legal classification. No new data was downloaded.
- Quantity unit, Trade Price semantics, public CSV stable trade ID, cancellation-row mapping and dedup policy remain NOT_ESTABLISHED. No dedup, no OHLC, no GCR production admission.
- Country matrix unchanged; cross-cutting source permission gate only.

## Exact next admissible action
- Before any further CCIL-specific use beyond the existing local evidence, establish whether the project use falls within CCIL's permitted non-commercial category and whether the applicable undertaking/approval requirements have been met. No external contact is initiated by this audit.
- Unless the user explicitly approves external contact and the request is properly prepared, do not contact CCIL.
- In parallel, prioritize a distinct official USD/INR source with explicit reusable terms and machine-readable historical coverage, rather than trying another CCIL website extraction route. Do not assume RBI DBIE/FBIL is automatically reusable; assess each source's own terms separately.

## Invariants
₹0 spend; no paid datafeed/subscription; no external contact without explicit approval; no CCIL automated extraction; no data redistribution; no unsupported schema inference; UNKNOWN is neither PASS nor FAIL. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0 and all production logic unchanged.

## Sources
- CCIL Data Sharing Policy, October 2025: https://www.ccilindia.com/documents/d/ccil/ccil_datasharing_policy_oct25
- CCIL Terms of Use: https://dr.ccilindia.com/documents/d/ccil/terms-of-use
- CCIL Forex Trading Summary: https://www.ccilindia.com/forex-trading-summary
- CCIL FX-Clear: https://www.ccilindia.com/en/fx-clear
