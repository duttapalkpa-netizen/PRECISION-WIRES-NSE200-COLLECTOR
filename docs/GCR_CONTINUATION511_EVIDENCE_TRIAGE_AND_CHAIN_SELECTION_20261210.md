# GCR C511 — Evidence Triage & Chain Selection
Date: 2026-12-10 (Asia/Kolkata)
Research verification: 97
Status: COMPLETE — NO_QUALIFIED_CHAIN
Scope: Reuse C425, C457, C489 and C506–C508; select at most one chain for C512–C514. Research-only, ₹0.

## 1. Decision
**NO_QUALIFIED_CHAIN.** No candidate currently passes the combined minimum evidence gates for an end-to-end chain. The Chile copper / Codelco–Kutch Copper / ADANIENT path is the stronger *research lead* on official issuer-linkage quality, while the UAE crude / HPCL–IOC–BPCL path has more reported cargo-purchase detail. Neither is qualified for progression as a fully evidenced chain. C512 must not start on an assumed selection; first obtain a new admissible evidence item that closes the transaction/issuer-origin gap.

This is a fail-closed evidence decision, not a finding that either commercial relationship does not exist. UNKNOWN is neither PASS nor FAIL.

## 2. Reused evidence — Chile copper → KCL → ADANIENT
- C425 pair QA is reused, not repeated: Chile import 282/282 and export 2,713/2,713 matched rows; strict-HS8 coverage remains partial (259/282 import; 2,628/2,713 export), with non-HS8 source strings retained.
- C425 FY2025-26 Library snapshot: India imports from Chile USD5,034.866m; copper-product basket USD2,382.752m (47.33%); HS26030000 copper ores/concentrates USD2,199.478m. Original TIA filter receipt, authenticated extraction timestamp/timezone and effective HS mapping vintage remain UNKNOWN; these are not fully source-certified.
- Official Codelco disclosures establish a copper-concentrate supply relationship with Kutch Copper Ltd (KCL), an Adani Enterprises subsidiary. Contract tonnes/value, source allocation, shipment schedule and Chile/Codelco share of KCL feedstock are undisclosed.
- C457 official AEL Q2/H1 FY27 reporting establishes Copper segment business materiality (Q2 revenue ₹14,843cr, EBITDA ₹1,283cr, sales 80.6 KT; H1 Copper EBITDA ₹2,033cr). It does not split Chile-origin or Codelco-specific contribution.
- C458 reports KCL overall procurement cover of 70–80% based on management comments reported by Economic Times; this is not a Chile/Codelco allocation.
- C506 Kaburkaala MoU is an exploration-stage catalyst, not a producing mine, shipment contract or committed output. C506–C507 market response relied partly on secondary price/index/commodity diagnostics; no causal response established.
- C508 captured zero official raw source payload bytes for the required event window; NSE CM-UDiFF, Nifty50/Nifty Metal CSV, FBIL CSV and official LME dated payload/hash remain missing. Adjusted event study and abnormal-volume baseline were not run.

## 3. Reused evidence — UAE crude → HPCL / IOC / BPCL
- C489 reuses UAE FY2025-26 HS8 27090010 national aggregate: 27,316,298,328 kg / USD15,117,320,080. This is not allocated to any Indian issuer.
- C489 records secondary reporting of completed UAE-grade purchase/delivery arrangements: HPCL 4m barrels Murban for Aug-2026 delivery; HPCL 3m barrels Murban (2m BP, 1m PetroChina) for early-Oct delivery; IOC 2m barrels Upper Zakum through ADNOC's 29-Jul-2026 tender for end-August loading; other Murban reports have incomplete volume/supplier splits. BPCL historical Upper Zakum cargo is also secondary reporting.
- These are not issuer-primary procurement disclosures. UAE-specific issuer-primary quantities, importer-level allocation and TIA extraction receipt remain UNKNOWN / NOT_CAPTURED. BPCL Murban tender-seeking is intent only, not a completed cargo.
- C489's stock-event work reuses C485 descriptive index-relative calculations; it is not a causal estimate. One IOC report timestamp timezone remains unresolved. C488's HOEC issuer-primary 417,000-barrel transaction is domestic/offshore B-80, explicitly NOT UAE-origin, and cannot be substituted.
- No end-to-end identifier linkage (contract/award → nomination/lifting → vessel/B/L → India discharge/refinery receipt) is established in C489.

## 4. Comparative gate matrix
| Gate | Chile copper / ADANIENT | UAE crude / refiners |
|---|---|---|
| Official national trade / commodity context | PARTIAL: Library HS8 QA; TIA receipt/vintage unresolved | PARTIAL: national HS8 aggregate; TIA receipt unresolved |
| Named Indian listed issuer linkage | PASS at subsidiary/parent relationship; country-specific financial attribution UNKNOWN | PARTIAL: issuer cargoes mostly secondary; issuer-primary UAE procurement UNKNOWN |
| Binding transaction / achieved shipment linkage | PARTIAL: Codelco supply relationship disclosed; tonnes, cargo and delivery not proven | PARTIAL: secondary reports of purchases/delivery windows; no primary cargo-chain identifiers or refinery receipt |
| Accepted official raw stock/index/commodity panel | NOT_ACCEPTED: C508 raw bytes captured = 0 | NOT_ESTABLISHED in C489 for a complete UAE event panel; C485 descriptive calculations only |
| Event timestamp / uncontaminated baseline | PARTIAL: Codelco release exact time unknown; 11-Nov close may be contaminated | PARTIAL: IOC 29-Jul timezone unresolved; event windows descriptive |
| Measurable, defensible H+1/H+3/H+5 impact | NOT_VALIDATED; no adjusted study | NOT_VALIDATED; no causal design |

## 5. Selection rationale and single gating outcome
Chile is the stronger *lead for further investigation* because Codelco's official disclosure directly names KCL and KCL's parent is NSE-listed ADANIENT, with official parent Copper segment materiality. UAE has more specific reported cargo quantities, but those are secondary reports and do not establish issuer-primary procurement or cargo-to-refinery receipt.

However, the minimum chain-selection gates require binding transaction/achieved shipment linkage and accepted official market-data evidence with defensible timestamps. Neither candidate meets those gates. Therefore no chain is selected for C512, and no candidate is promoted to PASS or treated as a trade signal.

**Primary blocker for sprint progression:** no candidate has a complete, independently traceable issuer-specific transaction/shipment record that can be joined to an accepted official event-window market panel. This is a compound evidence gap; do not disguise it as one isolated missing CSV.

## 6. C511 acceptance
- Existing reports/ledger/queue/registry reviewed: PASS.
- Previously accepted HS8 and issuer-segment work reused without duplication: PASS.
- Chile vs UAE evidence classes and gaps compared: PASS.
- One qualified chain selected: NO.
- Final C511 outcome: **NO_QUALIFIED_CHAIN**.
- C512–C514: HOLD pending new evidence; C515 will record the overall verdict within the approved five-phase sprint.
- No new source acquisition, workflow dispatch, production change, cohort change or selector change performed.

## 7. Continuity / invariants
₹0; free official sources only; no paid APIs, subscriptions or external contact. No synthetic rows, fabricated timestamps, guessed mappings, forward-fill, look-ahead or issuer allocation from national totals. UNKNOWN neither PASS nor FAIL. Fixed-63 cohort unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.

## 8. Source records reused
- C457: `docs/GCR_CONTINUATION457_RESEARCH_VERIFICATION83_PART1_CHILE_COPPER_ISSUER_FINANCIAL_MATERIALITY_20261205.md`
- C458: `docs/GCR_CONTINUATION458_RESEARCH_VERIFICATION83_PART2_CHILE_COPPER_PROCUREMENT_COVER_AND_KCL_EXPOSURE_20261205.md`
- C489: `docs/GCR_CONTINUATION489_COMPANY_LEVEL_TRADE_EVIDENCE_LEDGER_20261208.md`
- C506: `docs/GCR_CONTINUATION506_CHILE_COPPER_ADANIENT_EVENT_MARKET_IMPACT_AUDIT_20261209.md`
- C507: `docs/GCR_CONTINUATION507_CHILE_COPPER_ADANIENT_CROSS_MARKET_RELATIVE_RETURN_RECONCILIATION_20261209.md`
- C508: `docs/GCR_CONTINUATION508_CHILE_COPPER_OFFICIAL_RAW_MARKET_DATA_ACQUISITION_GAP_AUDIT_20261209.md`
- C425 pair-QA and supply-chain findings are preserved in C457/C458 and the master ledger; no pair QA repeated.
