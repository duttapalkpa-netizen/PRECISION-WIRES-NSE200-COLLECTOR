# PRECISION-WIRES V11.3 — PART-110/92
Date: 2026-12-31 (IST)
Record type: SAST filing link resolution and official corporate-action catalogue cross-check
Cost: INR 0

## Mandatory continuity preflight
- Main Master Continuity Ledger live read: docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md; blob SHA-1 5e877839892968a1bc45bb8e153ed35563fa5511; visible tail Part-62.
- Live G0 register: config/permissions/nse_research_permission.json; blob SHA-1 ef9df10bd657a27adca5735e6e30a6572a2a5881; decision BLOCKED; approval provenance UNVERIFIED; scope fields null/empty.
- Part-91 report fetched/read back from branch research/part110-91-sanitized-sast-date-correction-20261231; commit 22b0d1a1b8ddf62c979d42f433d14ecec8d29958.
- Library preflight: Part-110/84 candidate outcome CSV and JSON; Part-110/49 and Part-110/48 master completion register; Part-110/91 report. Prior accepted outcome rows and PASS work reused, not recalculated.
- Repository PUBLIC; only sanitized source/timing QA stored.

## New evidence — SAST filing date
- A BSE filing URL for the HINDOILEXP Regulation 29(2) SAST disclosure is now identified through the filing index link: https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=98F7A184_6951_45F4_9A7F_2D9A7582C4D1_153053.pdf
- The link resolves to a BSE PDF endpoint but the PDF content is inaccessible in this research interface; no bytes, signature, filer, transaction table or timestamp inspected.
- Independent secondary filing indexes (ALFA Finder and Moneycontrol) both display the SAST disclosure for LCI Estates LLP & Others on 22-Oct-2026 at 15:31 IST (ALFA says BSE filing; Moneycontrol labels BSE). Whalesbook also indexes it as 22-Oct-2026. Part-89's 13-Nov attribution is not supported by these newer cross-checks.
- Underlying reported transaction date is 09-Oct-2026; reported quantity 120,000 shares; cumulative holding 8.14%. These numeric particulars remain secondary-index summaries until primary PDF bytes are inspected.
- The filing's exact primary exchange receipt/dissemination time remains unverified. Do not infer the PDF was publicly available at 15:31 merely from index metadata.

## Reproducible temporal correction
- Candidate signal anchor: 13-Nov-2026.
- Best corroborated filing date in secondary indexes: 22-Oct-2026.
- Calendar separation: 22 days before the signal date.
- Correct event taxonomy: pre-signal SAST disclosure lead (filing date secondary-index corroborated; primary document uninspected), not a new 13-Nov catalyst.
- This resolves the conflicting date metadata sufficiently to reject the 13-Nov event anchor, while retaining primary-source inspection as HOLD. No predictive accuracy gain or causal inference claimed.

## Official NSE corporate-action catalogue cross-check
For the three issuers, current NSE Corporate Actions / quote pages were reviewed:
- HINDOILEXP: visible corporate-action history lists AGM ex-dates in 2024, 2023 and 2022; no November-2026 ex-date shown in the returned page. Quote page identifies ISIN INE345A01011.
- MFSL: NSE Corporate Actions page returns 20 records; latest visible ex-date is 16-Aug-2024 (AGM), followed by earlier AGM/corporate-action entries. No November-2026 ex-date appears in the returned catalogue result. Quote page identifies ISIN INE180A01020.
- BANKINDIA: NSE Corporate Actions page returns 20 records; latest visible ex-date is 29-May-2026 (Dividend Rs 4.65), followed by 2025 and earlier entries. No November-2026 ex-date appears in the returned catalogue result. Quote page identifies ISIN INE084A01016.
- This is a catalogue-result cross-check, not proof that no corporate announcement, record-date change or other event exists outside the returned page/results. No blanket absence claim is made.

## Reused observation dataset boundary
- Part-110/84 contains 3 unique symbols x 3 overlapping horizons (9 candidate-horizon rows), not 9 independent signals.
- Price observations remain close-anchored high/low/close descriptive outcomes, not next_open trade replay, not PIT-admitted, and not a newly matured sample.
- No recalculation of prior returns and no predictive precision/recall metric is claimed.

## HOLD / execution boundary
- Primary BSE SAST PDF bytes and exact exchange dissemination timestamp: HOLD (link identified; document inaccessible).
- Full corporate-action completeness beyond the returned NSE catalogue pages: HOLD.
- G0 remains BLOCKED / approval provenance UNVERIFIED. No raw-data acquisition, endpoint probing, raw MII processing, workflow dispatch, simulation, backtest, production change, merge or spend.
- PIT accepted rows remain 0 per prior ledger evidence; no promotion.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E, CORE-672 (56 x 12), IPO-PLX V2 and separate GCR unchanged. Main backtest and export gates remain separate and unapproved.

Decision: PART110_92_SAST_22OCT_SECONDARY_INDEX_CORROBORATION__13NOV_ANCHOR_REJECTED__22DAY_PRE_SIGNAL_EVENT__PRIMARY_BSE_PDF_LINK_FOUND_CONTENT_HOLD__NSE_CORP_ACTION_CATALOGUE_NO_NOV2026_EXDATE_VISIBLE_3_ISSUERS__G0_BLOCKED__NO_BACKTEST__INR0
