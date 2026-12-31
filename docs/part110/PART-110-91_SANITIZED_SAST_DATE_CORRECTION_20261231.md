# PRECISION-WIRES V11.3 — PART-110/91
Date: 2026-12-31 (IST)
Record type: Sanitized SAST filing-date discrepancy and corporate-action boundary audit
Cost: INR 0

## Continuity preflight
- Main Master Continuity Ledger live path: docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md; blob SHA-1 5e877839892968a1bc45bb8e153ed35563fa5511; visible tail Part-62.
- Live G0 permission register: config/permissions/nse_research_permission.json; blob SHA-1 ef9df10bd657a27adca5735e6e30a6572a2a5881; decision BLOCKED; approval provenance UNVERIFIED; authorization scope fields unset.
- Part-90 report read back from research branch; commit 9662dcade4779e30b177558ad7aeef593fafadbd.
- Library search reviewed Part-110/49 completion register, Part-110/82 priority reset, Part-110/67 official NSE recheck and relevant prior MII/PIT records. Prior PASS reused.
- Repository is PUBLIC. Only sanitized QA/provenance is recorded here.

## New evidence and correction
- Part-89 carried a secondary-index lead describing a HINDOILEXP SAST/stake disclosure on 13-Nov-2026, with an underlying transaction date of 09-Oct-2026.
- A fresh secondary index result describes the same issuer/acquirer group and Regulation 29(2) SAST disclosure as dated 22-Oct-2026, again describing an acquisition of 120,000 shares on 09-Oct-2026 and cumulative holding 8.14%.
- The two secondary date descriptions conflict (13-Nov vs 22-Oct). Neither is a primary NSE filing document. Therefore no filing date is accepted as verified; Part-89's 13-Nov date is downgraded from event-date assumption to disputed index metadata.
- Official NSE shareholding-pattern page shows 30-Sep-2026 promoter/promoter-group 0%, public 100%, employee trust 0%, submitted 21-Oct-2026. This is a quarter-end classification baseline, not the primary SAST notice and does not identify the acquirer/PAC category.
- Official NSE prior-intimation filing for HINDOILEXP reports board meeting date 06-Nov-2026, with financial results agenda and trading-window closure 01-Oct through 08-Nov. This independently confirms the result-board event date, not the SAST filing date.

## Reproducible event-time correction
- Underlying transaction date (09-Oct) and exchange filing/dissemination date are separate event-time fields.
- The filing date cannot be assigned from conflicting secondary index metadata.
- No SAST trigger-date, disclosure receipt-time or market-session classification is accepted until the primary NSE/BSE filing is retrieved and inspected.
- Accuracy improvement: prevents incorrectly anchoring a stake-disclosure event to 13-Nov and prevents treating transaction date as public-disclosure date. No predictive-price accuracy gain is claimed.

## Corporate-action sweep boundary
- Searches of official NSE indexed results did not yield a complete issuer-specific corporate-action/ex-date register for HINDOILEXP, MFSL and BANKINDIA across the 13–20 Nov 2026 observation window.
- A BANKINDIA dividend circular found in official NSE results refers to 29-May-2026, outside the window; it does not establish the absence of other actions during the window.
- HINDOILEXP Q2 result board date 06-Nov is prior to the observation window; not an ex-date.
- MFSL/BANKINDIA complete window-specific corporate-action coverage remains unverified. No absence claim is made.

## HOLD / execution boundary
- Primary SAST filing and exact exchange receipt/dissemination timestamp: HOLD.
- Full official corporate-action/ex-date sweep for all three issuers: HOLD.
- G0 remains BLOCKED / approval provenance UNVERIFIED. No NSE download, endpoint probing, raw processing, workflow dispatch, simulation, backtest, production change, merge or spend.
- No PIT admission, MII population, stock outcome or predictive performance metric is promoted.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E, CORE-672 (56 x 12), IPO-PLX V2 and separate GCR unchanged. Main backtest and export gates remain separate and unapproved.

Decision: PART110_91_SECONDARY_SAST_DATE_CONFLICT_IDENTIFIED__13NOV_DATE_DOWNGRADED_UNVERIFIED__PRIMARY_FILING_HOLD__CORPORATE_ACTION_SWEEP_INCOMPLETE__G0_BLOCKED__NO_BACKTEST__INR0
