# C313 — RBI DBIE official manual-access attempt and external catalogue cross-check
Date: 28-Nov-2026 (Asia/Kolkata)
Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`
Status: OFFICIAL REPORT NOT INTERACTIVELY OPENED; SECONDARY CATALOGUE LEADS FOUND; OFFICIAL TABLE METADATA / EXPORT STILL NOT_CAPTURED.

## 1. Continuity preflight / PASS exclusions
- Re-fetched GitHub Master Continuity Ledger (pre-task blob `ed2d75b590c295b6cab161abe832508274593f46`), GCR Priority Queue (`b48188355894e983113280e5e9d0c5a03b5540e1`), Historical Task Registry (`8aad18c513916bea705a7c5ea34969bd95720d35`) and C312 report (`ffd73edf04a4c337db3bebc90681aa0b1baa0356`).
- Re-read Library Mother File `PRECISION_WIRES_V11_3_MOTHER_FILE_CONTINUATION_1_53_20261122.md` (latest indexed copy `2026-11-26_09.dat`) and prior FX evidence pages 30, 32–39. Reused prior official-source boundaries and C289 raw-file QA; did not repeat data scan/hash, download, row-level processing, or upload duplicate files.
- Explicitly skipped C289, C307, C308, C309, C310, C311 and C312 completed bounded audits. No workflow run, country matrix rebuild or production change.

## 2. Normal public access attempt to official RBI DBIE
- Opened official DBIE browser route `https://data.rbi.org.in/DBIE/#/dbie/home` and root `https://data.rbi.org.in/`. The browser-readable response was a JavaScript shell with zero readable lines; no public report list, search control, report metadata, footnote or download control could be inspected through this retrieval surface.
- No authenticated/interactive browser session was available in this audit to submit a report search or export form. No attempt was made to guess API routes, reverse-engineer form posts, scrape, bypass access controls or use a mirror as primary.
- This is a retrieval/access limitation only. It does not prove the RBI report is absent, that the service is down, or that RBI has no underlying methodology.

## 3. New official-source cross-checks (not the target OHLC report)
### 3.1 MoSPI Compendium 2024
- The 2024 Compendium entry 4.1.59 is titled “Turnover in Forex Market”; it records RBI as source, daily frequency, one-month dissemination lag, Excel/PDF formats and the DBIE navigation path Home > Statistics > Financial Market > Forex Market.
- The listed variables are merchant/interbank turnover categories (spot, swap, forward and cancellations) in USD million. It is not the daily interbank USD/INR rate OHLC report and supplies no OHLC field semantics.
- Source: https://mospi.gov.in/sites/default/files/publication_reports/Compendium_of_Datasets_and_Registries_in_India_2024_1.pdf (entry 4.1.59, p.103).

### 3.2 RBI daily Foreign Exchange Turnover press releases
- RBI's official Foreign Exchange Data pages publish daily merchant and inter-bank transaction turnover for date ranges, in USD millions, with provisional status and explanatory note that interbank turnover is based on reports from both counterparties.
- Example official releases dated 08-Oct-2026 and 05-Nov-2026. These are turnover tables, not daily exchange-rate OHLC observations.
- Sources: https://www.rbi.org.in/scriptS/BS_ForeignExchangeDisplay.aspx?prid=63761 and https://www.rbi.org.in/Scripts/FS_PressRelease.aspx?fn=5&prid=63927.

### 3.3 Secondary catalogue discovery — RBI indicator identifier lead
- An independent third-party catalogue (platform.rsi-data.com) lists an indicator named “Inter Bank Forex Rates”, frequency Daily, publisher RBI / source MCP RBI DBIE, source identifier `IB_FOREX_RT_RN`, catalogue checked 22-Nov-2026; observation dates are unavailable in its catalogue metadata.
- This is a discovery lead only. The identifier is not verified on an RBI-owned page or official export; no values or endpoint are accepted.
- Source: https://platform.rsi-data.com/catalogue/rbi-dbie/acf28c830394ee954deaaa7b.

### 3.4 Secondary Dataful snapshots conflict
- Search-indexed Dataful snapshot dated 17-Nov-2026 reports 6,331 rows, seven columns and latest displayed observation 31-Jul-2026.
- The accessible Dataful page snapshot dated 30-Oct-2026 reports 6,308 rows, seven columns and latest preview observation 30-Jun-2026. Its column descriptions say “opening”, “highest”, “lowest” and “closing” interbank rate but do not establish official RBI calculation rules or observation window.
- These are secondary catalogues with different snapshots/counts and cannot establish official payload completeness, recency or field semantics. No download, merge or row reconciliation was performed.
- Sources: https://dataful.in/datasets/17545/ and indexed snapshot metadata (17-Nov-2026).
- The difference 6,331 minus 6,308 = 23 rows is a catalogue snapshot difference only; it is not proof of 23 newly verified official RBI observations.

## 4. Evidence adjudication
| Question | C313 result | Status |
|---|---|---|
| Did official DBIE normal route yield report list in this session? | JS shell, zero readable lines | ACCESS_LIMITATION |
| Did we manually submit an official search/export form? | No interactive browser session available | NOT_PERFORMED |
| Is there an RBI official “Turnover in Forex Market” series? | Yes; distinct turnover variables in USD million | PASS — NOT_EQUIVALENT |
| Do RBI turnover press releases provide OHLC rates? | No; they report transaction turnover | NOT_EQUIVALENT |
| Is `IB_FOREX_RT_RN` verified by RBI directly? | Found only in a third-party catalogue | DISCOVERY_ONLY |
| Do Dataful snapshots agree on row count/latest date? | No; 6,308 vs 6,331 and 30-Jun vs 31-Jul preview dates | SECONDARY_CONFLICT / UNRECONCILED |
| Official daily interbank OHLC table ID / metadata / export | Still not captured from RBI-owned portal | NOT_CAPTURED |
| Open/High/Low/Close semantics and observation window | No new RBI series-specific evidence | NOT_ESTABLISHED |
| C289 High<Low anomaly | Still unexplained | BLOCKED / REVIEW |
| GCR admission | No basis to admit | NOT_ADMITTED |

## 5. Decision
C313 completes the bounded access attempt and records useful discovery leads without overstating them. The RBI turnover report and the daily interbank OHLC rate series are different data objects. The secondary indicator code and Dataful row counts cannot be promoted to official RBI evidence. Do not repeat these same catalogue lookups or generic RBI turnover publications as if they close the OHLC gate.

Keep the C289 raw file unchanged. No High/Low swap, row repair, imputation, synthetic bars, reference-rate substitution, CCIL substitution, mirror/API payload, or secondary catalogue download accepted. No 63-country matrix change.

## 6. Next admissible task
C314 should focus on an official, RBI-owned publication/export reference specifically naming “Daily interbank forex rates (USD vis-a-vis INR)” (not turnover, RBI intervention, or reference-rate fixing), or a user/authorized operator-provided public-browser capture of the official DBIE report page. Require report title, source owner, frequency, table/report identifier, visible metadata/footnotes, export format, units, coverage and actual original export bytes before advancing. If the official report cannot be reached, retain NOT_CAPTURED and stop; do not use secondary catalogues to infer RBI table identity.

₹0; official/free sources only; no external contact; no automation permission inferred; UNKNOWN never PASS. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow run, raw-data modification, PR merge or production integration.
