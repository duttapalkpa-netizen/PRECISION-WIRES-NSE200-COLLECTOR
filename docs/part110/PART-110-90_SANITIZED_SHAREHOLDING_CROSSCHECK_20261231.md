# PRECISION-WIRES V11.3 — PART-110/90
Date: 2026-12-31 (IST)
Record type: Sanitized issuer shareholding cross-check and event-classification correction
Cost: INR 0

## Mandatory continuity preflight
- Live Main Continuity Ledger path: docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md; blob SHA-1 5e877839892968a1bc45bb8e153ed35563fa5511; visible tail Part-62.
- Live permission register path: config/permissions/nse_research_permission.json; blob SHA-1 ef9df10bd657a27adca5735e6e30a6572a2a5881; decision BLOCKED; approval provenance UNVERIFIED; issuer, authorized entity, datasets, purposes, retrieval modes and effective dates unset.
- Part-89 sanitized event timeline fetched and reviewed from branch research/part110-89-sanitized-event-timeline-20261231; commit 370598357bae0ec977660420b240e991b1da102a.
- Library search reviewed current completion register and recent Part-82/67 reports; earlier PASS findings reused. G0, PIT, MII, ISIN continuity and data-admission gaps remain open.
- Repository remains PUBLIC. This branch contains sanitized provenance and classification only; no proprietary strategy details or candidate-specific trading signals.

## New official-source evidence
- NSE Corporate Filings — Shareholding Patterns page for HINDOILEXP shows the 30-SEP-2026 shareholding pattern submitted 21-OCT-2026.
- Displayed categories: Promoter & Promoter Group 0%; Public 100%; employee trusts 0%.
- Source page: https://www.nseindia.in/companies-listing/corporate-filings-shareholding-pattern?symbol=HINDOILEXP
- This is a quarter-end shareholding-pattern summary. It does not establish the identity/category/beneficial ownership of a separate alleged 13-Nov individual/PAC disclosure and does not prove that no subsequent acquisition or disclosure occurred.

## New reproducible event-classification correction
- Part-89 had a third-party-index lead describing a 13-Nov stake filing and an underlying 09-Oct transaction, but the primary NSE archive ZIP was inaccessible and its bytes/content were not inspected.
- The 30-Sep NSE shareholding pattern is a verified official baseline, not the primary evidence for the 13-Nov event.
- Therefore the lead must not be labelled a verified promoter-stake increase. Classification is narrowed to: unverified individual/PAC stake-disclosure lead pending inspection of the primary filing and its category/transaction details.
- This corrects the event taxonomy and prevents an unsupported promoter-category inference. It is not a price-prediction accuracy gain or causal claim.

## HOLD / execution boundaries
- Primary NSE filing bytes/content for the alleged 13-Nov disclosure: HOLD.
- Full issuer corporate-action/ex-date sweep across the observation window: HOLD; no absence claim.
- PIT/ISIN admission, MII population membership and lawful raw-data processing: HOLD.
- G0 remains BLOCKED / approval provenance UNVERIFIED. No NSE download, endpoint probing, scraping, raw archive processing, workflow dispatch, simulation, backtest, production change, merge or spend.
- No stock candidate, matured outcome, precision/recall or predictive-accuracy improvement is claimed.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E, CORE-672 (56 x 12), IPO-PLX V2 and separate GCR unchanged. Main backtest and export gates remain separate and unapproved.

Decision: PART110_90_OFFICIAL_HINDOILEXP_Q2_SHAREHOLDING_BASELINE_VERIFIED__ALLEGED_STAKE_EVENT_RECLASSIFIED_UNVERIFIED_INDIVIDUAL_PAC_LEAD__PRIMARY_FILING_HOLD__G0_BLOCKED__NO_BACKTEST__INR0
