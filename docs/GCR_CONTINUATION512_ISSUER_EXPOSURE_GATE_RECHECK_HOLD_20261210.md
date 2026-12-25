# GCR C512 — Issuer Exposure Gate Recheck
Date: 2026-12-10 (Asia/Kolkata)
Research verification: 98
Status: HOLD — C512 NOT OPENED; NO NEW QUALIFYING ISSUER-PRIMARY EVIDENCE
Scope: Bounded precondition recheck after C511 NO_QUALIFIED_CHAIN. This is not a C512 phase completion and does not override the C511 stop rule.

## 1. Continuity preflight
Re-read the current GitHub Master Continuity Ledger, GCR Master Priority Queue, C511 report and C489 company-level evidence ledger. Reused C425/C457/C458/C489/C506–C508 and the Library file GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv. No prior HS8 pairing, issuer-segment extraction, event-return calculation or raw market-file QA was repeated.

C511 remains controlling: NO_QUALIFIED_CHAIN; C512–C514 HOLD until a new admissible item closes the issuer-specific transaction/shipment gap. The approved sprint explicitly says not to start C512 without C511 qualification.

## 2. Library read-back
- GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv exists in Library (10,769 bytes). It contains 9 rows (3 event IDs × 3 listed stocks) covering BPCL, IOC and HINDPETRO against NIFTY50 and NIFTY ENERGY at H+1/H+3/H+5.
- Events represented: HPCL UAE Murban report 11-Jun-2026; IOC Upper Zakum report 29-Jul-2026; HPCL Murban tender report 13-Aug-2026.
- The dataset's own calculation note says adjusted metrics are stock return minus same-window NSE index return and are descriptive, not causal. IOC 29-Jul event time is DATE_ONLY_TIMEZONE_UNRESOLVED.
- This is an event-return panel, not a new issuer-primary purchase contract, cargo nomination, bill of lading, vessel arrival, discharge or refinery receipt. It cannot close the C511 transaction/issuer-origin gap.

## 3. New bounded official-source check
### Chile copper / KCL / ADANIENT
- Adani/Codelco official release dated 12-Nov-2026 confirms a Kaburkaala strategic exploration MoU; it describes potential exploration partnership, not achieved production, a cargo, or a binding offtake quantity.
- Adani's official CARE rating release (Oct-2026) says KCL has medium-to-long-term agreements with global suppliers covering a substantial portion of copper concentrate needs. It does not name Chile/Codelco suppliers, country allocation, tonnes, value, contract dates, or cargo identifiers.
- Therefore KCL general supplier-cover evidence does not create Chile-specific issuer exposure or a traceable Codelco cargo.

### UAE crude / HPCL / IOC / BPCL
- HPCL's official International Trade page describes its crude procurement and ship-chartering functions but does not identify the reported 2026 UAE cargo transactions, quantities, seller, vessel, or refinery receipts.
- IOC's official Import/Export page describes tender-based import procurement; no specific UAE grade purchase/cargo/receipt is disclosed on that page.
- IOC's 2025-26 Annual Report states refineries processed 275 crude grades from 48 countries, but this broad diversification statement does not identify UAE-origin volumes or allocate them to the cited Murban/Upper Zakum transactions.
- The previously logged HPCL/IOC/BPCL UAE purchase quantities remain secondary-source evidence as classified in C489. No new issuer-primary UAE-specific contract, award, nomination, B/L, vessel, discharge or refinery receipt was located in this bounded check.
- HOEC's issuer-primary 417,000-barrel B-80 supply to HPCL remains domestic/offshore and is not UAE-origin; it cannot be substituted.

## 4. Gate result
| Required C512 field | Chile / KCL | UAE / refiners |
|---|---|---|
| Named listed issuer / subsidiary | VERIFIED | Named buyers reported; issuer-primary purchase not found |
| Commodity / grade | Copper concentrate | Murban / Upper Zakum in secondary reports |
| Buyer / seller | Codelco–KCL supply relationship disclosed | Seller/buyer in secondary reports; primary contract absent |
| Dated binding transaction evidence | NOT_CAPTURED at shipment/contract quantity level | NOT_CAPTURED issuer-primary |
| Issuer-specific volume/value | UNKNOWN | UNKNOWN / secondary reports only |
| Origin allocation | Chile share UNKNOWN | UAE importer allocation UNKNOWN |
| Cargo identifiers / receipt | NOT_LINKED | NOT_LINKED |

**Decision: C512 HOLD — NOT_STARTED.** No evidence gate has been promoted. C511 remains NO_QUALIFIED_CHAIN. Do not proceed to C513 or C514.

## 5. Exact reopening trigger
Reopen C512 only when a new public, issuer-primary or counterparty-primary dated record establishes the named issuer/subsidiary, commodity/grade, seller/buyer, binding transaction or achieved purchase, and quantity/value or a traceable contract/tender identifier. For C513, follow the identifier into nomination/lifting, B/L/vessel, India discharge and refinery receipt (or actual achieved production where applicable).

C514 remains separately gated on accepted official raw stock/index/commodity/FX payloads, retrieval timestamps, original bytes, SHA-256 and schema/row QA.

## 6. Acceptance and invariants
- Continuity / duplicate-prevention preflight: PASS.
- Library event-panel read-back: PASS.
- New official-source precondition check: COMPLETE.
- New qualifying issuer-primary transaction evidence: NOT_FOUND.
- C512 phase acceptance: NOT_STARTED / HOLD (not PASS, not FAIL).
- C511 selection status: NO_QUALIFIED_CHAIN unchanged.
- ₹0; no paid APIs, external contact, synthetic data, guessed mappings, fabricated timestamps, forward-fill or look-ahead.
- Fixed-63 cohort, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.

## 7. Sources checked
- Adani official Kaburkaala MoU, 12-Nov-2026: https://connect.adani.com/media/2026/nov26/adanis-kutch-copper-and-chiles-codelco-sign-strategic-mou-for-exploration-of-kaburkaala-project-in-chile/
- Adani official CARE rating release, Oct-2026: https://www.adani.com/investors/-/media/Project/Enterprises/Investors/CARE_AEL_Oct2026.pdf
- HPCL official International Trade: https://www.hindustanpetroleum.com/hp-international-trade
- HPCL official Procurement: https://www.hindustanpetroleum.com/purchase-procurement
- IndianOil official Import/Export: https://www.iocl.com/import-export
- IndianOil Annual Report 2025-26 supply-chain reliability: https://www.iocl.com/uploads/Integrated-Annual-Report-2025-26/corporate-overview/stakeholder-engagement.html
- Existing Library panel: GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv
- Controlling decision: docs/GCR_CONTINUATION511_EVIDENCE_TRIAGE_AND_CHAIN_SELECTION_20261210.md
