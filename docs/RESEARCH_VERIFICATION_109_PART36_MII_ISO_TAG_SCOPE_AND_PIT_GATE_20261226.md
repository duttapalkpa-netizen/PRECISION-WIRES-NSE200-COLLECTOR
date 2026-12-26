# PRECISION-WIRES V11.3 — Research Verification 109, Part-36

Date: 26-Dec-2026. Priority: 100/100. Mode: HIGH-IMPACT EVIDENCE-FIRST.

## Preflight
Current Master Ledger was fetched from main. Pre-Part-36 Ledger blob: ccd7d8e6d84f69f2731cdb8b88d71e7ee8e7aac8. Latest preceding Ledger commit: d44439fcd54f91bff9daf459064a11cdce3327b5. Part-35 report blob: 418fb36b178176195b6ba353c717462243f327f7. Part-35 QA blob: 509c5decaef125848320e42d6e71e96034f81b69. All were read from GitHub. Earlier four-file MII SHA-256, gzip, schema and internal ISIN PASS checks were reused, not repeated.

## Official-source clarification
PASS: Official NSE/MSD/54422 (14-Nov-2022) references NSE/MSD/52596 as a predecessor and itself states that ISO tags would be separately published. The 52596 document's full original PDF was not independently inspected in this run. NSE/MSD/54422 (14-Nov-2022) repeats that ISO tags would be separately published and that ISO tags as headers were under development. NSE/MSD/57416 (04-Jul-2023) confirms the circular chain includes 54422, 55276 and 56654 and confirms compressed MII filenames. The reviewed texts do not reproduce a field-value dictionary for PrtdToTrad or DelFlg.

Key distinction: ISO tags/header names are not, by themselves, a value-semantics codebook. Even if a header annexure is retrieved, code values must be explicitly defined by an authoritative source before mapping them.

## Bounded retrieval result
Public searches were made for official NSE/MSD/55276 and NSE/MSD/56654 PDFs and MII field descriptions. Direct browser opening of expected official NSE archive PDF paths returned internal access errors. The official 57416 circular confirms the reference chain, but the primary 55276/56654 annexures were not retrieved and inspected in this run. Third-party summaries are not accepted as official evidence. Result: annexures NOT_RETRIEVED; MII value codebook NOT_ESTABLISHED.

## PIT and minimum cohort
- Four MII raw SHA-256, gzip, 120-column schema and internal ISIN anchors: PASS_REUSED; no rehash.
- INE551C01044, 19-Nov: MII/CM symbol conflict; MII snapshot cutoff/availability and per-file receipt unknown; PIT BLOCKED.
- INE551C01044, 20-Nov: symbol+series concordance PASS_REUSED only; not PIT admission; CM file has no ISIN.
- INE467D01017: MII EQ vs CM BE; NOT_EQUIVALENT; no coercion.
- Four MII payload-to-All-Reports population receipts: UNKNOWN 4/4.
- MII PrtdToTrad 0/1/2: UNKNOWN / NOT ESTABLISHED. MII DelFlg Y/N: UNKNOWN.
- Accepted PIT rows: 0. Minimum-cohort PIT: BLOCKED. Backtest: NOT_RUN.

## Safeguards
No new NSE download, scraping, endpoint probing, raw-file reprocessing, rehash, external contact, institutional application, workflow dispatch, backtest, production edit, merge or spend. INR 0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E, CORE-672 (56 x 12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART36_OFFICIAL_MII_ISO_TAG_SCOPE_CLARIFIED__ISO_HEADER_TAGS_NOT_VALUE_CODEBOOK__55276_56654_PRIMARY_ANNEXURES_NOT_RETRIEVED__MII_PRDTTOTRAD_AND_DELFLG_UNKNOWN__FOUR_FILE_RECEIPTS_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST