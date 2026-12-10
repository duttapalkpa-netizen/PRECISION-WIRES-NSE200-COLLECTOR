# GCR Master Priority Queue & South Africa Q2-2026 Portfolio Mapping Check
Date: 2026-11-20
Purpose: enforce dependency-ordered execution; complete one bounded highest-value country-validation task.

## A. Continuity preflight — completed before selection
Master ledger fetched at blob SHA `ce94bbcfcfd080685e21c483260a93d6d2d60434`; the relevant prior reports were reopened:
- IMF BOP public observation pilot and separate Global Registry DSD 2.6.0 capture.
- 154-member WEO EMDE panel and 12-country exact-key cross-check.
- 63-country 2026-Q2 synchronous dual-leg cohort.
- Brazil/India scale-sign checks; Chile vintage review; Nigeria 6/6 national comparison.
- SARB South Africa Parts 3–5; CDSL/NSDL raw capture and CDSL sector arithmetic QA.
- BSE and NSE TRI rights gates.
- Brazil PA transaction-2 / Changelog probes and 40-event Registration lifecycle.

### PASS work rejected from repeat
- IMF BOP DSD V2.6.0 SDMX-ML 2.1/3.0 raw capture and XML parse: already PASS (run 44473409770; artifact 14505177819); do not recapture.
- IMF public BOP observation capture, WEO G200 154-member roster, 12-country exact-key comparison, and 9,299-row panel structural QA: already PASS; do not rebuild.
- Brazil Registration URN 40/40 lifecycle and BCB SGS raw captures/accounting identities: already PASS; do not repeat.
- Brazil BOP6 vs BOP_BPM6 PA/payload mismatch: already confirmed BLOCKED after identical public probes returned HTTP 500; no repeated probes. Only authorized owner-side PA history/correction can close it.
- India RBI Table 197 and Table 42 work: reuse existing; India Q1-2026 liability remains REVIEW.
- CDSL 15-Nov-2026 sector HTML capture and 192/192 component arithmetic: already PASS; grand totals remain REVIEW. Do not recapture or rerun arithmetic.
- BSE/NSE TRI rights gates: already reviewed; no repeated route or rights searches absent new terms/licence evidence.
- MoSPI IIP/CPI/GDP/PLFS audit: prior Part 3 was duplicate; excluded.

## B. Dependency-ordered master priority queue
Priority is based on (i) how many downstream tasks a gate unlocks, (ii) whether evidence can be obtained from an official free source, (iii) whether it blocks an entire workstream, and (iv) whether the next action is executable without external credentials or paid access.

| Rank | Work package | Current state | Why this order | Next action |
|---:|---|---|---|---|
| 1 | 63-country EMDE national-source scale/sign/vintage validation | PARTIAL; 124/124 matched comparisons across five countries, but not universal | Direct prerequisite for a defensible EMDE aggregate; advances the core GCR capital-flow factor | Continue one country at a time from the existing 2026-Q2 dual-leg cohort, starting with large members where official national source is available |
| 2 | Brazil PA/Dataflow identity and historical Changelog | BLOCKED / external owner dependency | Critical Brazil Reconstruction blocker, but public tx2 formats already exhausted; repeated public retries have near-zero expected value | Await authorized owner-side PA history/export or official correction/exception; no repeat endpoint probes |
| 3 | India FPI/DII daily flow lineage and NSDL/CDSL matched-date confirmation | PARTIAL / NOT_DONE | Needed to connect global flows to India market response; raw page capture exists, but archive and status semantics incomplete | Parse existing CDSL raw archive/sector file and complete a bounded NSDL Archive postback only through documented public UI controls |
| 4 | Global macro daily synchronized panel (rates, FX, USD, volatility, energy) | PARTIAL | Needed for matched-time push/pull factors after the core flow definitions are stable | Reuse archived source captures; close one source family and its timestamp/vintage QA at a time |
| 5 | Benchmark/sector TRI and taxonomy bridge | BLOCKED by source rights or mapping | Needed for sector-return transmission, but both BSE and NSE index licensing pages do not establish free database/derived-data rights | Keep excluded unless exact official licence/permission appears; do not proxy with PR indices |
| 6 | Relative-attraction formula, sector transmission, event study and rolling OOS backtest | NOT_DONE / NOT_AUTHORIZED | Depends on 1, 3, 4, 5 and synchronized matured observations | Do not start before upstream source/rights/missingness gates pass |
| 7 | Production integration / weights / trade alert changes | NOT_AUTHORIZED | Last step only after independent OOS evidence and user approval | No change without explicit approval |

**Execution rule:** finish the current ranked task to its acceptance boundary, record exact status and evidence, then move to the next rank. Do not jump between unrelated workstreams unless a higher-ranked item becomes externally blocked.

## C. Selected task — South Africa (ZAF), 2026-Q2
Why selected: ZAF is one of the existing 63 countries with both IMF panel legs present for 2026-Q2; official SARB September-2026 statistical tables are now directly accessible as a PDF even though the previously identified ZIP archive fetch timed out. This gives a free official route to validate the national labels, values, units and signs without rebuilding the cohort or re-downloading the IMF panel.

### Official SARB source
- September 2026 Quarterly Bulletin statistical tables, attachment 8: https://www.resbank.co.za/content/dam/sarb/publications/quarterly-bulletins/quarterly-bulletin-publications/2026/september/8-tables-external-economic-accounts.pdf
- Bulletin issue date: 29 September 2026.
- Table: Balance of payments, quarterly figures, page S-87 / PDF page 3.
- Unit: R millions.
- Q2-2026 is the final 2026 column in the quarterly table.

### Official code and concept mapping
- Portfolio investment, net incurrence of liabilities: code 5644K; Q2-2026 = **-9,023 R million**.
  - Equity and investment fund shares: 5756K = -34,161.
  - Debt securities: 5757K = +25,138.
  - Components sum exactly: -34,161 + 25,138 = -9,023.
- Portfolio investment, net acquisition of financial assets: code 5660K; Q2-2026 = **-68,769 R million**.
  - Equity and investment fund shares: 5758K = -42,915.
  - Debt securities: 5759K = -25,854.
  - Components sum exactly: -42,915 + -25,854 = -68,769.
- These totals correspond conceptually to IMF BOP entries L_NIL_T (liabilities) and A_NFA_T (assets), subject to the explicit portfolio-investment scope and vintage match. The four subcomponents are not substituted for the total lines.
- SARB table note 4 explicitly defines sign conventions: positive net incurrence of liabilities = capital inflow; negative = disposal/outflow. Negative net acquisition of assets = outflow. Positive net disposal of assets = inflow.
- Q2 values therefore indicate both portfolio-liability disposal/outflow and resident net acquisition of foreign assets/outflow. Do not net or combine these legs in this source gate.

### Independent corroboration and boundary
- SARB September 2026 bulletin narrative states Q2 net portfolio investment was an outflow and that the financial-account net capital flow was an inflow of R1.9bn overall. This is consistent with the negative portfolio legs, but the total financial-account net flow is not a substitute for either portfolio leg.
- The bulletin table explicitly says data for the previous four years are preliminary and subject to revision. Preserve this as the SARB publication vintage; do not imply finality.
- This report establishes official labels, codes, unit, Q2 values, subcomponent arithmetic and sign semantics. It does **not** yet complete an exact numeric comparison to the IMF panel because the IMF raw ZAF Q2 row and its API retrieval receipt were not re-opened in this bounded task. No ZAR/USD conversion was attempted.
- The Q2 cohort and source coverage matrix are reused; no IMF panel, 154-member roster, or historical dataset was rebuilt.

## D. Acceptance result
| Gate | Status |
|---|---|
| ZAF is in existing 2026-Q2 both-leg cohort | PASS |
| Official SARB Q2-2026 BOP table retrieved/read | PASS |
| Exact portfolio liability/asset labels and codes | PASS |
| Q2-2026 values and R million unit | PASS |
| Liability subcomponent sum (5756K+5757K=5644K) | PASS |
| Asset subcomponent sum (5758K+5759K=5660K) | PASS |
| Official sign convention | PASS |
| SARB vintage/revision caveat recorded | PASS |
| Exact numeric IMF↔SARB value/FX reconciliation | NOT_DONE |
| ZAF full national-source validation | PARTIAL / NOT PASS |
| 63-country aggregate authorization | NOT_AUTHORIZED |

## E. Next exact action in rank order
1. Retrieve the exact ZAF Q2-2026 rows from the already archived IMF raw panel/exact-key artifact and independently match them to the SARB Q2 values using a documented quarterly ZAR/USD conversion series/vintage, or compare to an official SARB USD-denominated equivalent if present.
2. Preserve both original currencies and units; do not convert without an exact dated official rate and a defined quarterly convention.
3. If this reconciliation passes, mark ZAF's Q2 source-validation status accordingly and advance to the next highest-weight unvalidated member of the same 63-country cohort. Do not aggregate until each included country has both legs, aligned vintages, verified units/signs and the pre-registered coverage rule.
4. If the exact IMF raw row or compatible FX vintage cannot be recovered, keep the value comparison NOT_DONE and move to the next executable country only after documenting the blocker.

## F. Protected invariants
No production code, selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2, model weights or trade gates changed. No paid API, synthetic data, fabricated timestamp, silent FX conversion, access-control bypass, or repeated completed audit. UNKNOWN is never PASS.


## G. ZAF Q2-2026 numeric reconciliation update (2026-11-20)
- New detail report: `docs/GCR_ZAF_Q2_2026_IMF_SARB_OECD_FX_RECONCILIATION_20261120.md`.
- Existing exact-key IMF receipt reused: run 44474458684 / artifact 14505009889 / ZIP SHA-256 `588101c0deff3b4310984dae5eabcac64fc8288f4416854b7676b4b6ff6b4cd7`.
- ZAF A_NFA_T Q2-2026 = +4,174,854,099.360882 USD; L_NIL_T = -547,771,649.1229077 USD. Exact raw file hashes and timestamps are recorded in the detail report.
- SARB Q2 values: assets -R68,769m; liabilities -R9,023m. Official quarterly FX comparator: OECD Main Economic Indicators, Q2-2026 average daily rate 16.4719712481963 ZAR/USD; 2026-08-17 release vintage (FRED/ALFRED mirror, source OECD).
- Liability leg: SARB converted -547.779003742 USDm vs IMF -547.771649123 USDm; residual +0.007354619 USDm; PASS within strict SARB integer-R-million half-unit bound (~0.0304 USDm).
- Asset leg: after the explicit sign reversal required by SARB note 4, SARB +4,174.910152756 USDm vs IMF +4,174.854099361 USDm; residual -0.056053395 USDm, outside the strict ~0.0304 USDm bound; REVIEW, not PASS.
- ZAF national dual-leg comparison remains PARTIAL / NOT PASS. 63-country aggregate remains NOT_AUTHORIZED. Do not widen tolerance, net the legs, or infer a cause for the asset residual.
- Rank-1 country validation package remains open. Next country must be selected from the existing 63-country Q2 both-leg cohort by GDP/market relevance and official source accessibility; do not rebuild cohort. Investigate ZAF residual only if a more exact official FX/conversion convention is identified.


## H. Next country validation — China (CHN), Q2-2026 (2026-11-20)
- CHN selected from the existing 63-country Q2 both-leg cohort: large EMDE market, both IMF entries present through 2026-Q2, official SAFE USD BOP release available. Existing 12-country exact-key receipt reused; no cohort/panel rebuild.
- SAFE official Q2 release 29-Sep-2026 (index 000014453-2026-0068), USD 100m units: portfolio assets -488 (= -USD48.8bn), liabilities +433 (= +USD43.3bn), total portfolio investment -55 (= -USD5.5bn); -488 + 433 = -55.
- IMF exact Q2 raw values: A_NFA_T +USD48.794459bn; L_NIL_T +USD43.286601bn. Absolute residuals are USD5.540896m (assets) and USD13.399286m (liabilities), both within SAFE's ±USD50m half-unit display-rounding bound.
- Liability signed/magnitude comparison is consistent at rounded precision. Asset magnitude corroborates but sign differs (SAFE negative, IMF positive); no sign reversal is authorized without an exact source concept/sign crosswalk. CHN remains PARTIAL / NOT PASS.
- Detail report: `docs/GCR_CHINA_CHN_Q2_2026_SAFE_IMF_BOP_COMPARISON_20261120.md`.
- Next exact action: official SAFE detailed time-series BOP download and metadata/version for asset sign; do not substitute IIP stock values for BOP flow. If inaccessible, preserve PARTIAL and advance within the same fixed cohort.


## I. CHN SAFE detailed workbook access boundary (2026-11-20)
- Official SAFE navigation path found: Data and Statistics → Balance of Payments → dated “The time-series data of Balance of Payments of China” (dispatch 2026-09-29, index 000014453-2019-0016).
- Exact XLSX locator: https://www.safe.gov.cn/en/file/file/20260929/20c1e5e45d704a77b302ba234211a75b.xlsx. Browser content extraction rejected the XLSX MIME type; direct byte download failed in this environment. No workbook hash/content/row mapping is claimed.
- CHN sign-mapping blocker is now specifically narrowed to XLSX byte retrieval and inspection, not absence of an official source. Detailed audit: `docs/GCR_CHINA_CHN_SAFE_DETAILED_BOP_TIME_SERIES_ACCESS_AUDIT_20261120.md`.
- CHN remains PARTIAL / NOT PASS; no silent sign flip. Resume only by retrieving/hash/inspecting this exact workbook via a supported owner-side browser/workflow route, then compare detailed Q2 portfolio transactions to existing IMF raw exact rows. Do not substitute IIP stocks or cumulative Q3 data.


## J. Next cohort country validation — Indonesia IDN Q2-2026 (2026-11-20)
- IDN selected from the existing 63-country Q2 both-leg cohort; reused the existing 12-country exact-key receipt (run 44474458684 / artifact 14505009889); no new IMF request or panel rebuild.
- Bank Indonesia SEKI Table V.7, Q2** 2026 (Very Temporary Data), USDm: portfolio assets -1,488; liabilities +11,440; total +9,953.
- IMF raw Q2 values (SCALE=6): A_NFA_T +1,487.605237 USDm; L_NIL_T +11,440.221642 USDm. Both absolute residuals fall within ±0.5 USDm BI whole-million rounding.
- Liability signed/magnitude comparison PASS (IMF−BI +0.221642 USDm). Asset magnitude residual 0.394763 USDm is within rounding but sign conflicts (BI negative, IMF positive); no sign reversal authorized. IDN remains PARTIAL / NOT PASS.
- Detail report: `docs/GCR_INDONESIA_IDN_Q2_2026_IMF_BANK_INDONESIA_BOP_RECONCILIATION_20261120.md`.
- Next exact action: source an official BI concept/sign methodology and revision-vintage bridge for the asset leg; do not infer mapping from total financial account or IIP stocks. If unresolved, advance to next eligible cohort member while preserving IDN PARTIAL.


## K. IDN BI official asset-sign crosswalk and Q2-2026 numerical recheck (2026-11-20)
- Official BI BPM6 implementation note confirms the BPM5 +/- convention was retained; footnote 4 states financial inflow (asset reduction/liability increase) is positive and outflow (asset increase/liability reduction) negative. BI BOP metadata defines portfolio assets as resident acquisition of nonresident securities and liabilities as nonresident acquisition of resident securities, and explicitly says BI capital/financial asset/liability entries are shown as net inflow/outflow (+ inflow/credit, − outflow/debit).
- Thus BI portfolio asset sign must be inverted for comparison with IMF A_NFA_T net acquisition; liability sign is retained for L_NIL_T. This is an official BI methodology-based country-specific mapping, not a fitted sign flip.
- BI Q2** 2026 table values USDm: assets -1,488 → mapped +1,488; liabilities +11,440 → retained +11,440. IMF exact values USDm: A_NFA_T +1,487.605237; L_NIL_T +11,440.221642. Residuals -0.394763 and +0.221642 USDm respectively; both PASS within ±0.5 USDm whole-million display rounding.
- BI Q2 report publication 2026-08-21, page update 2026-09-17; Q2 is marked ** Very Temporary Data. Exact BI↔IMF same-vintage alignment remains REVIEW / NOT_ESTABLISHED. Therefore IDN sign mapping + rounded numeric checks PASS, but full country validation remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: `docs/GCR_INDONESIA_IDN_BPM5_SIGN_CONVENTION_CROSSWALK_AND_Q2_2026_RECHECK_20261120.md`. Next action: locate dated BI Q2 revision snapshot/vintage bridge; if unavailable, preserve limitation and move to next eligible cohort member.


## L. Next cohort country validation — Saudi Arabia SAU Q2-2026 (2026-11-20)
- SAU selected from the fixed 63-country Q2 both-leg cohort after IDN sign crosswalk was resolved but exact BI↔IMF vintage alignment remained REVIEW. Reused existing IMF 12-country exact-key artifact 14505009889; no new IMF GET or cohort rebuild.
- SAMA September 2026 Monthly Statistical Bulletin, Table 1 BOP, Contd.6, PDF/printed p.131, USDm, Q2-2026 marked e (Estimated): portfolio asset net acquisition +9,664; portfolio liability net incurrence +6,381; portfolio balance +3,283 (9,664−6,381).
- IMF raw Q2 values (SCALE=6): A_NFA_T +9,663.782086 USDm; L_NIL_T +6,381.234539 USDm. Residuals -0.217914 and +0.234539 USDm; both within ±0.5 USDm whole-million display rounding. Concept labels and signs match; both numerical legs PASS without sign transform.
- SAMA's Q2 values are explicitly estimated (e). IMF receipt retrieved 2026-11-19; exact source-vintage identity is not established. SAU full national validation remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: `docs/GCR_SAUDI_ARABIA_SAU_Q2_2026_SAMA_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md` (identity notation corrected in commit a32bf6e06ef15f2973128582b151f66f9f9b4d42).
- Next exact action: seek dated SAMA Q2 estimate revision archive or subsequent revised observation; if no public versioned source exists, retain SAU PARTIAL and advance within fixed cohort.


## M. SAU Q2-2026 source-vintage follow-up (2026-11-20)
- SAMA calendar lists the October 2026 bulletin for 29-Oct-2026 and November 2026 bulletin for 29-Nov-2026. The latest available September 2026 bulletin still marks Q2-2026 portfolio rows as e = Estimate.
- IMF DSBB metadata gives a general BOP revision practice of usually three months after reference quarter; it does not prove that the specific Q2-2026 portfolio legs have been revised. No dated public revised Q2 asset/liability observation or same-vintage bridge was found in the official material inspected.
- Preserve existing numeric asset/liability PASS at published rounding, but same-vintage NOT_ESTABLISHED; SAU remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_SAUDI_ARABIA_SAU_Q2_2026_SOURCE_VINTAGE_FOLLOWUP_AUDIT_20261120.md.
- Next: advance to the next eligible country in the fixed 63-country cohort using existing exact-key IMF receipt. Do not repeat SAU extraction, issue duplicate IMF GETs or rebuild the cohort.


## N. Next cohort source gate — Poland POL Q2-2026 (2026-11-20)
- POL selected from existing IMF 12-country exact-key sample; no new IMF GET or cohort rebuild. Existing artifact 14505009889 reused.
- IMF Q2-2026 exact values: A_NFA_T +USD6,602m; L_NIL_T +USD19,391m. Raw CSV SHA-256 values recorded in detail report.
- NBP official quarterly workbook bop_q.xlsx is linked from its BOP PDF, but workbook retrieval/content inspection/hash remain BLOCKED. The linked PDF's narrative front matter (March 2026, 15-May-2026, April release 12-Jun-2026) conflicts with later table columns showing Q2/Q3 2026. Candidate table values are quarantined, not used.
- POL national comparisons NOT_DONE; full dual-leg validation BLOCKED; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_POLAND_POL_Q2_2026_NBP_IMF_SOURCE_GATE_AUDIT_20261120.md.
- Next: retrieve and inspect exact NBP workbook via supported route; otherwise advance to next eligible country in fixed cohort. No duplicate IMF query or cohort rebuild.


## O. Next cohort validation — Türkiye TUR Q2-2026 (2026-11-20)
- Reused existing IMF exact-key receipt; no new IMF GET or cohort rebuild. TUR Q2 IMF: A_NFA_T +USD5,749m; L_NIL_T +USD9,270m. Both exact series 46/46 broad-key matched.
- TCMB September 2026 monthly detailed BOP table aggregated Apr–Jun: portfolio assets 2,368+1,266+2,115 = USD5,749m; liabilities 6,334−1,802+4,651 = USD9,183m. Asset leg matches at displayed precision; liability residual +USD87m (IMF−TCMB), beyond rounding.
- TCMB's revision policy allows current and previous year monthly data to be revised with monthly releases. Exact September ZIP bytes/hash/revision metadata not inspected; same-vintage link unestablished. Do not attribute residual to revision without exact vintage evidence.
- TUR remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_TURKIYE_TUR_Q2_2026_TCMB_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md.
- Next: retrieve/hash/inspect TCMB September 2026 ZIP and revision metadata via supported route; no new IMF query/cohort rebuild.


## P. TUR TCMB August–September PDF vintage cross-check (2026-11-20)
- Official TCMB August 2026 and September 2026 PDFs independently show identical Q2 monthly portfolio assets 2,368 / 1,266 / 2,115 USDm and liabilities 6,334 / -1,802 / 4,651 USDm.
- Both snapshots sum to Q2 assets 5,749 USDm and liabilities 9,183 USDm. Existing IMF Q2 values are 5,749 and 9,270 USDm; asset residual 0, liability residual +87 USDm. No Q2 liability revision is observed between these two PDF snapshots.
- Limited two-snapshot comparison only; not a full revision history or same-vintage proof. September ZIP raw bytes/hash/revision metadata remain NOT_INSPECTED. TUR remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_TURKIYE_TUR_Q2_2026_TCMB_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md.
- Next: retrieve and inspect official TCMB September ZIP; otherwise preserve blocker and advance cohort.


## Q. Next cohort validation — Mexico MEX Q2-2026 (2026-11-20)
- Reused existing IMF exact-key sample/artifact 14505009889; no new IMF request or cohort rebuild. MEX Q2 IMF: A_NFA_T +USD8,937.255098m; L_NIL_T +USD10,561.285114m. Raw CSV SHA-256 values in detail report.
- Official Banxico Q2 report dated 25-Aug-2026, Cuadro 3 (USDm): portfolio asset net acquisition +8,937; liability net incurrence +10,561; net portfolio investment -1,624. Residuals vs IMF: +0.255098 and +0.285114 USDm; both within ±0.5 USDm whole-million rounding.
- Banxico states BOP components may be revised in future releases. Exact same-vintage Banxico↔IMF bridge not established. MEX numeric legs PASS; full national validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md. Next: seek versioned Q2 vintage/revision evidence; otherwise preserve PARTIAL and advance cohort.


## R. MEX Banxico live SIE CE174 cross-check (2026-11-20)
- Official Banxico SIE CE174 current quarterly BPM6 table, USDm, latest period Apr–Jun 2026, reports portfolio balance -1,624, asset net acquisition +8,937 and liability net incurrence +10,561. The table is explicitly preliminary and subject to revisions.
- Current live SIE values match the 25-Aug-2026 Q2 release at whole-million precision. This is a second official publication surface, not a historical vintage log; exact IMF↔Banxico vintage identity remains NOT_ESTABLISHED.
- MEX numeric legs PASS; full validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md.


## S. Argentina ARG Q2-2026 INDEC validation (2026-11-20)
- Selected ARG from existing 12-country IMF exact-key archive after preflight; no new IMF request/panel rebuild. Reused run 44474458684, artifact 14505009889, ZIP SHA-256 588101c0deff3b4310984dae5eabcac64fc8288f4416854b7676b4b6ff6b4cd7.
- Official INDEC Q2 report dated 29-Sep-2026, Table I.13: ANAF (financial asset net acquisition) +2,230 USDm; ENP (liability net issuance) +7,041 USDm; portfolio balance -4,811 USDm. Existing IMF exact values +2,230.206322 and +7,041.052824 USDm; residuals +0.206322 and +0.052824, both within ±0.5 USDm.
- INDEC says Q2 provisional/revisable; release-comparison annex covers only through Q1 2026, not Q2 vintage. Same-vintage NOT_ESTABLISHED; ARG PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_ARGENTINA_ARG_Q2_2026_INDEC_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md. Next: locate versioned INDEC Q2 source vintage or advance cohort.


## T. Bangladesh BGD Q2-2026 national portfolio source gate (2026-11-20)
- Reused existing IMF exact-key receipt; no new IMF query/rebuild. IMF Q2 A_NFA_T=0 USD; L_NIL_T=-113.334678 USDm.
- Bangladesh Bank Quarterly Vol XXIII No.4 Table V.1 gives FY26 Q4 (Apr-Jun 2026) portfolio investment net -109 USDm. It does not split portfolio asset net acquisition and liability net incurrence; no national sign/concept bridge or vintage identity established.
- BGD dual-leg validation BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BANGLADESH_BANK_IMF_PORTFOLIO_SOURCE_GATE_20261120.md.


## U. Bangladesh Bank NSDP BOP SDMX route discovery (2026-11-20)
- Official NSDP page confirms BOP Browse Data, SDMX download and DSBB metadata routes. Direct links: `https://www.bb.org.bd/econdata/nsdp/browsefile/bpm6_bgd.xls`, `https://www.bb.org.bd/econdata/nsdp/xml/bgd/bop6_bgd.xml`, alternate `https://www.bb.org.bd/econdata/nsdp/xml/bgd/bopanltcl_bgd.xml`.
- MIME handling blocked raw XLS/XML inspection; no hashes, observations, series keys or vintage attributes. Route discovery PASS; actual capture NOT_DONE. BGD remains BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BANGLADESH_BANK_IMF_PORTFOLIO_SOURCE_GATE_20261120.md. Next: supported byte-preserving retrieval then inspect structure before extracting values.


## V. Bangladesh historical portfolio component/sign crosswalk (2026-11-20)
- Official Bangladesh Bank Annual 2024–25 BOP & IIP, Table 11 (million BDT), separately reports portfolio net/assets/liabilities by quarter. FY25 Q4: net +3,996; assets 0; liabilities -3,996; accounting identity net = assets − liabilities. FY25 annual: net +16,765; assets 0; liabilities -16,765.
- Methodology describes credit/debit treatment and supports historical country sign crosswalk. This is FY25 historical evidence, not the FY26 Q4 observation. No value carried forward.
- Historical component/sign mapping PASS; FY26 Q4 national legs NOT_AVAILABLE; same-vintage NOT_ESTABLISHED; BGD remains BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BANGLADESH_BANK_IMF_PORTFOLIO_SOURCE_GATE_20261120.md. Next: official FY26 Q4 detailed table with separate legs and vintage metadata.


## W. BGD FY26 Q4 net-only confirmation and opposite-sign diagnostic (2026-11-20)
- Official Bangladesh Bank Quarterly Apr–Jun 2026 Vol XXIII No.4 Table V.1 confirms FY26 Q4 portfolio net -109 USDm; FY26 Q4 is provisional. Calendar 2026-Q2 = FY26 Q4.
- Reused IMF exact-key sample (A=0; L=-113.334678 USDm). Historical Bangladesh identity net=A−L would imply +113.334678 USDm, opposite to national net -109 (absolute difference 222.334678 USDm). Mark diagnostic REVIEW / FAIL_DIAGNOSTIC; no inferred sign flip or back-solving.
- Separate national legs and same-vintage evidence remain unavailable; BGD dual-leg BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BANGLADESH_BANK_IMF_PORTFOLIO_SOURCE_GATE_20261120.md. Next: official FY26 detailed SDMX/XLS or dated revision/vintage source exposing both portfolio legs and resolving sign identity.


## X. BGD primary PDF reinspection / FY26 provisional portfolio series (2026-11-20)
- Official Bangladesh Bank Quarterly Apr–Jun 2026 Vol XXIII No.4 Table V.1 (PDF p.74, USDm) reports portfolio net: FY25 -138; FY26P -223; FY26 Q1/Q2/Q3/Q4 -45/-59/-10/-109. Calendar 2026-Q2 = FY26 Q4 = -109. Official publication index date 2026-11-15; P=Provisional, R=Revised.
- Table has no separate portfolio assets/liabilities; other DMB/NBDC and reserve rows are not portfolio components. Prior +113.334678 IMF conditional arithmetic remains diagnostic only, not a verified FY26 sign mapping.
- BGD net-only PASS; legs NOT_AVAILABLE; same-vintage NOT_ESTABLISHED; dual-leg BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BANGLADESH_BANK_IMF_PORTFOLIO_SOURCE_GATE_20261120.md.


## Y. BGD PI survey alternative-source scope closed (2026-11-20)
- Bangladesh Bank Survey Forms page defines PI assets/liabilities conceptually but explicitly sets calendar-year reporting. Official July–December 2025 PI publication methodology describes annual data 2010–2025 and PI-1 returns; public tables report annual stocks and transaction/NITA summaries, not FY26 Q4 quarterly BOP dual legs.
- Exclude annual survey stock/transactions and NITA flows from Q2 2026 dual-leg flow reconciliation. Official annual BOP page confirms FY26P net PI -223 only; DMB/NBDC assets/liabilities are not portfolio legs.
- Concept definitions PASS; survey as FY26 Q2 dual-leg flow source NOT_ELIGIBLE; FY26 Q2 national PI legs NOT_AVAILABLE; same-vintage NOT_ESTABLISHED; BGD BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BANGLADESH_BANK_IMF_PORTFOLIO_SOURCE_GATE_20261120.md. Next: supported raw-byte capture of official NSDP/BPM6 data; otherwise preserve blocker and move to next eligible country.


## Z. BGD Open Data / monthly BOP alternate route bounded (2026-11-20)
- Bangladesh Bank Open Data Initiative advertises free monthly BOP Excel and historical workbook; XLSX MIME blocked and direct byte capture failed. No raw bytes/hash claimed.
- Official monthly BOP public table displays portfolio investment as net only; DMB/NBDC and reserve asset/liability lines are not portfolio legs. IIP workbook is stock/position, not quarterly transaction flow. Exclude as substitute.
- BGD Q2 FY26 portfolio legs remain NOT_AVAILABLE; same-vintage NOT_ESTABLISHED; dual-leg BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BANGLADESH_BANK_IMF_PORTFOLIO_SOURCE_GATE_20261120.md.
- Next: stop repeating inaccessible Bangladesh workbook/XML routes and advance to next country in the existing 63-country dual-leg cohort with a distinct official national-source path.


## AA. Next cohort validation — Malaysia MYS Q2-2026 national-source component capture (2026-11-20)
- MYS is in the fixed 63-country Q2-2026 dual-leg cohort; both IMF entries present through Q2 (46/47 periods each). No cohort rebuild.
- Official BNM Quarterly Bulletin Q3 2026 Annex Table 3, BPM6, RMbn, Q2 provisional: portfolio net -35.2; assets -33.3; liabilities -1.8. Sign notes: negative asset = resident acquisition/outflow; positive liability = inflow from incurrence. DOSM Q2 release 14-Aug also confirms net -35.2; Q3 bulletin 18-Nov provides component split.
- Rounded components sum -35.1 vs net -35.2; source permits rounding. National rows and sign-note capture PASS; no FX conversion. IMF exact MYS Q2 values not extracted from archived large CSV; no new IMF query. Full crosswalk NOT_DONE; MYS PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_MALAYSIA_MYS_Q2_2026_BNM_IMF_PORTFOLIO_SOURCE_CROSSWALK_20261120.md. Next: extract MYS Q2 rows from archived IMF panel without re-query, then complete scale/sign/vintage comparison.


## AB. Malaysia MYS archived IMF exact-row extraction (2026-11-20)
- Reused the existing IMF EMDE panel artifact 14505862034 (run 44474218174); ZIP SHA-256 `1a1a184f3689e04ff75d4433b44904083a33e18bdc70f096c3e9919900ebeb4f` verified after download.
- Extracted MYS 2026-Q2 rows from the archived normalized panel without a new IMF request: A_NFA_T = 8,328,720,912.826584 USD; L_NIL_T = -453,604,929.8946682 USD. Both UNIT=USD, SCALE=6, PRECISION=6, DERIVATION_TYPE=O; raw attributes preserved.
- Normalized panel SHA-256: `e8a44abbc8455fef44cc1e4677018ae4b9634d1c04f65bf6fc6dad133cfce62a`. Original asset/liability CSV hashes remain recorded in the detail report.
- Official DOSM June 2026 Monthly Statistical Bulletin Table 8.8 (source BNM) records monthly “Average for Period” RM/USD: Apr 3.9784, May 3.9526, Jun 4.0778. No unweighted quarterly average was manufactured; exact Q2 rate aggregation convention remains NOT_DONE.
- MYS detail: `docs/GCR_MALAYSIA_MYS_Q2_2026_IMF_RAW_ROW_EXTRACTION_20261120.md`.
- Status: IMF raw-row extraction PASS; BNM national rows/sign-note capture PASS (reused); FX convention and separate country sign crosswalk NOT_DONE; same-vintage NOT_ESTABLISHED; MYS PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next exact action: establish official Q2 daily/quarterly RM/USD averaging convention, then reconcile asset and liability signs independently. No production changes, no new IMF query, no cohort rebuild.


## AC. Malaysia MYS Q2-2026 — official BNM daily FX candidate and leg diagnostic (2026-11-20)
- Continuity preflight reopened the current priority queue, MYS BNM national-source crosswalk and MYS archived IMF exact-row extraction report. The priority queue references Master Continuity Ledger blob SHA `ce94bbcfcfd080685e21c483260a93d6d2d60434`; its path was not surfaced by repository search in this execution, so no claim is made that the ledger body was reopened.
- Reused all existing IMF and BNM source extraction evidence; no new IMF query, cohort rebuild, national table recapture or repeated completed QA.
- Located BNM official daily USD/MYR Exchange Rates page and extracted 60 displayed business-day values for Q2 2026 (Apr 22, May 19, Jun 19). Candidate mean = 3.9992166667 RM/USD. Candidate CSV: `docs/evidence/malaysia_mys_q2_2026_bnm_daily_usd_myr_candidate.csv`, SHA-256 `9ab6470fe7117165343b9914cdf4d7dbf75ece89dbe27537b7d63b4811e03ced`.
- BNM Data Download catalogue describes daily noon middle rates, while the Exchange Rates page itself describes 0900/1200/1700 sessions and exposes session/rate-type controls. The exact selection behind the extracted table values was not conclusively preserved; therefore the 60-row series is a candidate, not an accepted conversion series.
- Candidate leg diagnostic at 3.9992166667 RM/USD: BNM asset magnitude 8,326.630632 USDm vs IMF A_NFA_T +8,328.720913 (absolute residual 2.090281); BNM liability -450.088142 USDm vs IMF L_NIL_T -453.604930 (residual 3.516788). Both are inside the candidate ±12.502448 USDm half-unit display bound, but remain REVIEW because FX session/convention and the Malaysia-specific scale/sign transformation are not fully admitted.
- Net diagnostic residual is 19.397828 USDm, above the standalone half-unit net-row bound; source component sum differs from published net by 0.1 RMbn and source warns of rounding. Net remains REVIEW; no forced identity.
- Detail report: `docs/GCR_MALAYSIA_MYS_Q2_2026_BNM_DAILY_FX_CANDIDATE_RECONCILIATION_20261120.md`; CSV archived separately.
- Status: official daily-rate source discovery and 60-row candidate transcription PASS; FX selection/conversion convention NOT_ESTABLISHED; separate-leg comparison REVIEW; same-vintage NOT_ESTABLISHED; MYS PARTIAL / NOT PASS; EMDE aggregate NOT_AUTHORIZED.
- Next exact action: preserve BNM session/rate-type controls or official OpenAPI metadata; establish quarterly BOP transaction conversion convention; independently verify asset sign reversal and liability sign retention; then repeat comparison. No production changes, no new IMF query, no cohort rebuild.


## AD. Malaysia MYS Q2-2026 — BNM 1200-middle series and BPM6 FX methodology gate (2026-11-20)
- Reopened priority queue SHA `61f64b7f50711ffc48e2c637089764269e81fb5c`, MYS FX candidate report SHA `42712a95fc22b81c536f00a242988b1c7f15e5a3`, IMF extraction report SHA `025d58375f47eab1b66dc808e033727e9a733308`, and national crosswalk SHA `749a2bf15c5e29ef8756ca36a7cd1dede16ed510`. The referenced Master Continuity Ledger blob SHA `ce94bbcfcfd080685e21c483260a93d6d2d60434` is recorded, but its body/path did not resolve in this execution; no false claim of reopening it.
- Official dataset identity PASS: data.gov.my dataset `exchangerates_daily_1200`, source BNM, 12:00 mid-day reference, fields date/rate_type/USD, `rate_type=middle` explicitly means midpoint between buying and selling. Official landing page: https://data.gov.my/data-catalogue/exchangerates_daily_1200 ; CSV: https://storage.data.gov.my/finsector/exr/daily_1200.csv ; Parquet: https://storage.data.gov.my/finsector/exr/daily_1200.parquet .
- BPM6 methodology PASS: official IMF BPM6 manual hosted by DOSM states transaction-time market rate is the principle; daily average is a good approximation for daily transactions; if unavailable, use shortest-period average; use midpoint to exclude spread. For this Q2 flow crosswalk the selected method is arithmetic mean of actual observed BNM 1200-middle trading-day rates, without weekend/holiday fill.
- Raw capture blocker: browser reader rejected CSV binary content type; official API query did not resolve via web reader; container download failed. No daily_1200 raw bytes/hash, Q2 row count, mean or refreshed comparison is claimed.
- Prior 60-row candidate CSV and candidate FX residuals are explicitly NOT_ADMITTED as final evidence until independently matched to official daily_1200.csv and `rate_type=middle`; no silent relabel or overwrite.
- Detail report: `docs/GCR_MALAYSIA_MYS_Q2_2026_BNM_1200_MIDDLE_FX_METHODOLOGY_GATE_20261120.md`.
- Status: official dataset identity PASS; rate type PASS; BPM6 conversion method PASS; raw daily series and SHA-256 NOT_DONE; Q2 daily mean NOT_DONE; separate-leg admitted-FX reconciliation NOT_DONE; same-vintage NOT_ESTABLISHED; MYS PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next exact action: obtain exact official daily_1200 CSV bytes or filtered OpenAPI records; preserve retrieval receipt and SHA-256; verify date completeness; calculate mean; then independently verify each leg sign/scale and publication vintage. No production changes, no IMF query, no cohort rebuild.


## AE. Malaysia MYS Q2-2026 — official BNM FX raw capture and separate-leg numeric validation (2026-11-20)
- Reopened current Master Continuity Ledger `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md` (pre-task blob SHA `86f6b5bda9ff6ab2bc91e30cf16677543dd2eecc`), plus MYS source crosswalk, exact IMF row extraction and IMF scale semantics/cross-country benchmark reports. No IMF re-query, no cohort rebuild and no repeated BNM national table extraction.
- Added research-only capture script `scripts/research/capture_mys_q2_bnm_fx.py` (commit `9e43c42130a4adc8518841280644de77f35970e8`) and 5-minute workflow `.github/workflows/gcr_mys_q2_bnm_fx_capture.yml` (commit `fe6244ba676c23ee516e81fccae3e12f9bc90201`). First guarded `nse_collector.yml` with paths-ignore (commit `2f62ec6ed1d66d65ba4d16cf6b739c54766a6d11`) to prevent an accidental full NSE run.
- GitHub Actions run `44688788754` SUCCESS; job `136129345981`; artifact `14607900969`, 1,261,845 bytes, ZIP SHA-256 `aeeb723a0b8a6e8b8bf1472b1ba7c720074c2e4d5cf604e30ba1d2e162e8c07b`, 90-day retention.
- Official raw daily BNM 1200 CSV: 3,870,195 bytes, SHA-256 `4b0c6cf00752753bbb070791468c7a50d39d8b8556129b5399cce94a264101be`; monthly CSV: 347,365 bytes, SHA-256 `705f81be36b180d8ac4d29ef13df741a97e996ce373567a03188924b980ec71c`. Both HTTP 200. Retrieval UTC `2026-11-20T06:34:49.542146Z`.
- Q2 daily 1200-middle rows: 60 (Apr 22, May 19, Jun 19); monthly `indicator=avg` rows: 3. All dates unique, three months complete. Monthly average vs actual daily mean: 3/3 PASS within four-decimal rounding. Q2 daily arithmetic mean = `4.001691666666666666666666667` MYR/USD; daily-count-weighted monthly mean = `4.001706666666666666666666667`; difference 0.000015.
- Permanent Q2 subset CSVs: `docs/evidence/gcr_mys_q2_2026_bnm_fx/mys_q2_2026_daily_1200_middle_usd.csv` SHA-256 `836fa4241d257dacd9477cd4cac5dd904872190657279bc96132dd59385c48bb`; monthly subset `mys_q2_2026_monthly_avg_usd.csv` SHA-256 `de9025e701389adcae917065cce1f273f2f6d3d7f9daeb33b73bf3327ba6974b`.
- Reconciled each MYS leg using the empirically supported Data Portal derived USD-million presentation `OBS_VALUE/10^6` (raw IMF values, UNIT and SCALE remain unchanged). Asset: BNM -33.3 RMbn sign-reversed to match resident acquisition/outflow direction, converted +8,321.480707 USDm vs IMF +8,328.720913; residual 7.240206 USDm. Liability: BNM -1.8 RMbn retained sign, converted -449.809768 USDm vs IMF -453.604930; residual 3.795162 USDm. BNM one-decimal RMbn half-unit rounding bound = ±12.494716 USDm; both separate-leg comparisons PASS at published display precision. No netting.
- BNM component arithmetic remains REVIEW: -33.3 + -1.8 = -35.1 vs reported -35.2 RMbn; source permits rounding.
- Previous 60-row page-derived candidate mean 3.9992166667 is NOT_ADMITTED / SUPERSEDED because exact session/rate type was unproven and it did not reconcile to the official 1200-middle daily/monthly pair.
- Full MYS validation remains PARTIAL / NOT PASS because exact same-vintage BNM preliminary (Q3 bulletin published 18-Nov) ↔ IMF panel revision cut-off alignment is NOT_ESTABLISHED. No 63-country aggregate authorization.
- Detail report: `docs/GCR_MALAYSIA_MYS_Q2_2026_BNM_OFFICIAL_FX_AND_DUAL_LEG_RECONCILIATION_20261120.md` (commit `34beb34aeca06c074a90b758655789b7e610e4ae`).
- Next exact action: source-specific vintage/revision cut-off bridge for BNM preliminary Q2 vs IMF panel; if no explicit bridge is published, retain NOT_ESTABLISHED and advance to the next eligible cohort member. Do not repeat FX capture or monthly/daily reconciliation absent a source revision.
- Protected invariants unchanged; no production code, selector, ranking, pressure fade, CORE-672, Engines A–E, weights or trade gates changed. No paid source, synthetic data, fabricated timestamp, forward-fill, imputation, netting or aggregate authorization.


## AF. MYS publication-vintage gate bounded; next eligible cohort member THA selected (2026-11-20)
- Reopened current ledger, queue, MYS source crosswalk, MYS exact IMF rows, and official FX/dual-leg report; no repeated FX download or IMF request.
- Official DOSM Q2 BOP release: 14-Aug-2026; it gives portfolio net only at rounded RM35.2bn outflow. BNM Quarterly Bulletin 3Q 2026 issued 18-Nov-2026 marks Q2-2026 as preliminary and publishes separate portfolio net -35.2 RMbn, assets -33.3, liabilities -1.8. OpenDOSM dashboard last updated 18-Nov-2026 13:00 (data as of Q3) shows Q2 portfolio net -RM35,155m; it is a net-only current-vintage cross-check.
- IMF BOP dataset public page does not expose observation-level source submission/revision timestamp. Its separate metadata dashboard's 18-Nov publication date is country metadata, not MYS Q2 BOP observation vintage. Existing IMF panel archive retrieval 19-Nov is acquisition time, not source vintage.
- MYS official chronology gate PASS; IMF observation-vintage evidence NOT_AVAILABLE; exact BNM↔IMF same-vintage cut-off bridge NOT_ESTABLISHED. MYS numeric legs remain 2/2 PASS at BNM published precision; MYS full validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: `docs/GCR_MALAYSIA_MYS_Q2_2026_PUBLICATION_VINTAGE_GATE_20261120.md` (commit `6c2d6d65c426b3ac3d3d9c9e4bf9e88375324460`).
- No further repeat of MYS FX capture, daily/monthly QA or the same public IMF landing-page search absent a new historical snapshot/revision log.

## AG. Thailand THA Q2-2026 — BOT official USD table and IMF dual-leg numeric check (2026-11-20)
- Selected THA from the existing fixed 63-country Q2-2026 cohort after MYS's same-vintage gate remained NOT_ESTABLISHED; THA both IMF legs are present in the existing panel. No cohort rebuild and no new IMF request.
- BOT official EC_XT_049_S2 Balance of Payments (US$), quarterly, USD million, page last updated 30-Sep-2026 14:33; Q2/2026 marked preliminary. Its official sign note states positive increases net financial assets/liabilities and negative decreases; net financial account is assets minus liabilities.
- BOT Q2 portfolio assets +4,679.07 USDm, liabilities -238.36 USDm, total 4,917.43 USDm; identity 4,679.07 - (-238.36) = 4,917.43 exact at displayed precision.
- Reused archived IMF normalized panel SHA-256 `e8a44abbc8455fef44cc1e4677018ae4b9634d1c04f65bf6fc6dad133cfce62a`; THA Q2 raw A_NFA_T +4,679,073,421.50334 USD, L_NIL_T -238,358,188.710181 USD, SCALE=6, UNIT=USD, PRECISION=6, DERIVATION_TYPE=O. Derived USDm comparisons: +4,679.07342150334 and -238.358188710181.
- Residuals: asset +0.00342150334 USDm; liability +0.001811289819 USDm; both inside ±0.005 USDm BOT two-decimal display precision. Numeric leg comparisons 2/2 PASS; no sign transform, no raw overwrite, no netting.
- Research script `scripts/research/reconcile_tha_q2_2026_bot_imf.py` commit `6a618eb337a6782cb3b87c28a87efcafd958938f`; workflow `.github/workflows/gcr_tha_q2_2026_bot_imf.yml` commit `768221a7a53842ebc712df57030c19d7bca4b5c9`; NSE collector paths-ignore guard commit `b983bf461ab852d295b1eea0d17553c322d53953`.
- Run `44689541630` SUCCESS; job `136131786969`; artifact `14607329438`, 39,093 bytes, ZIP SHA-256 `70328900a9e0058385c6ac7efa5384f86d10508a5056f8f16e40c3afd5b24aec`; raw BOT HTML 551,847 bytes, SHA-256 `b4a42305fe18668c91e1feadd70ada0537f6e2f8c5b13ef59dd1fdcbd4d00f80`; retrieved 2026-11-20T06:41:16.952209Z.
- BOT source is Q2 preliminary with last update 30-Sep-2026 14:33; IMF panel archive retrieved 19-Nov but no observation-level source submission/revision date. Same-vintage NOT_ESTABLISHED; THA full national validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: `docs/GCR_THAILAND_THA_Q2_2026_BOT_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_20261120.md` (commit `523016a438a79080ed1c08c033f11f7972ba4994`).
- Next exact action: seek BOT public revision history/archived Q2 snapshot and IMF observation-level source vintage. If unavailable, preserve NOT_ESTABLISHED and advance to next eligible country after preflight. Do not repeat the same BOT table fetch.
- Invariants unchanged; no production, selector, ranking, pressure fade, CORE-672, Engines A–E, IPO-PLX V2, weights or trading gates changed. No paid data, synthetic data, inferred vintage, FX conversion, netting or aggregate authorization.


## AH. Philippines PHL Q2-2026 — BSP dedicated portfolio table cross-check (2026-11-20)
- Selected PHL from the fixed 63-country cohort after THA; no cohort rebuild and no new IMF GET.
- Official BSP dedicated Table 1.7 and dated Q2 BOP release (11-Sep-2026) show Q2 2026 portfolio net -468 USDm, asset leg (Net Acquisition of Financial Assets) +1,331 USDm, liability leg (Net Incurrence of Liabilities) +1,798 USDm.
- Existing IMF panel raw Q2 values: A_NFA_T +1,330,642,951.05526 USD (SCALE=6, UNIT=USD, PRECISION=6, DERIVATION_TYPE=O); L_NIL_T +1,798,282,616.26536 USD (same metadata). Comparison-only USDm values +1,330.64295105526 and +1,798.28261626536. Residuals vs BSP: -0.35704894474 and +0.28261626536 USDm, both within ±0.5 USDm whole-million display rounding. Numeric legs 2/2 PASS at published precision; no raw overwrite, netting, FX or sign transform.
- Rounded identity: 1,331 - 1,798 = -467 vs reported -468; 1 USDm difference is within combined whole-million display rounding. Do not force arithmetic equality.
- Same-vintage remains NOT_ESTABLISHED: BSP Q2 publication 11-Sep and preliminary status; IMF panel retrieval 19-Nov is acquisition time, with no observation-level source vintage. PHL full validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Automated parser/capture remains NOT_PASS. Runs 44690030449 and 44690124941 exposed a generic all-BOP table parser incorrectly selecting Other Investment; those wrong rows are NOT_ADMITTED. Dedicated Table 1.7 run 44690374864 failed closed because HTMLParser did not handle Excel-HTML sparse cells. Official BSP page text independently supports the values; no successful structured capture artifact is claimed.
- Report: docs/GCR_PHILIPPINES_PHL_Q2_2026_BSP_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_20261120.md (commit 10b25708ac9df0ad7010a952c84941b6ef1b21a9).
- Operational correction: accidental NSE runs 44690020188, 44690030398, 44690124814 and 44690374904 were cancelled; no outputs admitted.
- Exact next: repair Table 1.7 Excel-HTML sparse-cell parser (including ss:Index), capture successful raw+parsed artifact and verify against release, then seek IMF observation-vintage evidence. No IMF requery, cohort rebuild, or production changes.


## AI. PHL Q2-2026 parser/capture acceptance PASS; same-vintage remains unresolved (2026-11-20)
- Fixed two parser defects: (1) ignored one-cell merged section headings in BSP Excel-HTML and validated Q2 group + 2026p subheader before reading the Q2-2026 column; (2) anchored press-release row extraction to the Portfolio Investment section only, preventing later Other Investment rows with identical labels from overwriting values. Preliminary flag is derived from verified Q2 header cell.
- Successful run 44705225122 / job 136183035008; artifact 14614766459, ZIP SHA-256 7e0d57f7d50f6f0a6622183d81f2bb8bbe04ee297f489f20dd982465d3b46b5c (15,415 bytes).
- Raw BSP Table 1.7: 156,110 bytes, SHA-256 b267ceab83794b86cd6c6a3ce703d878c2185091670e0c528b10df1644774569. BSP Q2 release raw: 148,165 bytes, SHA-256 272890a3a383bbef2eebfb274746e3835f2c3e7d3ab084f303f317f6813b5707. CSV SHA-256 8bc1a27fc66c40f99ad7d66789884a90c0f1d1cb91b4c64065fdec4e769d2939; summary SHA-256 376894e48319d0a0a2c0d4e8322f4de0fc578fd8b1b70a4f361e425b0f0dd166.
- BSP Q2 preliminary TRUE; Table 1.7 and dated release match exactly: portfolio net -468 USDm, assets +1,331, liabilities +1,798. IMF comparison residuals -0.35704894474 and +0.28261626536 USDm, both inside ±0.5; numeric legs 2/2 PASS. Rounded asset-minus-liability identity is -467 vs published -468, a 1 USDm difference retained as rounding.
- Same-vintage NOT_ESTABLISHED. Current BSP Last-Modified response header is not a historical revision chain. IMF public BOP dataset page exposes API/download but no observation-level source submission/revision timestamp. BSP FDI revision notice is not applicable to portfolio investment and is excluded.
- PHL national acceptance remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Failed diagnostic runs and wrong-category rows remain excluded.
- Paths-ignore guard added for PHL and cancellation paths in commit fbaa2617f8e996b996f299652194974141cd0921. Accidental NSE runs 44704973029 and 44704985742 confirmed cancelled; no outputs admitted.
- Detailed report updated: docs/GCR_PHILIPPINES_PHL_Q2_2026_BSP_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_20261120.md (update commit d3808035b3c7ad8372b21ded3f1eeb9f9700deea).
- Next: bounded official vintage search only; if no specific BSP portfolio revision archive or IMF observation-level vintage attribute is public, retain NOT_ESTABLISHED and advance to next eligible cohort member after preflight. No repeat parser work, IMF requery or cohort rebuild.


## AJ. PHL official revision-policy gate closed as NOT_ESTABLISHED (2026-11-20)
- BSP official Revision Policies page states BOP/IIP data released during the reference quarter are preliminary and may be revised in any quarter of the reference year; prior-year revisions can occur with Q2 September and Q4 March reports.
- BSP 2024 BPM6 revision technical note documents historical portfolio-specific revisions to both asset and liability legs, including CPIS and BSP transaction-report updates. This demonstrates revision risk but does not establish a revision to PHL Q2-2026 values.
- BSP's FDI in-kind revision notice remains excluded; it concerns FDI, not portfolio investment.
- IMF BOP public dataset/API landing page and 18-Nov-2026 BOP/IIP metadata dashboard do not expose PHL Q2 observation-specific source submission/revision timestamp. Metadata dashboard date is not the observation vintage.
- No public PHL Q2-2026 portfolio revision chain or IMF observation-level vintage field located. Same-vintage NOT_ESTABLISHED; numeric 2/2 PASS and raw+parsed capture PASS; full national acceptance PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report update commit 395e5aca2ebf55994dbf36a8c6114b31b97f309a.
- Close bounded PHL vintage search; do not repeat generic IMF landing-page or BSP policy searches absent a new release. Next action: preflight the existing 63-country queue and choose the next eligible country without rebuilding the cohort.


## AK. Colombia COL Q2-2026 — official-source boundary gate (2026-11-20)
- Selected COL from the existing fixed 63-country Q2 both-leg cohort after repository preflight; GitHub search found no prior COL national-source reconciliation report. Existing coverage matrix confirms 46 observations in each of A_NFA_T and L_NIL_T, both ending 2026-Q2. This is availability only.
- Official BanRep Q2 report published 1-Sep-2026: Q2 financial-account net capital inflows USD3,719m; summary includes net liquidation of external assets USD6,149m, derivative gains USD804m, decreases in external liabilities USD2,683m and reserve transactions USD550m. It says net portfolio-instrument liquidations partially offset the result but does not provide separate portfolio asset/liability transaction amounts in the inspected report/PDF.
- BanRep SDDS page last updated 13-Nov-2026 displays Q2 portfolio IIP asset stock USD125,046.1m and liability stock USD118,800.9m (with equity/debt stock components). These are end-period stocks, not Q2 BOP flows; explicitly NOT_ADMITTED to the flow comparison.
- General BPM6 financial-account sign note is not enough to map portfolio component signs. No raw COL IMF values were copied; no IMF query or cohort rebuild. BanRep statistics portal series route timed out in the web reader; no export/raw bytes acquired.
- COL portfolio transaction legs NOT_EXTRACTED; sign mapping NOT_ESTABLISHED; same-vintage NOT_ESTABLISHED; numeric comparison NOT_DONE; COL PARTIAL/BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_COLOMBIA_COL_Q2_2026_BANREP_OFFICIAL_SOURCE_BOUNDARY_AUDIT_20261120.md.
- Next exact action: identify public BanRep export/series metadata for separate Q2 portfolio transaction assets and liabilities, with units/signs/revision metadata. If unavailable, retain blocker and advance. No stock-flow substitution or repeated IMF request.
- Invariants unchanged; no production code or protected selector/scoring/diagnostic/engine changes.


## AL. Colombia COL — BanRep exact portfolio-series catalogue identified; export remains blocked (2026-11-20)
- Continued the official-source boundary work without IMF re-query or cohort rebuild. BanRep's BOP datawarehouse page confirms BPM6 quarterly series from 2000 onward and a dedicated Portfolio Investment annex. Its financial-account sign statement is general, not yet the exact two-series crosswalk.
- Official SUAMECA multiple-download catalogue search exposes three separate quarterly portfolio series in current USD millions, 2000-Q1 through 2026-Q2, last updated 2026-09-01: portfolio total; portfolio net acquisition of financial assets; portfolio net incurrence of liabilities. The latter two are the required national components corresponding conceptually to A_NFA_T and L_NIL_T.
- SUAMECA download page timed out when opened; no series IDs, export bytes, Q2 values, exact metadata or hashes obtained. Therefore discovery PASS; raw capture NOT_DONE; numeric validation NOT_DONE; sign mapping NOT_ESTABLISHED; same-vintage NOT_ESTABLISHED; COL PARTIAL/BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Updated detail: docs/GCR_COLOMBIA_COL_Q2_2026_BANREP_OFFICIAL_SOURCE_BOUNDARY_AUDIT_20261120.md (update commit 40722e580d98c49ac57328f7d8974115529b4e51; blob 33ff9eed00159f7c8c0798a061be785440a81f94).
- Next: access exact SUAMECA series entries via supported browser route; capture series IDs and raw quarterly exports with receipts/hash; inspect Q2 values and series sign metadata. No IMF re-query or cohort rebuild.


## AM. Colombia COL — official SDMX route ruled out for BOP; export blocker retained (2026-11-20)
- Reopened COL report, master ledger, priority queue and fixed cohort before this bounded follow-up. No duplicate COL source report, IMF re-query or cohort rebuild.
- Inspected BanRep official SDMX guide v4.0 (Oct-2026). Its documented public SDMX flow inventory covers IBR, DTF, TRM, TPM, TIB, COLCAP, monetary aggregates, UVR and TES; BOP/portfolio investment is not among the published topics. The generic SDMX REST pattern is therefore not sufficient to construct a BOP query. No guessed flow ID or query made.
- SUAMECA multiple-download catalogue independently confirms the two required portfolio component series exist, quarterly in current USD millions through 2026-Q2 and last published 2026-09-01. However no series IDs, raw export, Q2 values, sign/vintage metadata or SHA-256 are available from the captured catalogue response; the series page route returned 502.
- COL remains discovery PASS; raw capture NOT_DONE; numeric validation NOT_DONE; sign mapping NOT_ESTABLISHED; same-vintage NOT_ESTABLISHED; PARTIAL/BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED. Official guide/catalogue sources: https://suameca.banrep.gov.co/archivos/webservices/sdmx_v_3_1/GUIA_CONSUMO_SDMX_V_3_1.pdf and https://suameca.banrep.gov.co/descarga-multiple-de-datos/ .
- Next rank-1 action: move to the next unvalidated member of the fixed 63-country cohort after exact repository preflight; retain COL as a blocked country case and resume only if a distinct supported export route becomes available. No production changes or protected-invariant changes.


## AN. Peru PER Q2-2026 — BCRP portfolio series identified; national scope remains unresolved (2026-11-20)
- Selected PER from the existing fixed 63-country Q2 dual-leg cohort after COL's official SDMX route was ruled out. Repository search found no prior PER Q2-2026 national portfolio-flow audit. No cohort rebuild or IMF re-query.
- BCRPData official quarterly catalogue identifies private-sector portfolio assets PN39278BQ and private-sector portfolio liabilities PN39285BQ, both quarterly through T2-2026 and last updated 2026-08-20; it separately lists public-sector portfolio liabilities PN39404FQ through T2-2026.
- Scope boundary: PN39278BQ is explicitly private-sector assets, not yet proven to cover full-economy portfolio asset acquisition. Public-sector portfolio liability is separately listed. No full national asset/liability crosswalk or public-sector asset treatment established; do not add sector fragments or assume completeness.
- BCRP official API guide documents GET/POST and CSV/JSON/XML/XLS; bounded documented-pattern requests for Q2 2026 series PN39278BQ and PN39285BQ did not return content in the web reader. No Q2 values/raw bytes/receipt/hash obtained.
- PER exact series discovery PASS for listed subseries; full national scope NOT_ESTABLISHED; API raw capture NOT_DONE; Q2 values NOT_EXTRACTED; sign mapping and same-vintage NOT_ESTABLISHED; numeric validation NOT_DONE; PER PARTIAL/BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_PERU_PER_Q2_2026_BCRP_PORTFOLIO_SERIES_SOURCE_BOUNDARY_AUDIT_20261120.md (commit 55d03cc785edf7ce853366a41565708b0dec6a91).
- Next exact action: obtain raw BCRP API output through supported byte-preserving route and resolve full-economy portfolio asset scope/public-sector treatment before any comparison. No IIP stock or broad sector aggregate substitution; no IMF re-query/cohort rebuild.


## Continuation 50 — Pakistan PAK Q2-2026 SBP source-boundary audit (2026-11-20)
- Preflight reopened current master ledger, priority queue, fixed cohort and PER report. Repository search found no prior dedicated PAK Q2-2026 national portfolio-flow validation report; selected PAK from the fixed 63-country cohort. No cohort rebuild and no IMF re-query.
- Official SBP Economic Data catalogue lists quarterly “Summary Balance of Payments as per BPM6” through Jun-2026 and separately lists “Core Set of Portfolio Investment Assets data” as half-yearly. EasyData listing gives quarterly BOP coverage Sep-2002 to Jun-2026, last release 18-Aug-2026. These are catalogue-level discovery facts, not proof of Q2 portfolio transaction values.
- SBP September-2026 BPM6 PDF presents FY26 Jul-Jun cumulative and monthly Sep values plus Jul-Sep aggregates; it does not isolate Apr-Jun 2026. Portfolio Investment Abroad and Portfolio Investment in Pakistan appear as separate categories, but no Q2-specific transaction legs were extracted from this table.
- SBP Core Set of Portfolio Investment Assets PDF is an End-June-2025 position snapshot in PKR, not transaction flows and not Q2-2026; it has no corresponding liability leg. Explicitly excluded from A_NFA_T/L_NIL_T comparison.
- SBP archive lists a separate quarterly calendar-year BOP Excel dataset, but raw workbook and its Q2 portfolio observations/definitions were not inspected. Do not assume it is interchangeable with BPM6 quarterly dataset.
- PAK status: official quarterly BPM6 dataset discovery PASS (catalogue only); Q2 asset/liability values NOT_EXTRACTED; calendar-vs-fiscal period mapping NOT_ESTABLISHED; sign and same-vintage NOT_ESTABLISHED; numeric comparison NOT_DONE; national validation PARTIAL/BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_PAKISTAN_PAK_Q2_2026_SBP_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_20261120.md.
- Official sources: https://www.sbp.org.pk/economic-data ; https://easydata.sbp.org.pk/apex/f?p=10:210:8439371819372: ; https://www.sbp.org.pk/assets/document/Balancepayment_BPM6.pdf ; https://www.sbp.org.pk/ecodata/CPIS-Sdds-Assets-Data.pdf ; https://archive.sbp.org.pk/ecodata/index2.asp .
- Next exact action: retrieve the official SBP quarterly BPM6 EasyData export or calendar-year archive workbook, establish calendar/fiscal period mapping, and capture separate Q2-2026 portfolio asset/liability transaction rows with raw bytes, units, revision flags and hashes. If unavailable, preserve blocker and advance; do not substitute CPIS stocks, net-only flows or FY cumulative values.
- Protected invariants unchanged; no production code, selector, ranking, pressure fade, CORE-672, Engines A-E, IPO-PLX V2, weights, gates or trade alerts changed.


## Continuation 51 — PAK Q2-2026 SBP revised quarterly values extracted (2026-11-20)
- New official SBP quarterly calendar-year BPM6 table located: https://www.sbp.org.pk/assets/document/BPM6_c.pdf . Header identifies CY26 Q2 as revised (R), units million USD.
- Exact CY26 Q2(R) values: Portfolio investment abroad = -2 USDm; Portfolio investment in Pakistan = -243 USDm. These are separately published portfolio components, not derived from cumulative/monthly figures. This corrects the prior PAK audit's NOT_EXTRACTED state for source values.
- Source-value extraction PASS only. Sign/definition crosswalk to IMF A_NFA_T/L_NIL_T NOT_ESTABLISHED; exact IMF PAK Q2 row retrieval from existing archive NOT_DONE; same-vintage/revision timestamp NOT_ESTABLISHED; dual-leg numeric comparison NOT_DONE; PAK PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report updated: docs/GCR_PAKISTAN_PAK_Q2_2026_SBP_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_20261120.md. No IMF re-query or cohort rebuild. Next: retrieve exact archived IMF PAK Q2 rows, verify official BPM6 sign definitions, compare legs separately at USDm display precision, then investigate SBP revision timestamp. No netting or assumed sign transform.


## Continuation 52 — PAK Q2-2026 dual-leg archive reconciliation
- Existing IMF raw archive reused; no IMF query or cohort rebuild. Raw Git blob SHAs: asset `15449e87c9057291a1f52f2f8cd9805df55f9fb8`; liability `15f379dc42e2760eb5f2384618e48f5ddc3177f1`.
- Exact PAK rows: `A_NFA_T`, P_F, USD, Q, 2026-Q2, OBS_VALUE -2000000, SCALE 6, ACTION R; and `L_NIL_T`, P_F, USD, Q, 2026-Q2, OBS_VALUE -243000000, SCALE 6, ACTION R.
- SBP official BPM6 revision notice states financial-account increases in assets and liabilities are positive and decreases negative; SBP FY23 BPM6 introduction defines NAFA/NIL and confirms negative changes indicate decreases. Sources: https://www.sbp.org.pk/departments/stats/Notice/BPM6-Revision-16-Aug-13.pdf ; https://www.sbp.org.pk/publications/bop/BOPFY23/Intro.pdf .
- Separate USDm comparison: abroad/asset SBP -2 vs IMF A_NFA_T -2 (difference 0); in-Pakistan/liability SBP -243 vs IMF L_NIL_T -243 (difference 0). Numeric dual-leg comparison 2/2 PASS at published precision; conceptual sign/framework crosswalk SUPPORTED. No netting.
- SBP CY26 Q2 is marked revised (R), and IMF rows carry ACTION=R; exact observation-specific revision timestamp and same-vintage bridge remain NOT_ESTABLISHED. PAK national validation PARTIAL, not PASS; aggregate NOT_AUTHORIZED.
- No SBP raw PDF SHA-256 captured; no IMF re-query, no cohort rebuild, no production changes. Detail: docs/GCR_PAKISTAN_PAK_Q2_2026_SBP_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_20261120.md.
- Next: inspect official SBP Data Revision Policy for dated Q2 portfolio revision history; if unavailable, retain UNKNOWN and proceed to next unvalidated cohort country.


### Continuation 52 — SBP Data Revision Policy check
- Official SBP Data Revision Policy (last updated 11-Sep-2019): https://www.sbp.org.pk/departments/stats/Data-Revision-Policy.pdf . It defines revisions and states that provisional observations are marked P and revised observations R; revisions may reflect better source data, routine recalculation, methodology changes or correction of errors. It says reasons/sources are explained when revised series are released (policy PDF lines 21-29, 53-74, 91-111).
- This supports interpreting SBP's Q2 CY26 (R) label as revised status, but the policy is generic and does not identify the Q2-2026 portfolio rows' specific revision date, prior value, reason, or revision event. Thus it does not close the same-vintage gate. IMF ACTION=R is likewise status-only without matching timestamp evidence.
- Same-vintage remains NOT_ESTABLISHED / UNKNOWN; PAK remains PARTIAL, not PASS; aggregate NOT_AUTHORIZED. Next best action: proceed to next unvalidated fixed-cohort country while retaining this PAK vintage blocker unless a dated observation-specific SBP revision record becomes publicly available.


## Continuation 53 — Peru (PER) Q2-2026 BCRP national-source boundary audit (2026-11-20)
- PER selected from fixed 63-country cohort after fresh repository search found no dedicated PER national portfolio reconciliation report. Reused exact IMF archive; no IMF query or cohort rebuild.
- Existing IMF raw rows: A_NFA_T = 1,999,155,686.69433 USD; L_NIL_T = 1,699,664,071.47559 USD; both Q, USD, 2026-Q2, ACTION=R, SCALE=6, PRECISION=6. Raw file Git blob SHAs: asset 15449e87c9057291a1f52f2f8cd9805df55f9fb8; liability 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- Official BCRP quarterly indicators PDF inspected: https://www.bcrp.gob.pe/docs/Estadisticas/indicadores-trimestrales.pdf ; the accessible version covers through 2025-Q4, so it cannot validate Q2-2026. Candidate BCRP Note of Studies No. 59 Q2-2026 URL returned only iframe shell, not PDF content. Third-party report snippets were excluded from numeric admission.
- PER gates: IMF exact rows PASS; official BCRP source family discovery PASS; official national Q2 portfolio legs NOT_EXTRACTED; source bytes/hash NOT_CAPTURED; sign/definition/vintage NOT_ESTABLISHED; dual-leg comparison NOT_DONE; national validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_PERU_PER_Q2_2026_BCRP_IMF_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_20261120.md. Next: retrieve official BCRP Q2-2026 report/PDF through supported official path, archive bytes+metadata+SHA-256, and inspect exact separate portfolio legs; if blocked, keep blocked and advance.


## Continuation 54 — PER BCRPData quarterly portfolio series discovery (2026-11-20)
- Reopened current Ledger, Queue, cohort and PER audit. Found official BCRPData Financial Account quarterly page: https://estadisticas.bcrp.gob.pe/estadisticas/series/trimestrales/cuenta-financiera . It lists private/public sector series through T2-2026, last updated 20-Aug-2026.
- Official Q2-2026 values (USDm): private portfolio assets PN39278BQ = 1,749; private portfolio liabilities PN39285BQ = 279; public portfolio liabilities PN39404FQ = 1,421. Official result pages: https://estadisticas.bcrp.gob.pe/estadisticas/series/trimestrales/resultados/PN39278BQ/html ; https://estadisticas.bcrp.gob.pe/estadisticas/series/trimestrales/resultados/PN39285BQ/html ; https://estadisticas.bcrp.gob.pe/estadisticas/series/trimestrales/resultados/PN39404FQ/html .
- Liability reconstruction: 279 + 1,421 = 1,700 USDm vs archived IMF L_NIL_T 1,699.66407147559 USDm; +0.336 USDm residual, within whole-USDm BCRP display precision. Liability numeric comparison PASS subject to definitions/vintage.
- Asset remains incomplete: private-sector portfolio assets 1,749 USDm only. Catalogue has public-sector asset aggregate PN39402FQ but no public-sector portfolio-asset subseries among listed 25 series. IMF A_NFA_T is 1,999.15568669433 USDm; private-only residual is not a valid full-scope comparison. Do not substitute total public assets.
- PER state: BCRP source extraction PASS for 3 series; liability numeric PASS; asset full-scope PARTIAL/NOT_DONE; sign/definition and same-vintage NOT_ESTABLISHED; full national dual-leg validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. BCRP series metadata last updated 20-Aug-2026; IMF ACTION=R lacks matched timestamp.
- Detail report updated: docs/GCR_PERU_PER_Q2_2026_BCRP_IMF_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_20261120.md. Next: inspect BCRP API/docs and public asset metadata for a separate public-sector portfolio-asset series; otherwise preserve asset UNKNOWN and advance.


### Continuation 54 — BCRP API contract check
- Official BCRPData API developer guide: https://estadisticas.bcrp.gob.pe/estadisticas/series/documentos/bcrpdataapi.pdf . It documents GET series queries, up to 10 same-frequency series, output formats including JSON/CSV, and exact series-code/date-range URL structure (guide pp.2-5; updated 24-May-2022).
- Constructed one documented, single-period JSON GET for PN39278BQ-PN39285BQ-PN39404FQ, 2026-2/2026-2/ing. The web retrieval returned an internal access error; no raw API payload/receipt was acquired. Do not claim API download or raw-file hash. Previously inspected official HTML series pages remain the evidence for the three displayed values.
- API path remains an available documented retrieval contract but the exact endpoint access in this session is BLOCKED; do not repeatedly retry the same URL. Continue with HTML display evidence only, and keep the raw-byte archival gate open.


## Continuation 55 — PER catalogue closure; NPL selected (2026-11-20)
- Full official BCRP quarterly Financial Account catalogue inspected (58 series). Public sector list contains aggregate assets PN39402FQ and aggregate liabilities PN39403FQ, then portfolio-liability components PN39404FQ onward; no public-sector portfolio-asset subseries appears in the full listed public-sector 25-series catalogue. Aggregate assets rejected as portfolio proxy. PER full asset remains PARTIAL/NOT_DONE; liability numeric PASS at published rounding; full dual-leg PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- PER report addendum records the catalogue boundary and exact citations/URLs. BCRP API GET retrieval remains blocked; no raw payload/hash claimed.
- Next country NPL selected from fixed 63-country cohort after repo search found no dedicated Q2-2026 national reconciliation report. NRB official external-sector page lists monthly BPM6/BPM5 and annual BPM6/BPM5 datasets: https://www.nrb.org.np/database-on-nepalese-economy/external-sector/ . Linked BPM6 XLSX: https://www.nrb.org.np/contents/uploads/2026/09/Balance-of-Payments-BPM6.xlsx . XLSX MIME retrieval failed (400 unsupported content-type); workbook not inspected, no values admitted.
- Next exact action: inspect NRB BPM6 workbook via XLSX-capable route; extract Apr-Jun 2026 separate portfolio asset/liability flows only if published as monthly/quarterly comparable observations; confirm sign, units, cumulative/monthly basis, vintage. Reuse archived IMF rows; no IMF query/cohort rebuild.


## Continuation 56 — Nepal NRB Q2-2026 source-boundary audit (2026-11-20)
- NRB official External Sector portal confirms monthly Balance of Payments BPM6/BPM5 datasets. NRB NSDP lists BOP Browse Data and SDMX download; currently linked XML is NEPAL_BOP_2024_Q1.xml, stale for Q2-2026 and excluded.
- NRB Monthly Statistics archive lists monthly XLSX for 2082-12 (mid-Apr 2026), 2083-01 (mid-May 2026), 2083-02 (mid-Jun 2026), and 2083-03 (mid-Jul 2026). Relevant Chaitra/Baisakh/Jestha XLSX links discovered. XLSX retrieval attempts failed (unsupported MIME / timeout); no workbook bytes, sheets, rows, values, or hashes claimed.
- NRB July 2026 macro report chart gives monthly overall BOP only; aggregate cannot replace separate portfolio legs. NRB balance-sheet foreign securities are stocks, excluded. No third-party values accepted.
- NPL gates: official BPM6 source discovery PASS; monthly XLSX links PASS; workbook/raw bytes NOT_CAPTURED; monthly-vs-cumulative period basis NOT_ESTABLISHED; separate asset/liability legs NOT_EXTRACTED; sign/unit/concept/vintage NOT_ESTABLISHED; numeric comparison NOT_DONE; national validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_NEPAL_NPL_Q2_2026_NRB_BPM6_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_20261120.md. Next: retrieve official NRB XLSX through XLSX-capable path; inspect sheets and separate portfolio flow rows, establish calendar Q2 mapping and cumulative/monthly basis before any arithmetic. Reuse existing IMF archive only.


## Continuation 57 — NPL wrong-document-family correction (2026-11-20)
- Critical correction: opened NRB monthly archive PDF entries for Chaitra 2082, Baisakh 2083 and Jestha 2083. They are Banking & Financial Statistics (Monthly) (Provisional), not External Sector Balance of Payments. Full PDF search: no “portfolio” or “Balance of Payments” in April; no “Balance of Payments” in May/June. Their linked XLSX must be rejected as BOP source. Prior Continuation 56 suggestion that these monthly archive XLSX might contain portfolio rows is withdrawn.
- Correct official source remains External Sector monthly Balance of Payments (BPM6): https://www.nrb.org.np/database-on-nepalese-economy/external-sector/ ; linked official workbook https://www.nrb.org.np/contents/uploads/2026/09/Balance-of-Payments-BPM6.xlsx returns unsupported XLSX MIME; no bytes inspected.
- NSDP BOP browse timed out; SDMX download points to stale 2024-Q1 XML and XML MIME unsupported. NPL actual BOP rows not extracted; separate portfolio legs NOT_EXTRACTED; validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report correction appended. Next: seek an XLSX-capable route for the one BPM6 workbook or official NRB API/export; if blocked, stop retries and advance. No stock substitution, no IMF query, no cohort rebuild.


## Continuation 58 — NPL official BPM6 retrieval-route audit (2026-11-20)
- Reopened the official NRB External Sector page and verified it explicitly lists Monthly Balance of Payments (BPM 6). Exact workbook locator confirmed: https://www.nrb.org.np/contents/uploads/2026/09/Balance-of-Payments-BPM6.xlsx .
- Reopened NRB NSDP: Balance of Payments has Browse Data and Download in SDMX; current SDMX target is NEPAL_BOP_2024_Q1.xml, stale for Q2-2026 and not admitted. Browse route did not provide a usable Q2 portfolio export in this bounded check.
- Repeated unsupported XLSX MIME was not retried. A separate direct byte-download attempt against the exact workbook URL also failed. No bytes, workbook sheets/rows, values, or SHA-256 obtained. Discovery PASS; byte retrieval BLOCKED; separate assets/liabilities NOT_EXTRACTED; period/sign/unit/vintage NOT_ESTABLISHED; NPL PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- New report: docs/GCR_NEPAL_NPL_Q2_2026_NRB_BPM6_RETRIEVAL_ROUTE_AUDIT_CONTINUATION58_20261120.md (commit `7dd358b7256f01e75e813f489c5d6591e21ae326`).
- Next: wait for a distinct supported XLSX-capable or official API/export route; then hash and inspect the exact workbook before extracting Q2 portfolio legs. If unavailable, preserve NPL PARTIAL and move to next eligible fixed-cohort country. No IMF re-query/cohort rebuild, no wrong-family monthly XLSX, no stock substitution, no production change.



## Continuation 59 — Vietnam (VNM) Q2-2026 SBV portfolio source-boundary audit (2026-11-20)
- VNM selected from the existing fixed 63-country Q2-2026 both-leg cohort after repository search found no dedicated VNM national portfolio validation report. MEX already has Banxico dual-leg work, ARG has INDEC dual-leg work, and THA has an existing reconciliation script; duplicate work was rejected.
- Official SBV Annual Report 2023 Appendix 4 (USD million) explicitly lists “Portfolio Investment Abroad: Assets” and “Portfolio Investment in Viet Nam: Liabilities”, but the latest displayed annual observations are 2022 and 2023, not Q2-2026. SBV Annual Report 2021 uses the same concepts but is older.
- Official NSO H1/Q2 and Q3/9M 2026 releases were inspected; they provide FDI, securities-market, trade and investment aggregates, but no separate Q2 BOP portfolio asset/liability transaction legs in the inspected content. These aggregates are not substitutes.
- No official Q2-2026 quarterly SBV portfolio transaction values, quarterly export/API route, raw bytes, SHA-256, sign crosswalk or same-vintage evidence were obtained. No annual-to-quarter allocation, no stock/FDI/securities aggregate substitution, no sign flip.
- VNM status: official source-family/labels PASS; Q2 asset/liability NOT_EXTRACTED; quarterly route NOT_ESTABLISHED; sign and vintage NOT_ESTABLISHED; numeric comparison NOT_DONE; national validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_VIETNAM_VNM_Q2_2026_SBV_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_CONTINUATION59_20261120.md (commit 8035d1724461c19577ae5f03aa55fcf76acdc3b0).
- Next: search only for a distinct official SBV quarterly BOP release/data export exposing separate Q2-2026 portfolio legs; if absent, preserve VNM PARTIAL and advance to the next unvalidated fixed-cohort country. No IMF re-query/cohort rebuild or production changes.


## Continuation 60 — Paraguay (PRY) Q2-2026 BCP BOP/IIP source-boundary audit (2026-11-20)
- PHL was preflighted and excluded from repeat work: existing BSP report already has raw+parsed capture PASS, release parity PASS, separate asset/liability numeric 2/2 PASS, and bounded vintage review closed as NOT_ESTABLISHED.
- PRY selected from the existing fixed 63-country Q2-2026 dual-leg cohort after repository search found no dedicated PRY national portfolio validation report. No IMF re-query, cohort rebuild or panel rebuild.
- Official BCP BOP/IIP page confirms quarterly and annual dissemination with a three-month lag and exposes the Q2-2026 BOP/IIP XLSX download locator. Exact workbook URL recorded in detail report.
- Web retrieval returned HTTP 400 unsupported XLSX MIME; independent direct byte-download attempt failed. No workbook bytes, sheets, rows, values or SHA-256 captured. No numeric admission, no annual-to-quarter allocation and no net-only substitution.
- PRY status: official quarterly source discovery PASS; exact workbook locator PASS; XLSX bytes BLOCKED; asset/liability NOT_EXTRACTED; sign/units/vintage NOT_ESTABLISHED; numeric comparison NOT_DONE; national validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_PARAGUAY_PRY_Q2_2026_BCP_BOP_IIP_SOURCE_BOUNDARY_AUDIT_CONTINUATION60_20261120.md (commit 68485ed197f90ba823bea0da5d21bb2df2a16179).
- Next: pursue only a distinct supported XLSX-capable or official BCP API/export route; if unavailable, preserve PRY PARTIAL and advance to the next unvalidated fixed-cohort country. No repeat same-endpoint retries, IMF re-query, cohort rebuild or production changes.


## India Benchmark Panel — Official Source Contract Part 1 (2026-11-20)
- Reopened the India Market Transmission Country Priority Layer and GCR master queue; followed its first dependency: establish the India benchmark/outcome panel before country-specific Tier-0 event capture.
- Official source locator audit completed for NSE NIFTY 50 historical index CSV, NSE sector-index history selector, India VIX history, RBI/FBIL USD-INR reference-rate methodology, RBI 10Y G-Sec Par Yield (FBIL), NSE provisional FPI/DII, NSDL final FPI report families, PPAC Indian Basket crude, Cboe VIX daily history, Federal Reserve broad USD index via FRED (proxy, not DXY), U.S. Treasury daily 2Y/10Y CMT, FOMC event statements, and World Bank monthly commodity Pink Sheet.
- Important limitations: BSE SENSEX EOD/index history is licensed; zero-cost automatic archive rights not established. CCIL indicative yields carry a commercial-use restriction. NSE FPI/DII data are provisional; NSDL latest freshness not verified (inspected example dated 30-Oct-2025). FBIL daily raw export, PPAC report granularity, and all raw-byte/hash capture remain open.
- DEXINUS is a Federal Reserve H.10 New York noon buying rate, weekly-updated, and only a cross-check—not an FBIL replacement. Fed broad trade-weighted USD is not ICE DXY. U.S. Treasury CMTs use indicative bid-side quotes around 3:30 PM ET; record timezone and do not calendar-date-align blindly. World Bank Pink Sheet is monthly, not an H+1 trigger.
- Detail: docs/INDIA_BENCHMARK_PANEL_OFFICIAL_SOURCE_CONTRACT_PART1_20261120.md (initial commit f6bf86267e32acb9d81b654ac4366b1c28dc5589; date correction commit 4cc47fb9e7d3347b9ce92f7282ba0d2c64b96e34).
- Acceptance: source locators mostly PASS with explicit rights/freshness limitations; raw archive/SHA-256 NOT_DONE; synchronized benchmark panel NOT_DONE; causal event study NOT_DONE; production NOT_AUTHORIZED.
- Next exact action: isolated raw capture of NSE NIFTY 50, selected NSE sector indices and India VIX CSV; separately capture U.S. Treasury 2Y/10Y, FRED broad USD and DEXINUS, Cboe VIX, and World Bank monthly Pink Sheet with native timestamps, raw bytes and SHA-256. Keep FBIL/PPAC/FPI freshness and rights gates separate. No production changes.


## India Benchmark Panel — NSE preview fixture / duplicate-row boundary audit Part 2 (2026-11-20)
- Reopened the Part-1 India Benchmark Panel source contract and current GCR queue; inspected official NSE All Reports and NSE Indices Historical Data/FAQ surfaces.
- Official NSE All Reports exposes Historical Index Data and India VIX date-filter controls/download; NSE Indices Historical Data exposes index selectors, date range, CSV output and separate TRI/NTRI data. NSE Indices FAQ states NIFTY 50 historical data available from 03-Jul-1990.
- Critical boundary: embedded page examples are not raw payloads. NIFTY 2019 preview repeats 01-Jan-2019 twice; India VIX preview heading says 01–05 Jan 2019 but displayed observation is 03-Sep-2018 twice; TRI preview repeats 01-Jan-2019. These are page-extraction/preview anomalies, not evidence of duplicate rows in downloadable source CSV. All embedded sample values rejected as ingestion evidence.
- No actual CSV/XLSX/ZIP bytes captured; no SHA-256, raw-payload duplicate test, session coverage test or benchmark panel created. Actual payload status NOT_CAPTURED/NOT_TESTED.
- Detail report: docs/INDIA_NSE_HISTORICAL_PREVIEW_FIXTURE_AND_DUPLICATE_ROW_BOUNDARY_AUDIT_PART2_20261120.md (commit c3fab39f2037f6324cdc147b661dfbf2b4c2c900).
- Next: small isolated capture of actual date-filtered NIFTY 50, broad-market companion and India VIX downloadable payloads; hash before parsing; validate interval, exact/conflicting duplicates, sessions/holidays, schema, OHLC and price-index/TRI identity. If automated route returns HTML/blocks, stop retries and use official manual download route. No silent deduplication or production changes.


## India Benchmark Panel — NSE actual raw-capture feasibility gate Part 3 (2026-11-20)
- Re-fetched the current continuity ledger, GCR queue, and India Benchmark Panel Parts 1–2 before work; reused existing source/preview findings and did not repeat completed locator or fixture audits.
- Reconfirmed official NSE All Reports, Historical Reports directory and NSE Indices Historical Data surfaces. The pages expose date controls and download UI, but the available read-only retrieval interface does not operate the controls or return the selected file bytes.
- No official direct-download/API contract was established from the inspected official pages; third-party endpoint descriptions were not treated as authorization. No undocumented API probe or access-control bypass.
- Actual NIFTY 50, broad-market companion and India VIX raw bytes remain NOT_CAPTURED; headers/MIME/length, file hash, parsed rows and duplicate/session QA NOT_DONE. This is a session execution-bridge limitation, not proof NSE blocks downloads.
- Detail report: docs/INDIA_NSE_ACTUAL_RAW_CAPTURE_FEASIBILITY_GATE_PART3_20261120.md.
- Next exact action: use a supported interactive browser/download route on the official NSE controls, or have the user attach the exact official downloads; hash unchanged bytes before parsing. Keep TRI/NTRI separate. No sample values, no silent deduplication, no production changes.

## India FPI — NSDL Archive public form contract audit (Continuation 76, 2026-11-20)
- Reused existing verified artifact 14524707532 (run 44515445620); downloaded ZIP size 184,876 bytes and independently recomputed SHA-256 29530f3d0913f3eed93afbeb0759ecb8131b4192c71e5928d79961df77c24c69, matching recorded digest.
- Inspected the exact archived NSDL Archive HTML. Identified ASP.NET POST form frmMonthly action ./Archive.aspx; state fields __VIEWSTATE, __VIEWSTATEGENERATOR, __EVENTVALIDATION; date fields txtDate (disabled initial text input) and hdnDate; calendar format %d-%b-%Y; hidden validation/export fields hdnFlag, HdnValexceldata; public postback targets btnSubmit1 (View Report) and btnExcel (Export to Excel).
- Initial GET contains no archive investment rows. Client script reveals the public control flow but not server-side period semantics or output schema. No POST was sent, no stale ViewState replayed, and no archive output or rows claimed.
- Detail report: docs/GCR_NSDL_ARCHIVE_PUBLIC_FORM_CONTRACT_AUDIT_CONTINUATION76_20261120.md.
- Next exact action: with a supported interactive browser, load fresh page state, select one explicit date via calendar, invoke View Report once, capture response bytes/headers/UTC/hash and inspect returned rows. If browser interaction is unavailable, keep archive NOT_DONE and do not guess a POST body. Do not repeat already-PASS capture/digest or 192/192 sector subtotal arithmetic.

## Continuation 77 — CDSL daily 18-Nov-2026 full-table arithmetic QA (2026-11-20)
- Reused existing verified artifact 14527092174 / run 44519322726; ZIP SHA-256 `83048ea0bc712b6a453270f8fb5c3c6755b579857ff2ad9eb7d53c8ba1778fbd` independently matched.
- Parsed archived official CDSL eServices daily HTML. Detailed cash route/scheme INR arithmetic 17/17 PASS; seven category subtotal identities 7/7 PASS; seven subtotal sums reproduce the published INR gross purchases/sales/net total exactly. USD component aggregation residual +0.0003 USDm is retained as display-rounding residual; published total unchanged.
- CDSL 18-Nov custodian/depository reporting semantics are not aligned to NSDL Latest 19-Nov mixed provisional-T-day/custodian-prior-day presentation. Matched-date provider variance remains NOT_COMPUTABLE.
- Detail report: docs/GCR_CDSL_DAILY_18NOV2026_FULL_TABLE_ARITHMETIC_QA_CONTINUATION77_20261120.md (blob SHA `181e041bc872d96586ead475092432b7bf8f187a`).
- Next: bounded CDSL archive/date-control contract audit using existing raw HTML only; no guessed postback. If unsupported, retain NOT_DONE and move to another independent official source task. Production, CORE-672, Engines A–E, selector/score and fixed 63-country cohort unchanged.


## Continuation 78 — CDSL daily archive static snapshot/freshness audit (2026-11-20)
- Reused verified artifact 14527092174 / run 44519322726; ZIP SHA-256 `83048ea0bc712b6a453270f8fb5c3c6755b579857ff2ad9eb7d53c8ba1778fbd` matched. Exact archived member `cdsl_daily_archive.html`: 73,784 bytes, SHA-256 `aa2a03c6621772e52b0b9ac52f11b525d82f1ce80539554302eda861145304df`.
- Manifest proves official GET to `https://www.cdslindia.com/Publications/ArchiveDataAfter2009.aspx`, HTTP 200, retrieved 2026-11-19T11:57:09.076562Z. Captured HTML contains no forms, inputs, selects, buttons or date/calendar controls.
- Static cash/derivatives headings both end 02-Mar-2026. Cash report contains one daily date plus March, 2026 YTD and cumulative aggregates; not a multi-date daily series. CDSL Latest in same ZIP reports 18-Nov-2026, a 261-calendar-day cutoff gap. Keep derivatives separate.
- Decision: static stale snapshot, no date-control contract in captured HTML; historical daily coverage UNKNOWN/NOT_ESTABLISHED. No hidden endpoint, guessed parameters, challenge bypass or repeat request. Detail report `docs/GCR_CDSL_DAILY_ARCHIVE_STATIC_SNAPSHOT_FRESHNESS_AUDIT_CONTINUATION78_20261120.md` (blob SHA `69597e2fbe40d859bfbccb4af165b6c10959c4a8`).
- Next: if supported interactive browser exists, inspect visible official UI only; otherwise advance to another unfinished official source. CDSL archive daily series excluded; matched-date NSDL/CDSL NOT_DONE; production NOT_AUTHORIZED.


## AO. Japan (JPN) Q2-2026 BOJ/MOF portfolio-flow source contract audit (2026-11-20)
- Selected as an independent India-transmission Tier-0 source-family task, not as a member or replacement of the fixed 63-country IMF EMDE cohort.
- Official BOJ BPM6 page confirms monthly portfolio asset/liability flows, separate asset/liability semantics, quarterly Regional BOP, and portfolio partner-economy coverage described for 45 economies. MOF schedule lists Q2-2026 Regional BOP release on 10-Nov-2026.
- BOJ public API/CSV/JSON capability and date-frequency conventions verified from official manuals. Exact portfolio series IDs, Q2 partner-country values, India row availability, raw bytes/hash and same-vintage status were not retrieved.
- Detail: docs/GCR_JAPAN_JPN_Q2_2026_BOJ_MOF_PORTFOLIO_FLOW_SOURCE_CONTRACT_AUDIT_20261120.md (commit 869e0fe8b91bb48b1f14fed170706e4b834bd76c).
- Status: source-family/contract PASS; exact bilateral extraction NOT_DONE; Japan→India transmission PARTIAL / NOT PASS; production NOT_AUTHORIZED.
- Next: inspect the official 10-Nov-2026 Q2 Regional BOP attachment or BOJ portfolio-by-counterparty series; capture/hash bytes, verify India partner coverage and separate asset/liability legs, and preserve vintage. No guessed API series code or aggregate substitution.


## AP. Japan JPN Q2-2026 — official Regional BOP India-row inspection (2026-11-20)
- Reopened current ledger, queue and Japan source-contract report. Followed the MOF official 10-Nov-2026 Q2 Regional BOP link to the 14-page MOF/BOJ PDF.
- Page 8 Assets and page 9 Liabilities have separate Portfolio Investment columns and an India row; unit is 100 million yen.
- India Q2-2026 asset cell is an em dash (—), not numeric zero; liability cell is 7,526 (100 million yen). No currency conversion.
- Official PDF retrieval/page inspection PASS; raw bytes/hash NOT_DONE because direct byte download failed in this execution environment.
- Japan national dual-leg validation remains PARTIAL / NOT PASS; asset NOT_REPORTED_IN_THIS_TABLE; production NOT_AUTHORIZED.
- Detail report updated: docs/GCR_JAPAN_JPN_Q2_2026_BOJ_MOF_PORTFOLIO_FLOW_SOURCE_CONTRACT_AUDIT_20261120.md.
- Next: inspect BOJ's official 45-economy Portfolio Investment Assets and Liabilities country-breakdown series for India Q2-2026; use exact metadata/series IDs, capture/hash original bytes, and preserve publication vintage. Do not treat dash as zero or infer from aggregate BOP.


## AQ. Japan JPN — BOJ 45-economy monthly portfolio country-breakdown, June 2026 (2026-11-20)
- Reopened current ledger, queue and Japan report; no repetition of Continuation 80's Q2 regional PDF inspection.
- BOJ official documentation: Portfolio Investment Assets Country Breakdown is by issuer economy; Liabilities Country Breakdown by transactor economy; both monthly and cover 45 economies.
- Official MOF June 2026 preliminary Portfolio Investment PDF (bppi202606.pdf), pp.4-5, has India rows in both country-breakdown tables; unit 100 million yen.
- India June Assets: total A 1,379 / D 2,056 / net -677; equity net -691; long-term debt net +14; short-term fields dashes.
- India June Liabilities: total A 1,187 / D 2,773 / net -1,586; equity 0/0/0; long-term debt A dash, D 920, net -920; short-term A 1,187 / D 1,852 / net -665. Components show net -1,585 vs published -1,586; retain published total and flag 1 unit residual. No dash-to-zero promotion.
- Assets component arithmetic matches displayed total. June is preliminary monthly, not Q2; Q2 aggregation and vintage bridge NOT_DONE. PDF bytes/hash not captured.
- Detail report updated in Continuation 81. Next: inspect April/May 2026 monthly portfolio PDFs and vintage, then compare monthly series with 10-Nov-2026 Q2 regional release.
- Production NOT_AUTHORIZED; fixed cohort and production invariants unchanged.


## AR. Japan JPN — April/May 2026 India monthly portfolio asset/liability rows (Continuation 82)
- Official MOF April and May preliminary portfolio PDFs inspected via release-date links. India rows present in both Assets Country Breakdown and Liabilities Country Breakdown for both months; unit 100 million yen.
- April Assets A/D/net 739/1,487/-747; Liabilities 2,070/2,601/-531.
- May Assets 789/1,434/-645; Liabilities 64/1,371/-1,307.
- Combined with June Continuation 81, visible India rows exist for both legs across Apr-Jun. The unadjusted three-month monthly net sums (-2,069 assets; -3,424 liabilities) are not accepted as Q2 totals: preliminary vintage, sign/definition and quarterly bridge are NOT_ESTABLISHED. Q2 Regional BOP asset dash and liability 7,526 remain separately reported; no reconciliation inferred.
- No PDF raw bytes/hash captured. Production NOT_AUTHORIZED; fixed 63-country cohort and production invariants unchanged.
- Detail: docs/GCR_JAPAN_JPN_Q2_2026_BOJ_MOF_PORTFOLIO_FLOW_SOURCE_CONTRACT_AUDIT_20261120.md, Continuation 82.
- Next: official historical/revised-vintage and definition bridge; if absent, keep monthly and quarterly series separate.


## AS. Japan JPN — official revision-vintage and partner-classification boundary (Continuation 83)
- MOF: Preliminary/Second Preliminary monthly PDFs are temporary; latest values are in Historical Data; annual BOP revision each April.
- BOJ: monthly portfolio assets classified by issuer economy; liabilities by transactor economy (45 economies each). Monthly preliminary release lag two months; Regional BOP quarterly release lag five months. Monthly portfolio annual revision in April of following two years; Regional BOP annual revision in May of following two years.
- Q2-2026 Regional BOP released 10-Nov-2026; no assumption of same-vintage with April/May/June monthly preliminary PDFs. Liability counterparty may reflect foreign transactor/custodian, not ultimate investor residence.
- Monthly arithmetic sums (-2,069 assets; -3,424 liabilities) not validated Q2 values. Quarterly asset dash is not zero; liability 7,526 remains separately recorded.
- BOJ monthly/quarterly ZIP flat-file links identified but ZIP retrieval failed in current environment; raw bytes/hash and exact India series IDs remain NOT_DONE.
- Detail report: docs/GCR_JAPAN_JPN_Q2_2026_BOJ_MOF_PORTFOLIO_FLOW_SOURCE_CONTRACT_AUDIT_20261120.md, Continuation 83.
- Status: policy/definition boundary PASS; same-vintage reconciliation NOT_ESTABLISHED; raw capture and exact codes NOT_DONE; production NOT_AUTHORIZED.
- Next: supported ZIP-capable retrieval of BOJ flat files + code/specification list; verify India series codes/values before any join.


## AT. Japan JPN — BOJ BP01 API/flat-file retrieval bridge (Continuation 84)
- Official BOJ API manual specifies BP01 metadata `getMetadata` and exact series `getDataCode` endpoints; CSV/JSON; daily-updated metadata; request limits 250 series and 60,000 points.
- Official series-code XLSX URL identified: https://www.boj.or.jp/en/statistics/br/bop_06/data/exbpsm6a.xlsx . Official flat-file ZIPs identified: https://www.stat-search.boj.or.jp/info/bp_m_en.zip and https://www.stat-search.boj.or.jp/info/regbp_q_en.zip .
- Official statistics taxonomy confirms monthly portfolio asset/liability country-breakdown totals and instrument subseries; quarterly Regional BOP includes India. This is not exact code/value proof.
- XLSX/ZIP retrieval rejected by current web/container bridge; API metadata endpoint inaccessible through current bridge; no raw bytes/hash, exact India series codes or values captured. No guessed codes.
- Detail: Japan report Continuation 84. Status: API contract/taxonomy PASS; exact series codes/data NOT_DONE; same-vintage reconciliation NOT_ESTABLISHED; production NOT_AUTHORIZED.
- Next: supported API/HTTP client or user-provided official BOJ files; fetch metadata, identify exact India codes, retrieve and hash exact observations before parsing.


## AU. Japan JPN — BOJ monthly 45-economy vs quarterly 33-economy partner universe (Continuation 85)
- Official BOJ confirms monthly portfolio asset/liability country breakdown covers 45 economies; quarterly Regional BOP covers 33. India is included in both, but universes are distinct.
- Monthly asset country attribution = issuer economy; monthly liability = transactor economy; quarterly Regional BOP remains a separate partner-economy product.
- BP01 metadata API call via current retrieval bridge returned inaccessible/no body. Public main time-series table is only broad account net balances, not portfolio country breakdown. No guessed codes.
- Status: universe distinction PASS; exact India series IDs/data/raw hash NOT_DONE; cross-product equivalence NOT_ESTABLISHED; production NOT_AUTHORIZED.
- Detail report Continuation 85. Next: supported HTTP/API client or official metadata CSV upload; hash raw metadata, identify exact codes and query separate monthly/quarterly observations.


## AV. Moldova MDA — BNM Q2-2026 detailed BPM6 BOP source gate (Continuation 86)
- MDA confirmed in existing fixed 63-country Q2-2026 both-leg cohort; no rebuild/IMF re-query. No dedicated MDA dual-leg report found in repository.
- Official BNM Q2 release (30-Sep-2026) shows portfolio investment only as net EUR -24.9m; separate asset/liability legs are not in the release graphic.
- BNM official detailed BPM6 interactive report generator has quarter/year/currency selectors, Generate/Export controls, Statistical Series and Metadata tabs. Current read-only extraction cannot execute controls or return generated export bytes.
- Q2 XLSX locator found, but raw bytes/hash and exact series not captured. MDA remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_MOLDOVA_MDA_Q2_2026_BNM_DETAILED_BOP_SOURCE_GATE_CONTINUATION86_20261120.md.
- Next: supported interactive browser export or user-supplied official BNM Q2 workbook; capture/hash untouched bytes, extract separate asset/liability series and definitions. Do not infer legs from net -24.9m.


## AW. Morocco MAR — Office des Changes Q2-2026 dual-leg extraction and IMF exact-row diagnostic (Continuation 87)
- MAR selected from existing fixed 63-country Q2-2026 both-leg cohort after preflight; no prior MAR dedicated report found. MDA Continuation 86 was not repeated; its interactive-export blocker remains recorded.
- Official Office des Changes Q2-2026 preliminary BOP PDF, million MAD, explicitly reports net acquisition of assets +4,848, net incurrence of liabilities +36,933 and balance -32,085. Component arithmetic and balance identity all exact at published precision.
- Ministry DSBB summary separately shows assets +4,848 and liabilities -36,933; the latter is an alternate signed presentation, not a second observation.
- Existing IMF panel artifact reused (run 44474218174 / artifact 14505862034; ZIP SHA 1a1a184f3689e04ff75d4433b44904083a33e18bdc70f096c3e9919900ebeb4f). Correct MAR Q2 raw rows (verified by exact COUNTRY=MAR filter): A_NFA_T +523,948,820.8007525 USD; L_NIL_T +3,991,543,275.295832 USD, both ACTION=R, SCALE=6, PRECISION=6, DERIVATION_TYPE=O.
- Correct MAR asset/liability directions agree with Office des Changes explicit net acquisition/net incurrence signs. Earlier MDA rows copied into MAR and asset-sign-conflict statement are withdrawn; see Continuation 88 correction.
- MAD/USD Q2 conversion convention and observation-vintage bridge not established; no numeric FX comparison. National PDF raw bytes/hash not captured.
- MAR national dual-leg extraction/arithmetic PASS; IMF exact-row recovery/country-key correction PASS; directional agreement PASS; FX comparison NOT_DONE; same-vintage NOT_ESTABLISHED; MAR PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_MOROCCO_MAR_Q2_2026_OFFICE_DES_CHANGES_IMF_DUAL_LEG_SOURCE_RECONCILIATION_CONTINUATION87_20261120.md.
- Next: official MAD/USD Q2 convention and Office des Changes BPM6 sign methodology, then numeric separate-leg comparison and vintage bridge. No re-query or cohort rebuild.


## AX. Morocco MAR — Continuation 88 country-key correction and independent QA
- Critical correction: Continuation 87 mistakenly copied exact IMF MDA values into MAR section. Reopened existing hash-verified artifact and filtered exact COUNTRY=MAR, TIME_PERIOD=2026-Q2, BOP_ACCOUNTING_ENTRY.
- Correct MAR rows: A_NFA_T +523,948,820.8007525 USD; L_NIL_T +3,991,543,275.295832 USD; both ACTION=R, SCALE=6, PRECISION=6, DERIVATION_TYPE=O. ZIP and panel SHA independently recomputed and matched.
- Correct MAR IMF asset/liability directions are positive and directionally agree with Office des Changes +4,848/+36,933 million MAD. Previous asset sign-conflict claim withdrawn. No numeric MAD/USD comparison absent official conversion convention/vintage.
- Detail report corrected in place with Continuation 88 correction note. MAR remains PARTIAL / NOT PASS; FX comparison NOT_DONE; same-vintage NOT_ESTABLISHED; aggregate NOT_AUTHORIZED.
- Lesson: exact country + period + accounting-entry assertions before copying archived rows into a country report.


## AY. V11.4 — Forward-Label V2 research-only acceptance specification (Continuation 89)
- Added docs/V11_4_FORWARD_LABEL_V2_RESEARCH_ONLY_ACCEPTANCE_SPEC_CONTINUATION89_20261120.md (commit 099bc6ec6edc51af0897a985b4226b703781628f).
- Defines exact T+1..T+h exchange-session joins, full-window maturity, explicit incomplete/quarantine states, point-in-time identity and feature/vintage leakage gates, corporate-action/duplicate handling, denominator conservation, canonical row-ledger serialization, exact JSON/CSV count parity and independent metric recomputation.
- Makes prior H+5 JSON/CSV 613-vs-616 count mismatch a mandatory gate; preserves H+3 >=50 fully matured observations per State; DATA_CONTAMINATED remains UNKNOWN/quarantined.
- Test-only fixtures cannot enter market metric denominators. Jobs <10 minutes. No new data collection or workflow dispatch.
- Specification only; implementation and production admission remain NOT_AUTHORIZED pending explicit user approval and all acceptance gates. Existing V11.4 remains BLOCKED / NOT_ADMISSIBLE; V11.3 and GCR remain closed under their own gates.


## AZ. V11.4 — Forward-Label V2 specification independent review (Continuation 90)
- Added docs/V11_4_FORWARD_LABEL_V2_SPECIFICATION_INDEPENDENT_REVIEW_CONTINUATION90_20261120.md (commit 6e8681739faf02ae06716a7b52c9521ff41c6c61).
- Independent document-level review against the general rolling-backtest acceptance contract: 12/12 checklist items PASS (source provenance, session spine/identity, maturity, leakage, real-row hand-check, denominator, JSON/CSV parity, independent recomputation, H+3 >=50 per-State, runtime, v1/v2 isolation, approval boundary).
- Document review only; no implementation/test/data/metrics verification. H+5 613-vs-616 mismatch remains unresolved.
- Implementation NOT_AUTHORIZED pending explicit user approval; V11.4 remains BLOCKED / NOT_ADMISSIBLE; production NOT_AUTHORIZED.


## BA. Morocco MAR — official FX and BPM6 sign methodology (Continuation 91)
- Added docs/GCR_MOROCCO_MAD_USD_FX_AND_BPM6_SIGN_METHODOLOGY_AUDIT_CONTINUATION91_20261120.md (commit a8ecc9189d2f589cfce5d6fa57eebf248c80dac1).
- IMF SDDS Morocco metadata and Office des Changes 2019 methodology confirm BPM6 financial-account columns are net acquisition of assets / net incurrence of liabilities and transactions are recorded net, primarily at settlement. IMF BPM6 confirms increases in assets/liabilities positive, decreases negative; financial-account balance assets minus liabilities.
- BAM 2024 official USD/MAD reference methodology: volume-weighted interbank trade average 08:30–15:30 when thresholds met; otherwise 5-minute median bid/ask midpoint averages; daily publication at 16:15; possible same-day republication. Crucially BAM states reference rates are mainly for revaluation and not intended as FX transaction reference.
- BAM API portal lists Cours de change V1, but no historical Q2 raw series/revision metadata or Office des Changes flow conversion convention established. No unsupported quarterly conversion made.
- MAR national and corrected IMF asset/liability directions agree under BPM6 increase-positive semantics. Magnitude comparison NOT_DONE; same-vintage NOT_ESTABLISHED; MAR PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next: find explicit Office des Changes transaction FX conversion rule; if unavailable, advance to next cohort member without inferred conversion.


## BB. Morocco MAR — BOP vs settlement FX conversion scope (Continuation 92)
- Added docs/GCR_MOROCCO_Q2_2026_TRANSACTION_FX_CONVERSION_SCOPE_AUDIT_CONTINUATION92_20261120.md (commit bf6af30f4a4623f9a590405b3d31e51a0d8d6748).
- Official settlement-balance methodology records MAD countervalue using rate applied at payment execution, but explicitly distinguishes actual settlements from BOP transactions whether settled or deferred. This rule cannot be applied wholesale to portfolio BOP flows.
- Current Office des Changes BPM6 report says bank settlement data are principal financial-account source, but no portfolio-specific foreign-currency conversion rule found in inspected methodology. BAM daily reference rate is not accepted as proxy.
- No conversion computed; MAR remains PARTIAL / NOT PASS; numeric comparison NOT_DONE; same-vintage NOT_ESTABLISHED; aggregate/production NOT_AUTHORIZED.
- Next: portfolio-investment metadata/technical fiche; if it does not specify the rate rule, close MAR conversion as NOT_ESTABLISHED and move to next fixed cohort member.


## BC. Morocco MAR — portfolio metadata and current BOP presentation (Continuation 93)
- Official 2013 “Compte d’opérations financières” metadata records a historical gross credit/debit national-application statement despite BPM6 net-flow recommendation; its date is 14-Oct-2013.
- Current Office des Changes 2024 annual report p.59 states financial account net assets/liabilities presentation; p.60 defines portfolio as negotiable equity/debt securities; p.36 reports net portfolio assets +4,864 MDH, liabilities +3,886 MDH, balance +978 MDH. Current evidence supports net presentation. Preserve old fiche as historical/version conflict.
- Related portfolio-specific metadata fiche link (details/87) timed out; no currency/valuation/FX conversion convention obtained. Official flow-chronology metadata says national recording at settlement, accrual when available; not an FX rule.
- No MAD/USD conversion, no BAM proxy, no arithmetic mean or quarter-end rate. MAR remains PARTIAL / NOT PASS; FX convention NOT_ESTABLISHED; numeric comparison NOT_DONE; same-vintage NOT_ESTABLISHED; aggregate/production NOT_AUTHORIZED.
- Report create response commit c86b71dd38d21ce9312be470cf1c41f251ceb7b2, but subsequent path fetch 404 and retry 422 requiring sha; report artifact not independently verified. Findings and limitations are preserved here.
- Decision: close this public metadata route as NOT_ESTABLISHED and advance fixed cohort. Revisit only on a new current versioned official portfolio fiche/FX methodology.


## BD. Nepal NPL — NRB BPM6 byte-route closure (Continuation 94)
- Added docs/GCR_NEPAL_NPL_Q2_2026_NRB_BPM6_BYTE_ROUTE_CLOSURE_CONTINUATION94_20261120.md (commit 3d578a8d292a8373f40403094752e297c031b2b5).
- NRB External Sector BPM6 workbook locator remains official, but web XLSX retrieval and separate byte-download route both blocked. No workbook bytes/hash/sheets/values. NSDP XML is stale 2024-Q1; Monthly Banking & Financial Statistics is wrong source family and remains rejected.
- NPL remains PARTIAL / NOT PASS; Q2 legs not extracted; period basis/sign/unit/vintage NOT_ESTABLISHED; aggregate/production NOT_AUTHORIZED.
- Exact URL route closed; do not repeat without a new supported mechanism. Advance fixed cohort to next eligible member after preflight. No IMF query or cohort rebuild.


## BE. Romania ROU — BNR/ECB Q2-2026 portfolio source gate (Continuation 95)
- ROU is present in the immutable 63-country Q2-2026 both-leg cohort; repository search found no dedicated ROU national dual-leg report. Selected after NPL Continuation 94 closed the exact NRB XLSX route.
- IMF SDDS/DQAF confirms BNR as compiler, BPM6, separate net asset/liability dissemination, quarterly release timing and ongoing revisions. ECB BPS catalogue exposes Romania monthly portfolio-liability transaction series with National Bank of Romania as source; monthly collection indicator says “summed through period”. Inspected quarterly transaction listing was last updated 17-Apr-2026, before Q2.
- Exact ECB SDW API asset/liability CSV requests for Apr-Jun 2026 both inaccessible via current bridge. No bytes, values or hashes; no Q2 national observations admitted. ROU PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_ROMANIA_ROU_Q2_2026_BNR_ECB_PORTFOLIO_SOURCE_GATE_CONTINUATION95_20261120.md (commit 4157f08081d19e8876ad1561e4f8f293157230e7; verified blob SHA 37f744511aeab33539d1fca15be0bce08536cd90).
- Next: supported official BNR/ECB retrieval of both separate Q2 legs with raw-byte hash and vintage; do not sum monthly rows without confirmed flow semantics. Reuse archived IMF rows; no IMF query/cohort rebuild.


## BF. Romania ROU — ECB/BNR methodology and retrieval boundary (Continuation 96)
- New official IMF DSBB metadata confirms BNR portfolio coverage is partial due incomplete external-custodian information.
- ECB 2025 BOP/IIP e-book §7.3 states Romania uses monthly security-by-security stocks and derives monthly portfolio flows from stock changes, with price, FX and other changes separately compiled; assets use CSDB reference data; external-custodian-held Romanian debt securities are not covered; liabilities use residual approach and SHSDB inputs.
- Exact ECB API asset/liability retrieval for Q2-2026 remains blocked; asset portal metadata only and liability page 503; no raw bytes/hash/values. ROU PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_ROMANIA_ROU_Q2_2026_ECB_BNR_METHODOLOGY_RETRIEVAL_BOUNDARY_CONTINUATION96_20261120.md (commit ba48066871b9fc5c0cb279b933abc25232d1f175; verified blob SHA 6f3c046255ada664589286bdae276606588cc9a4).
- Close current identical ECB API route. Revisit only on a new supported BNR interactive/data-set or byte-preserving ECB route. Continue fixed cohort only after next-country preflight; no IMF re-query or cohort rebuild.


## BG. Rwanda RWA — BNR Q2-2026 portfolio source gate (Continuation 97)
- RWA selected as next country after ROU from immutable 63-country Q2-2026 cohort. Preflight checked current Master Ledger, GCR queue, cohort and ROU 95/96 reports; no dedicated RWA report existed. No cohort rebuild or IMF re-query.
- BNR External Sector Statistics page says BOP/IIP is BPM6 and lists a Balance of Payment item dated 30-Jun-2026; JavaScript portal prevented exact file URL/bytes resolution.
- BNR Annual Report 2024-2025 Appendix 14 has fiscal-year separate portfolio assets/liabilities in USDm; FY2024/25 12.1 / 6.3, net 5.8; FY2022/23 50.2 / -58.4, net 108.6. Historical arithmetic diagnostic only; not Q2 data and not a proven IMF key bridge.
- BNR October 2026 MPFSS Table 12 has 2026H1 net-only portfolio +14 USDm; no separate legs or Q2. Direct annual PDF byte download failed; no raw-file SHA/receipt.
- RWA Q2 national asset/liability observations NOT_CAPTURED; comparison NOT_DONE; PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_RWANDA_RWA_Q2_2026_BNR_PORTFOLIO_SOURCE_GATE_CONTINUATION97_20261120.md (commit ef71745ec25c570886974883bbe9cd194cba2547; verified blob SHA af725eba157789e16e65a783e886d96f66fdc727).
- Next: supported retrieval of BNR 30-Jun-2026 BOP dataset, raw-byte archival and separate leg inspection. No FY proration, net inference, IMF re-query or cohort rebuild.


## BH. Rwanda RWA — official source-family rejection / quarter-boundary audit (Continuation 98)
- New NISR official Q2-2026 external goods trade report found (exports 548.98, imports 1,606.39, re-exports 179.59, trade balance -877.81 USDm). Rejected for portfolio BOP legs: goods trade is the wrong source family.
- BNR August MPFSS is Q1 summary without portfolio legs; October MPFSS is H1 net-only +14 USDm; both rejected for Q2 dual-leg comparison. BNR 30-Jun-2026 BOP portal item remains JS-only; exact locator/bytes unresolved.
- RWA remains PARTIAL / NOT PASS; Q2 A_NFA_T/L_NIL_T NOT_CAPTURED; comparison NOT_DONE; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_RWANDA_RWA_Q2_2026_OFFICIAL_SOURCE_FAMILY_REJECTION_CONTINUATION98_20261120.md (commit 1f8997f5c491f62c494fb77494ce1a43537fedcf; verified blob SHA 001cc1fc2d6f698566206a7e746871d9eba1ee90).
- Close identical JS-only route; advance only after fixed-cohort preflight if no new supported BNR direct dataset/API. No IMF re-query or cohort rebuild.


## BI. Solomon Islands SLB — CBSI Q2-2026 portfolio source/sign-conflict audit (Continuation 99)
- SLB is next after RWA in fixed 63-country Q2 cohort; both IMF legs present. Preflight checked current Master Ledger, GCR queue, RWA Continuation 98, cohort and existing SAU report; no duplicate SLB report. No cohort rebuild/IMF re-query.
- CBSI official BOP page states BPM6 and quarterly/annual BOP; latest 2026-Q2. June 2026 Quarterly Review Table 1.17 (SBDm) reports Q2 portfolio financial assets +38 and liabilities dash/nil.
- Chapter IV narrative instead describes portfolio investment as deficit SBD 38m. Unresolved internal sign/presentation conflict; do not flip sign or infer IMF leg mapping. Table 1.14 portfolio IIP assets 373 SBDm is a stock and not a flow.
- Archived IMF panel fetch for large file returned empty content (blob SHA 2a8db2878cac6323bbad74ffa4035dc70e5e6b98); no exact SLB IMF rows captured and no new IMF query. CBSI PDF byte download failed; no SHA. FX/vintage bridge not established.
- Report: docs/GCR_SOLOMON_ISLANDS_SLB_Q2_2026_CBSI_PORTFOLIO_SOURCE_SIGN_CONFLICT_CONTINUATION99_20261120.md (commit 0552b4e1f7aa429c1e0c213235b7d5f25fa007e7; verified blob SHA 7a696af5f0562941f59363d10bb6b58199319049).
- SLB PARTIAL / NOT PASS; comparison NOT_DONE; aggregate NOT_AUTHORIZED. Next: official CBSI sign-methodology note, exact archived IMF row retrieval without re-query, transaction FX/vintage bridge, raw PDF archival. Do not admit until conflict resolved.


## BJ. El Salvador SLV — BCR Q2-2026 portfolio source-family gate (Continuation 100)
- SLV is next after SLB in immutable 63-country Q2 cohort; both IMF legs present. Preflight checked current Master Ledger, GCR queue, SLB report, exact-sample receipt and cohort; no dedicated SLV report found. No cohort rebuild/IMF re-query.
- BCR June-2026 financial statement has USD-thousand “Inversiones en el Exterior (Neto)” balance-sheet stocks (Mar 3,834,678.3; Jun 4,233,089.5). Rejected as BOP transactions; stock difference is not a transaction.
- IMF staff 2025 EFF/Article IV annual BPM6 BOP table includes separate portfolio assets/liabilities but is annual and partly staff-estimated; context only, not Q2 national data.
- Existing exact sample excludes SLV; large panel fetch empty; exact IMF rows NOT_CAPTURED. Q2 national asset/liability NOT_CAPTURED; SLV PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_EL_SALVADOR_SLV_Q2_2026_BCR_PORTFOLIO_SOURCE_FAMILY_GATE_CONTINUATION100_20261120.md (commit 94cec1b68b19e8fef099bc4ccbf2083cfaa7a286; verified blob SHA 658b83d795529e9eecd99879039e6e8bcdb6a8c3).
- Next: BCR official Q2 BOP dual-leg table; raw bytes/vintage/SHA-256; retrieve archived IMF exact rows without re-query. No stock-as-flow or annual proration.


## BK. Serbia SRB — NBS BPM6 Q2-2026 portfolio dual-leg source gate (Continuation 101)
- SRB is the next member after SLV in the immutable 63-country Q2-2026 both-leg cohort; no dedicated SRB national dual-leg report found in preflight. Re-fetched Master Ledger, GCR queue, SLV Continuation 100 and cohort; no cohort rebuild or IMF re-query.
- NBS Statistical Bulletin September 2026, Table 2.3, page 105, is an official BPM6 monthly BOP table in EURm with separate portfolio asset and liability transaction rows; data are preliminary and subject to revision.
- Q2 sums from monthly rows: assets Apr +149, May -25, Jun +124 = **+248 EURm**; liabilities Apr -19, May +3,932, Jun +199 = **+4,112 EURm**; net row Apr +168, May -3,957, Jun -75 = **-3,864 EURm**. Identity 248−4,112=-3,864 and monthly net sum agree.
- The unusual May liability +3,932 EURm is retained exactly as published and requires independent verification against the NBS downloadable series/subsequent vintage. No silent correction, net-to-leg inference or sign transform.
- Exact IMF archived SRB rows NOT_CAPTURED; raw PDF bytes/byte count/SHA-256 NOT_CAPTURED; IMF concept/sign bridge and same-vintage alignment NOT_ESTABLISHED; two-leg comparison NOT_DONE. SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_SERBIA_SRB_Q2_2026_NBS_BPM6_PORTFOLIO_DUAL_LEG_SOURCE_GATE_CONTINUATION101_20261120.md (create commit a2ae592c6416ee54786be29c684f8bf753056312).
- Next: raw-byte archive/hash official NBS PDF; independently verify May liability value and any subsequent revision; retrieve exact archived IMF SRB rows without new query; establish official sign/concept/vintage bridge and compare legs separately.
- ₹0; no cohort rebuild, IMF re-query, stock-as-flow, net-to-leg inference, FX inference, sign flip or production changes. UNKNOWN is never PASS.


## BL. Serbia SRB — archived IMF exact Q2-2026 dual-leg extraction (Continuation 102)
- Preflight re-fetched Master Ledger (blob SHA c57d93a381c4a6cee039c0d2bd58f64410c33aae), GCR queue (blob SHA 4281684d9c879c1ce62ca8a8ececebf3ac365c6b), SRB Continuation 101 (blob SHA ca0eb8844ab9d14a378f4278506f363fdf776c65), and immutable cohort (blob SHA 31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8). NBS Q2 extraction/arithmetic already complete; no repeat.
- Previous large-file fetch returned empty, but the existing archived IMF normalized panel blob SHA `2a8db2878cac6323bbad74ffa4035dc70e5e6b98` was retrieved successfully via Git blob SHA (1,849,027 characters). No IMF query, no cohort rebuild.
- Exact SRB 2026-Q2 rows captured: A_NFA_T raw 288,993,091.8400176 USD, SCALE=6 => USD 288.9930918400176m; L_NIL_T raw 4,782,903,852.31975 USD, SCALE=6 => USD 4,782.90385231975m. Both Q/P_F. Embedded source file SHA256s: asset 677054017f5d3ae5fdd0403d7341588ebf43ad8b54124ae1b616bf323229326e; liability 713b7a3000712e2ffb07cd574d08d7e6f3c02a6b2573ce4b40d06e0458cd7bba.
- NBS Q2 EURm remains +248 assets / +4,112 liabilities / -3,864 net. September bulletin itself confirms May liabilities +3,932 EURm; this is same-document confirmation only, not independent later-vintage verification.
- USD↔EUR transaction conversion basis, sign/concept mapping and same-vintage alignment remain NOT_ESTABLISHED; separate-leg comparison NOT_DONE. NBS raw PDF bytes/hash NOT_CAPTURED. SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_SERBIA_SRB_Q2_2026_ARCHIVED_IMF_EXACT_DUAL_LEG_ROW_EXTRACTION_CONTINUATION102_20261120.md (create commit daed219c211da0290f74c1c5c27af11723adbeb3).
- Next: independent NBS May observation/vintage check; capture PDF bytes/hash; establish official transaction FX/sign/concept bridge; then compare legs separately.
- ₹0; no IMF re-query, no cohort rebuild, no inferred FX, no sign flip, no net-to-leg inference, no production changes. UNKNOWN is never PASS.


## BM. Serbia SRB — NBS BPM6 sign / transaction-FX methodology and later-vintage route (Continuation 103)
- Preflight re-fetched Master Ledger (blob SHA bd4259ad6176cbbcd0d481c12c012efff63f7493), GCR queue (blob SHA 250e3cce04832837cf942b6cd285c62db825b7a2), SRB Continuation 102 (blob SHA 874f1908814137b67c0d4032752b73dd3a29e207), and Continuation 101 (blob SHA ca0eb8844ab9d14a378f4278506f363fdf776c65). Excluded all completed cohort, NBS Q2 extraction/arithmetic and IMF row retrieval work.
- Official NBS BPM6 Explanatory Notes state original-currency transactions are converted to reporting currency using the official NBS middle exchange rate on the transaction date; increases in assets/liabilities are positive, decreases negative; net=assets−liabilities; portfolio includes <10% equity and debt securities.
- NBS-side sign convention PASS; NBS transaction-date FX methodology PASS. This does not produce an exact conversion of aggregate quarterly EUR totals to IMF USD totals; no transaction-level amounts/dates in the monthly aggregate table, so no generic monthly/quarterly FX substitution.
- NBS official BOP page lists September 2026 monthly BPM6 XLS and detailed XLS; 18-Nov-2026 September developments also listed. This is a later vintage candidate for May 2026 revision check. Current retrieval bridge rejected XLS content type (400 unsupported); no workbook bytes/sheets/values/hash. May revision NOT_DONE.
- IMF A_NFA_T/L_NIL_T mapping and same-vintage alignment remain NOT_ESTABLISHED; exact IMF rows remain CAPTURED in Continuation 102. SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_SERBIA_SRB_Q2_2026_NBS_BPM6_SIGN_FX_METHODOLOGY_AND_REVISION_ROUTE_CONTINUATION103_20261120.md (create commit 97226fa883b88f0546b4b72e92ae10fa602c731f).
- Next: obtain NBS September 2026 XLS and detailed XLS via byte-preserving route; verify May 2026 revised observations; retrieve IMF metadata for exact sign/concept mapping; do not FX-convert EUR aggregates with a generic rate.
- ₹0; no IMF query, cohort rebuild, synthetic data, inferred FX, sign flip or production changes. UNKNOWN is never PASS.


## BN. Serbia SRB — IMF BPM6 A/L + portfolio code bridge; NBS Sep-2026 vintage evidence limit (Continuation 104)
- Preflight re-fetched Master Ledger (blob SHA e0a7e5641a17363311ce4372f75fba5369be6f73), GCR queue (blob SHA 0888f0895bfd817cbda671d4e9831ed09d5af032), SRB Continuation 103 (blob SHA a6a19a1521d8c405c25cd1e8129912fdc2c80d61), Continuation 102 (blob SHA 874f1908814137b67c0d4032752b73dd3a29e207), and Continuation 101 (blob SHA ca0eb8844ab9d14a378f4278506f363fdf776c65). Excluded completed NBS sign/FX method, Q2 aggregation and IMF exact row extraction.
- Official IMF BPM6 Compilation Guide Appendix 7 A7.7 states accounting-entry codes N=net, A=assets, L=liabilities; Table A7.2 identifies 3B=Portfolio investment. IMF BPM6 Manual 6.54 defines portfolio investment as cross-border debt/equity securities other than direct investment/reserve assets. This supports standards-level semantic mapping of archived A_NFA_T/L_NIL_T with P_F to NBS separate portfolio assets/liabilities; national scope/timing/valuation equivalence remains NOT_ESTABLISHED.
- Official NBS September developments PDF (dated 18-Nov-2026, 7 pages) inspected; reports Jan-Sep 2026 net portfolio inflow EUR 4.4bn. Context only; no separate May monthly legs or revision values. No net-to-leg inference.
- NBS monthly and detailed XLS links still return 400 unsupported content-type application/vnd.ms-excel; no workbook bytes/sheets/values/hash. May revision NOT_DONE.
- Report: docs/GCR_SERBIA_SRB_Q2_2026_IMF_BPM6_CODE_BRIDGE_AND_LATER_VINTAGE_LIMIT_CONTINUATION104_20261120.md (create commit 43cbf03ef895535ad10d05cd56673012d3b86a9d).
- Updated gate: standards-level IMF/NBS semantic bridge PASS; national coverage/timing/valuation equivalence NOT_ESTABLISHED; exact IMF rows CAPTURED; May later-vintage legs NOT_CAPTURED; USD/EUR transaction-weighted bridge NOT_ESTABLISHED; dual-leg comparison NOT_DONE; SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next: byte-preserving official XLS/CSV retrieval; May revision check; transaction-weighted FX or official USD presentation; then separate leg comparison.
- ₹0; no IMF query, cohort rebuild, generic FX, net inference or production changes. UNKNOWN is never PASS.


## BO. Serbia SRB — NBS alternate public data-route audit / next vintage gate (Continuation 105)
- Preflight re-fetched Master Ledger (blob SHA 554fa175e22b21db928da579a05ffc63d267fda0), GCR queue (blob SHA ca9822d94a496ec27b5665d2c223c548b800a7fa), Continuation 104 (blob SHA fd1253e3c6f9b2681a825a756c4a88252f83ee80). PASS work skipped.
- NBS BOP page exposes September 2026 monthly and detailed BPM6 XLS workbooks; both XLS routes still fail web retrieval with HTTP/tool-side 400 unsupported content type. No workbook bytes/sheets/values/hash captured.
- NBS Statistical Bulletin “Data series in XLS format” link resolves to generic Statistics landing page; no separately exposed CSV/HTML monthly BOP flow series or official USD separate-leg series found in inspected public page/search results. This is a scoped NOT_FOUND, not proof that no archive endpoint exists.
- Official release calendar lists 3-Dec-2026 for October 2026 Statistical Bulletin; future vintage only, not current evidence.
- Report: docs/GCR_SERBIA_SRB_Q2_2026_NBS_ALTERNATE_DATA_ROUTE_AND_NEXT_VINTAGE_GATE_CONTINUATION105_20261120.md (create commit d82302447ca36e0700af3de96d5c0f8561d0340d).
- May 2026 later-vintage separate legs NOT_CAPTURED; USD bridge NOT_ESTABLISHED; national scope/timing/valuation equivalence NOT_ESTABLISHED; SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next: inspect NBS archive form's underlying endpoint via approved byte-preserving route; re-check October 2026 bulletin after scheduled 3-Dec-2026 release; no currency assumption or generic FX.
- ₹0; no IMF re-query, cohort rebuild, synthetic data, generic FX, net-to-leg inference or production changes. UNKNOWN is never PASS.


## BP. Serbia SRB — NBS archive form schema / authenticated web-service gate (Continuation 106)
- Preflight re-fetched Master Ledger (blob SHA b3d818fa8ad5d5ea3a2c5c2efad82cdd7c222edc), GCR queue (blob SHA aa260f77f4a282db6246ebdd6ecc147a1b2489eb), Continuation 105 (blob SHA 916a9d07c1e15f36a24bfe3d28b11c7958e6c90a). PASS work excluded.
- Official NBS BOP page confirms two archive UI forms (monthly BPM6 and detailed BPM6), each shown as Select + five Input controls + Show. Web text extraction does not expose DOM field names, option values, form action, query params or generated download URL. No endpoint guessed.
- Official NBS web-service system requires completed/certified application; NBS issues username/password/licence code after account creation. This is an authenticated route, not used; no application/contact made. Whether the archive UI requires those credentials remains UNKNOWN.
- Report: docs/GCR_SERBIA_SRB_Q2_2026_NBS_ARCHIVE_FORM_AND_WEBSERVICE_ACCESS_GATE_CONTINUATION106_20261120.md (create commit b7309fd69b0783ca4bdc6a4bea9c2de34b6bec40).
- XLS bytes/sheets/values/hash and May later-vintage separate legs NOT_CAPTURED; USD series NOT_LOCATED; transaction FX bridge NOT_ESTABLISHED. SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next: inspect live archive form DOM and submission with actual browser capability; capture XLS bytes before parsing; do not apply for authenticated service absent explicit authorization.
- ₹0; no IMF re-query, cohort rebuild, synthetic data, generic FX, net inference or production changes. UNKNOWN is never PASS.


## BQ. Serbia SRB — NBS July-2026 Statistical Bulletin prior-vintage candidate (Continuation 107)
- Preflight re-fetched Master Ledger (blob SHA 761c100c418e2c7c003df0e46952deeebac34bba), GCR queue (blob SHA dbec3cfe50a6c13022252c0cf687d15620884368), Continuation 106 (blob SHA e5994fc9b1318aaa5b4cc4c4db8aaa1f91106b30). PASS work excluded.
- New official NBS July-2026 Statistical Bulletin PDF located: https://www.nbs.rs/export/sites/NBS_site/documents-eng/publikacije/sb/sb_07_26.pdf; 156 pages; Table 2.3 printed p.105. PDF text extraction returns portfolio asset/liability rows, including a 3,932 value in one extracted liability row.
- Exact month/header alignment could not be re-opened because PDF header/page screenshot fetch timed out. Therefore whether 3,932 in July vintage is May 2026 is NOT_VERIFIED; no cross-vintage PASS. September 2026 Table 2.3 May +3,932 EURm remains existing evidence.
- Report: docs/GCR_SERBIA_SRB_Q2_2026_NBS_JULY_BULLETIN_PRIOR_VINTAGE_CROSSCHECK_CONTINUATION107_20261120.md (create commit e952b837e44f686b76218504214da85de2b4022e).
- Next: recover July Table 2.3 header row/page image, verify month for 3,932; compare July and September vintages separately. XLS raw capture and USD/EUR bridge remain open.
- ₹0; no IMF query/cohort rebuild, synthetic data, generic FX, net-to-leg inference or production changes. UNKNOWN is never PASS.


## BR. Serbia SRB — July Bulletin Table 2.3 header recovery gate (Continuation 108)
- Preflight re-fetched Master Ledger (blob SHA 698a63e3efe4d1a77aa60f097e38d7f594e62a6f), GCR queue (blob SHA 7c6bc3b48199d8523c040edb9513a58c48afba83), Continuation 107 (blob SHA d7c063d63b2b8a19ff94c6b4fd31a82de98e7729). Completed PASS work skipped.
- July 2026 NBS Statistical Bulletin official PDF direct open timed out; binary download failed; indexed search did not return the Table 2.3 header. NBS index/news archive independently confirm July Bulletin publication date 03-Sep-2026, but that does not establish the extracted row's month column.
- Continuation 107 extracted Table 2.3 rows including a 3,932 liability value; month alignment NOT_VERIFIED. July-vintage May liability +3,932 NOT_VERIFIED; cross-vintage May comparison NOT_DONE. September 2026 bulletin May values remain captured separately.
- Report: docs/GCR_SERBIA_SRB_Q2_2026_JULY_BULLETIN_HEADER_RECOVERY_AND_VINTAGE_GATE_CONTINUATION108_20261121.md (create commit f88dce5962c98f799d494dce9700edd891cfe19b).
- Next: obtain July PDF bytes through browser/alternate official NBS-hosted route; inspect Table 2.3 header and row; compare May legs across July/September vintages only after alignment.
- ₹0; no IMF query/cohort rebuild, synthetic data, generic FX, net-to-leg inference or production changes. UNKNOWN is never PASS.


## BS. Serbia SRB — September-vintage exact month-header verification; July vintage still open (Continuation 109)
- Preflight re-fetched Master Ledger (blob SHA ccdda277aa8ee8cfa91a8d98c459e1dd24980509), GCR queue (blob SHA 545794c9590ebf5649b2d01a8dda0ad391e4a34a), Continuation 108 (blob SHA bac151f983b989d7bf5dae0d981b8bcbc6ab4d7d). PASS work skipped.
- Opened official NBS September-2026 Statistical Bulletin PDF Table 2.3, printed p.105, lines 8102–8184. Full header explicitly maps 2026 May to the 10th data column after ITEM (header at lines 8110–8111).
- September-vintage May values independently verified: portfolio assets -25 EURm (line 8146), liabilities +3,932 EURm (line 8147), net -3,957 EURm (line 8145). Identity -25 - 3,932 = -3,957 PASS. NBS notes data available until 17-Sep-2026 and subject to corrections (lines 8178–8180).
- This resolves September-vintage month alignment only. July 2026 PDF still timed out; Continuation 107's 3,932 row lacks header. July-vintage month mapping NOT_VERIFIED; July-to-September revision NOT_DONE.
- Report: docs/GCR_SERBIA_SRB_Q2_2026_SEPTEMBER_VINTAGE_EXACT_MONTH_HEADER_VERIFICATION_AND_JULY_LIMIT_CONTINUATION109_20261121.md (create commit 4c8e006e31eeb8878f14846d762e8dd08cb122d1).
- USD/EUR transaction-weighted bridge and national scope/timing/valuation equivalence remain NOT_ESTABLISHED. SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next: obtain July PDF bytes through browser/alternate official route; inspect header; compare July-vintage May legs with September values only after exact alignment.
- ₹0; no IMF query/cohort rebuild, synthetic data, generic FX, net-to-leg inference or production changes. UNKNOWN is never PASS.


## BT. Serbia SRB — NBS July Bulletin Serbian archive route audit (Continuation 110)
- Preflight re-fetched Master Ledger (blob SHA 856d68b455fd5f80cf5d19aae5fb82717f447ef2), GCR queue (blob SHA 6460923fd2db5f709708b3c6d1e1b74f202d6a36), Continuation 109 (blob SHA e3217fd96e3fbc3dd1593e787029e3cafd929100). PASS work skipped.
- Official Serbian NBS Statistical Bulletin archive confirms July issue dated 31-Aug-2026; Serbian news archive lists “Statistički bilten - jul 2026. godine” dated 31.08.2026. English news archive lists July bulletin dated 03-Sep-2026. Publication date only; not a Table 2.3 header.
- Serbian archive page text exposes interactive Select/Input form only; no July-specific PDF href. Direct English July PDF URL still times out. No PDF bytes/header recovered.
- September-vintage May values remain verified in C109: assets -25, liabilities +3,932, net -3,957 EURm; arithmetic identity PASS. July row 3,932 month mapping NOT_VERIFIED; cross-vintage comparison NOT_DONE.
- Report: docs/GCR_SERBIA_SRB_Q2_2026_JULY_BULLETIN_SERBIAN_ARCHIVE_ROUTE_AND_REVISION_STATUS_CONTINUATION110_20261121.md (create commit 1e38f608fdb6c8d188b7ceaa57f6182696ada7db).
- Next: inspect Serbian archive form DOM/Show action in real browser; capture July PDF bytes; verify Table 2.3 header and compare May legs. Stop if authenticated access required absent approval.
- ₹0; no IMF query/cohort rebuild, synthetic data, generic FX, net inference or production changes. UNKNOWN is never PASS.


## BU. Serbia SRB — July Bulletin retrieval route exhaustion (Continuation 111)
- Preflight re-fetched Master Ledger (blob SHA eeef11fd8bfd0ed321e5e5ba35ccf3a6c52f79c9), GCR queue (blob SHA 831c53b4843e9afcac1402a54d75184f98ea24fb), Continuation 110 (blob SHA 13eab75efb08b133c36fe8cd4dcfc989df7832f4). PASS work excluded.
- Fresh official NBS Serbian/English Bulletin archive checks confirm July 2026 issue (31-Aug / 03-Sep publication-date difference between language archives); both expose archive form only as Select/Input/Show in extracted HTML.
- Direct July PDF fetch again times out; exact search for PDF/Table 2.3/3,932 returns no indexed header. NBS BOP page lists September current monthly XLS only. No alternate public July PDF/data endpoint found.
- C107 extracted 3,932 row remains month-unattributed. July header and May legs NOT_VERIFIED; July-to-September revision NOT_DONE. September-vintage May assets -25, liabilities +3,932, net -3,957 EURm remains PASS in C109.
- Report: docs/GCR_SERBIA_SRB_JULY_BULLETIN_RETRIEVAL_ROUTE_EXHAUSTION_AND_NEXT_GATE_CONTINUATION111_20261121.md (create commit fe431027dfeefe41092fae5d4418c4c1fa158b27).
- Next route requires actual browser DOM inspection + archive Show action + binary capture. Do not repeat failed direct fetch, guess parameters or apply for gated web service absent explicit approval. If no browser capability, keep gate OPEN/BLOCKED and move to another valuable unfinished task.
- ₹0; no IMF query/cohort rebuild, synthetic data, generic FX, net-to-leg inference or production changes. UNKNOWN is never PASS.


## BV. Tajikistan TJK — official NBT Q2-2026 publication source gate (Continuation 112)
- Preflight current Master Ledger blob SHA 8ff41c04dc598dafbdde6dadcd35f2449f606b4a; GCR Queue blob SHA 92ffaf39d65737d71feb54ece02ccd42cf254f91. Serbia July PDF route remains OPEN/BLOCKED; no identical retry. THA dual-leg numeric comparison 2/2 PASS, vintage unresolved.
- Existing fixed 63-country cohort contains TJK; repository search found no dedicated TJK national Q2-2026 portfolio dual-leg report. No cohort rebuild or IMF re-query.
- Official NBT BOP page states NBT compiles BOP under IMF BPM5/BPM6 methodology. Official external-sector publication page exposes 2026 “FOR THE 2 QUARTER” issue link. Exact Q2 PDF URL resolved, but PDF fetch timed out; no bytes/contents/hash.
- NBT IIP 9-month 2025 report is position reconciliation (operations/revaluation/other changes), rejected as Q2-2026 BOP transaction-leg evidence. IMF CR 26/001 annual staff estimates also rejected as quarterly national source.
- Report: docs/GCR_TAJIKISTAN_TJK_Q2_2026_NBT_OFFICIAL_PUBLICATION_SOURCE_GATE_CONTINUATION112_20261121.md (create commit c5b47be1e1cb76e95c6bcbee98503e8054c5b8bf).
- TJK official Q2 locator PASS; PDF content/bytes NOT_CAPTURED; Q2 portfolio assets/liabilities NOT_CAPTURED; sign/unit/vintage NOT_ESTABLISHED; comparison NOT_DONE; TJK NOT_VALIDATED / NOT PASS.
- Next: retrieve exact official PDF with byte-preserving route; inspect whether it contains separate Q2 legs vs H1 cumulative; establish units/sign/vintage; then compare archived IMF rows. No H1-Q1 subtraction without aligned vintages.
- ₹0; no IMF query/cohort rebuild, synthetic data, generic FX, net inference, IIP stock substitution, annual-to-quarter proration or production changes. UNKNOWN is never PASS.


## BW. Tajikistan TJK — NBT archive label vs H1 filename period-basis gate (Continuation 113)
- Preflight re-fetched Master Ledger (blob SHA e7222e8e08233bb2f94decb543f7213a553465e8), GCR queue (blob SHA 5ca1d0c7fbbc24e8686b9577ffe12c96d7f28195), Continuation 112 (blob SHA dbc7ff164bf05d54e7898365ff6f2359f6bed03d). PASS work skipped.
- Official NBT archive labels 2026 link “FOR THE 2 QUARTER”; resolved PDF filename is “ПБ-нимсолаи 1 с.2026.pdf” (half-year 1). Exact PDF retrieval times out, so internal cover/table cannot be inspected. Period basis AMBIGUOUS / likely H1 clue, not confirmed standalone Q2.
- Standard representation page opens but exposes no extracted data table. No separate portfolio legs, units/sign/vintage established. No H1-Q1 subtraction, no IIP/annual substitute.
- Report: docs/GCR_TAJIKISTAN_TJK_Q2_2026_NBT_PUBLICATION_PERIOD_BASIS_AND_H1_Q2_AMBIGUITY_CONTINUATION113_20261121.md (create commit 85070d16f9998a480df516733eb1d66df417431a).
- TJK remains NOT_VALIDATED / NOT PASS. Next: byte-preserving PDF capture; inspect reporting period and separate legs. If H1, require same-vintage Q1 legs before any H1−Q1 derivation; else mark unavailable and advance.
- ₹0; no IMF query/cohort rebuild, synthetic data, FX inference or production changes. UNKNOWN is never PASS.


## BX. Timor-Leste TLS — BCTL H1 portfolio source and Q2 dual-leg gate (Continuation 114)
- Preflight re-fetched current Master Ledger (blob SHA 163b5cfc1653ba7362db3d7394a134876bb7989b), GCR queue (blob SHA 24b73fabe206fa3e28bd15181c47d2ced9031cf4), TJK C113 report (blob SHA f27988d966cc9dfb32a3b597ff5d5358f02584cd); GitHub search found no prior TLS Q2 dual-leg report. PASS work skipped.
- Official BCTL Mid-Year Economic Review reports H1 2026 portfolio investment -USD 524.9m and explains this negative component mainly as drawdown of external portfolio assets/Petroleum Fund assets. This is H1 aggregate component, not separate portfolio asset/liability legs.
- BCTL Quarterly BOP page release schedule lists Q1 2025 through Q4 2025 only; Q2 2026 standalone dual-leg table NOT_LOCATED through this route. BOP flows vs IIP stocks kept distinct.
- Report-level discrepancy retained: Executive Summary says financial account -USD 705.9m, while detailed table/section says -USD 702.9m; not silently reconciled.
- Report: docs/GCR_TIMOR_LESTE_TLS_Q2_2026_BCTL_H1_PORTFOLIO_SOURCE_GATE_CONTINUATION114_20261121.md (create commit c9b29c63569df74cad17cd1ac1105a70dc3e0dca).
- TLS H1 portfolio net component CAPTURED; Q2 separate assets/liabilities NOT_CAPTURED; Q2 period/sign/vintage alignment NOT_ESTABLISHED; IMF comparison NOT_DONE; TLS NOT_VALIDATED / NOT PASS.
- Next: locate official Q2 2026 BOP dual-leg release or H1 dual-leg table; absent same-vintage Q1 dual legs, do not derive Q2. If unavailable, advance next cohort country.
- ₹0; no IMF query/cohort rebuild, net-to-leg inference, IIP substitution or production changes. UNKNOWN is never PASS.


## BY. Timor-Leste TLS — BCTL BOP archive staleness audit (Continuation 115)
- Preflight current Master Ledger blob SHA d856df8391de33cfc973a6511d5cf7eab42d9b05, GCR queue blob SHA f02863bd301215904b945f2ec3fe49f768554c80, TLS C114 report blob SHA e698bf465389f925ea0440052775af124100148b.
- New finding: BCTL archive item labelled “Balance Of Payments | Aug 2026” resolves to a one-page PDF whose header ends at quarterly I–IV 2016/p and annual 2016/P; unit is thousand USD. Aug 2026 is file upload/metadata date, not observation vintage. It has no 2025/2026 rows and cannot support Q2-2026.
- H1 2026 portfolio component -USD 524.9m remains aggregate only; Q2 separate asset/liability legs NOT_CAPTURED. No net-to-leg inference, no IIP substitution, no H1-Q1 subtraction, no IMF query.
- Report: docs/GCR_TIMOR_LESTE_TLS_BCTL_BALANCE_OF_PAYMENTS_ARCHIVE_STALENESS_AUDIT_CONTINUATION115_20261121.md (create commit c226bf514c84b281dc36688938fdf6b65229ad78).
- TLS NOT_VALIDATED / NOT PASS. Next: inspect official Economic Statistics/BOP page and H1 review appendices for current Q2 or H1 dual legs; if unavailable, mark NOT_AVAILABLE and advance.
- ₹0; no cohort rebuild or production changes. UNKNOWN is never PASS.


## BZ. Timor-Leste TLS — BCTL live BOP dashboard / Excel export route (Continuation 116)
- Preflight re-fetched Master Ledger blob SHA 5b90932ad15477ba22f74d44b705095f9f29cce6, GCR queue blob SHA 86f1ca7b64a70d77ed94f342349faac7fef1d8d9, TLS C115 report blob SHA 9f243d8b564204e21002b9fe77dec301029f9c0f.
- New official BCTL route: https://www.bancocentral.tl/stats/balance_pay/ embeds Power BI “BoP_V1”, exposes “Download the full Balance of Payments report” and “+ Export Excel”. Exact XLSX endpoint: https://www.bancocentral.tl/stats/bopdoc/download/c81e728d9d4c2f636f067f89cc14862c/
- XLSX endpoint MIME recognized as application/vnd.openxmlformats-officedocument.spreadsheetml.sheet; web fetch unsupported MIME and direct container download failed. No bytes/sheets/periods/hash captured. Power BI embed also yielded no extracted rows.
- This is a newly discovered official data route, not validation. H1 2026 -USD 524.9m remains aggregate; Q2 separate portfolio assets/liabilities NOT_CAPTURED. Old Aug-2026 PDF remains stale through 2016.
- Report: docs/GCR_TIMOR_LESTE_TLS_BCTL_LIVE_BOP_DASHBOARD_AND_EXCEL_EXPORT_ROUTE_AUDIT_CONTINUATION116_20261121.md (create commit 283427dd67f29be0d6622b492ae698b6ffe6be9d).
- TLS NOT_VALIDATED / NOT PASS; unit/sign/period/vintage and IMF comparison NOT_ESTABLISHED/NOT_DONE.
- Next: actual browser/Computer Use export of XLSX or Power BI Export data; capture bytes/hash and inspect dual legs, then compare only with archived IMF rows. If blocked/no legs, record blocker and advance.
- ₹0; no IMF query/cohort rebuild, synthetic data, net-to-leg inference, IIP substitution or production changes. UNKNOWN is never PASS.


## CA. Timor-Leste TLS — BCTL live BOP latest period / export vintage (Continuation 117)
- Preflight re-fetched Master Ledger blob SHA d5c6ff4eaae89d0a57cb480ed0f149a28767fa6e, GCR queue blob SHA ffc0cefec854638081117e1904253891690f21d0, TLS C116 report blob SHA 282807d8df8ffe3c91e96c14aa2f66f5f7234d69.
- Official BCTL live BOP chart title/unit “Balance of Payments (Thousand USD)” exposes quarter labels from Jan-Mar-2020 through Jan-Mar-2025 only; latest exposed row is Q1 2025. Three numeric keys y/y2/y3 have no extracted legend; no portfolio mapping assumed.
- “Export Excel” exact target is https://bancocentral.tl/uploads/portfolio/ficheiros/1764122263_8744_BoP_2025Q3.xlsx (filename vintage Q3-2025). Web click redirected to home and direct container download failed; workbook bytes/sheets/hash NOT_CAPTURED. Q3-2025 filename is not Q2-2026 evidence.
- BCTL methodology confirms BPM6 broadly, quarterly frequency, USD unit, portfolio asset transactions from Petroleum Fund and commercial bank balance sheets, market value including accrued coupon, excluding non-transaction revaluation. It does not expose Q2-2026 dual legs.
- H1 2026 -USD 524.9m remains aggregate only. TLS Q2 separate portfolio assets/liabilities NOT_CAPTURED; TLS NOT_VALIDATED / NOT PASS; IMF comparison NOT_DONE.
- Report: docs/GCR_TIMOR_LESTE_TLS_BCTL_BOP_LIVE_SERIES_LATEST_PERIOD_AND_EXPORT_VINTAGE_AUDIT_CONTINUATION117_20261121.md (create commit e2e55fcca37495e560397e06e004fed59a74d33c).
- Next: actual browser export and inspect Q3-2025 workbook; if vintage stops at Q3-2025, mark public route stale and advance next cohort member. No IMF query/cohort rebuild.
- ₹0; no net-to-leg inference, IIP substitution or production changes. UNKNOWN is never PASS.


## CA. Türkiye TUR — TCMB September-2026 ZIP exact-endpoint access gate (Continuation 118, 2026-11-21)
- Preflight re-fetched current Master Ledger and queue, then reviewed existing TUR sections O/P and country report. Existing PDF Q2 aggregation and August/September cross-check were not repeated; no IMF query or cohort rebuild.
- Official TCMB BOP page exposes “Data - September 2026” ZIP. Exact URL resolved: https://tcmb.gov.tr/wps/wcm/connect/08454646-62d8-4188-bfbe-1c8c01d83fc4/bop.zip?CACHEID=ROOTWORKSPACE-08454646-62d8-4188-bfbe-1c8c01d83fc4-q7jJcOm&MOD=AJPERES. Web retrieval timed out; raw ZIP bytes, members, workbook sheets, byte count, SHA-256 and revision metadata NOT_CAPTURED.
- Existing Q2 national values remain assets USD 5,749m and liabilities USD 9,183m; IMF exact values USD 5,749m / USD 9,270m. Asset published-precision match; liability residual +USD 87m remains unexplained. No claim that revisions caused it.
- Report: docs/GCR_TURKIYE_TUR_Q2_2026_TCMB_SEPTEMBER_ZIP_EXACT_ENDPOINT_ACCESS_GATE_CONTINUATION118_20261121.md (commit 45ca5bcebb0a28cce43458fc3f936e5db9ef3a2a).
- TUR PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Next: supported actual browser/Computer Use or byte-preserving official route; do not repeat the same timed-out fetch. If unavailable, preflight immutable roster and prior reports, then advance next eligible member. ₹0; no production changes; UNKNOWN is never PASS.


## CB. Tanzania TZA — Bank of Tanzania Q2-2026 portfolio net-only source boundary (Continuation 119, 2026-11-21)
- Re-fetched current Master Ledger and GCR queue; checked immutable 63-country cohort order and searched repository for prior TZA Q2 national validation. TZA follows TUR; no prior dedicated TZA report found. No cohort rebuild or IMF re-query.
- Official Bank of Tanzania Statistical Bulletin, quarter ending September 2026, Vol IV No.3, Table 6.1 (Quarterly Balance of Payments), USDm: Jun-26 Q2 portfolio investment net = -14.0. Portfolio investment is presented as a single net row; separate portfolio assets and liabilities are not published in this inspected table. Do not infer from other-investment asset/liability rows.
- Report: docs/GCR_TANZANIA_TZA_Q2_2026_BOT_QUARTERLY_BOP_NET_ONLY_SOURCE_BOUNDARY_AUDIT_CONTINUATION119_20261121.md (commit 08e75278237bbd02628205825f00069b6cc0c440).
- TZA remains PARTIAL / NOT PASS; net observation captured, dual legs and national-to-IMF comparison NOT_DONE; aggregate NOT_AUTHORIZED. Raw PDF bytes/hash NOT_CAPTURED.
- Next: inspect only a newly identified official detailed BoT/NSDP source if it explicitly publishes portfolio asset/liability transaction legs; otherwise advance to UKR after prior-report/cohort preflight. No IMF re-query, cohort rebuild, net-to-leg inference, IIP substitution or production changes. ₹0; UNKNOWN is never PASS.


## CC. Ukraine UKR — NBU Q2-2026 BOP latest-period / publication-boundary audit (Continuation 120, 2026-11-21)
- Re-fetched current Master Ledger, GCR queue and immutable 63-country cohort; UKR confirmed as a fixed-cohort member. Scoped repository search found no prior dedicated UKR Q2-2026 national dual-leg report. No cohort rebuild or IMF re-query.
- Official NBU BPM6 quarterly analytical BOP PDF is last updated 19-Dec-2025; visible quarterly headers end Q3 2025. It has separate portfolio asset/liability row structure but no Q2-2026 data. NBU external-sector revision notice last updated 23-Sep-2026 describes revisions through Q1 2026, not Q2.
- Report: docs/GCR_UKRAINE_UKR_Q2_2026_NBU_BOP_LATEST_PERIOD_AND_PUBLICATION_BOUNDARY_AUDIT_CONTINUATION120_20261121.md (commit 2c353947a40469e2d48631cf5ebe37892b0811ec).
- UKR NOT_VALIDATED / NOT PASS; Q2-2026 national portfolio assets/liabilities/net NOT_CAPTURED; comparison NOT_DONE; aggregate NOT_AUTHORIZED.
- Next: use only a newly published official NBU Q2-2026 detailed BOP/Excel/SDMX/API source with explicit separate portfolio legs; else advance to URY after preflight. No stale PDF retry, no inferred legs, stock-as-flow, IMF re-query, cohort rebuild or production changes. ₹0; UNKNOWN is never PASS.


## CD. Uruguay URY — BCU Q2-2026 portfolio dual-leg / archived IMF numeric comparison (Continuation 121, 2026-11-21)
- Reused fixed 63-country cohort; URY follows UKR. Current Master Ledger and queue were preflighted; scoped repository search found no prior dedicated URY report. No IMF re-query or cohort rebuild.
- Official BCU Q2-2026 BOP report Table 9: public/private portfolio assets -47/+566 = +519 USDm; liabilities -204/+12 = -192 USDm; published portfolio net +710 USDm. Leg identity yields +711m, +1m published rounding difference. Source labels figures preliminary.
- Reused archived IMF normalized panel Git blob SHA 2a8db2878cac6323bbad74ffa4035dc70e5e6b98. Exact URY Q2 rows: A_NFA_T 518514442.91881 SCALE=6; L_NIL_T -191945243.218418 SCALE=6. Raw rows preserved; no new IMF query.
- Bounded derived display /1,000,000 gives assets +518.5144429m, liabilities -191.9452432m; BCU−IMF residuals +0.4855571m and -0.0547568m. Derived net 710.4596861m vs BCU 710m, residual -0.4596861m. All within ±0.5 USDm: numeric dual-leg/net comparison PASS at published precision. Do not generalize this derived display as a universal scale conversion.
- Same-vintage and full scope/definition equivalence NOT_ESTABLISHED; BCU raw PDF byte count/hash NOT_CAPTURED. URY numeric comparison PASS; full validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_URUGUAY_URY_Q2_2026_BCU_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_CONTINUATION121_20261121.md (final corrected commit b2be36e37766f3799ed0cd46d736ddbcc62200a6).
- Next: BCU/IMF metadata and vintage bridge, then raw PDF archival/revision comparison; no duplicate extraction, IMF re-query, cohort rebuild or production changes. ₹0; UNKNOWN is never PASS.


## CE. Uruguay URY — BCU/IMF methodology, scope and vintage bridge (Continuation 122, 2026-11-21)
- Re-fetched current Master Ledger, GCR queue, C121 report and prior IMF panel/methodology evidence; PASS work excluded; no repeat of Table 9 extraction, IMF query or cohort rebuild.
- Official BCU methodology (MBP6 update Dec-2020) maps portfolio data sources: EGESE for non-financial private sector; BCU debt registers for public securities (market valuation/accrual); SSF statements for regulated financial institutions with transaction changes calculated by original currency; SSF/pension-fund/external-custody records and quarterly/annual surveys for related holdings.
- Current BCU SDDS page shows Q2/26 BOP latest and portfolio net USD710m. SDDS template states portfolio investment unit USD millions and separate P_123/L_123 fields; extracted placeholders not numeric observations. Q2 report explicitly says preliminary and notes rounding.
- Existing IMF raw broad CSV receipts reused: A_NFA_T captured 2026-11-19T06:46:34.357106Z, 484139 bytes, SHA256 677054017f5d3ae5fdd0403d7341588ebf43ad8b54124ae1b616bf323229326e; L_NIL_T captured 2026-11-19T06:46:34.878465Z, 451290 bytes, SHA256 713b7a3000712e2ffb07cd574d08d7e6f3c02a6b2573ce4b40d06e0458cd7bba. Retrieval timestamps do not establish last revision timestamp.
- IMF BOP/IIP metadata dashboard landing published 18-Nov-2026 but country-level URY interactive data not retrieved. BCU raw PDF bytes/size/SHA256 NOT_CAPTURED after byte-preserving download attempt failed. Same-vintage/revision alignment NOT_ESTABLISHED.
- Report: docs/GCR_URUGUAY_URY_Q2_2026_BCU_IMF_METHODOLOGY_SCOPE_VINTAGE_BRIDGE_CONTINUATION122_20261121.md (commit c5b9daf0208e75d9610f34b0a1740f53edc62e7c).
- C121 numeric dual-leg comparison PASS remains unchanged; full URY PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Next: only supported byte-preserving BCU PDF capture and country-specific IMF vintage export; otherwise preserve blocker and advance fixed cohort. ₹0; no production changes; UNKNOWN is never PASS.


## CF. Uzbekistan UZB — CBU Q2-2026 portfolio dual-leg / archived IMF numeric comparison (Continuation 123, 2026-11-21)
- Re-fetched Master Ledger, GCR queue and immutable 63-country cohort; UZB follows URY. Scoped repo search found no prior dedicated UZB report. No IMF re-query/cohort rebuild.
- Official CBU quarterly BOP dataset page update 29-Sep-2026 11:21, periods 2005-Q1 through 2026-Q2, separate portfolio asset/liability rows. Q2 preview values: assets USD0.01m; liabilities USD1,960.49m; literal unit note “million USD, end of period”. XLSX raw bytes/hash not captured.
- Official CBU GDDS-DQAF BOP metadata states BPM6, quarterly compilation/publication, accrual basis with adjustments, no known coverage exceptions, and quarterly revision policy.
- Reused IMF archived normalized panel Git blob SHA 2a8db2878cac6323bbad74ffa4035dc70e5e6b98; exact UZB Q2 raw observations A_NFA_T 9793.61706018728 SCALE=6 and L_NIL_T 1960492267.78624 SCALE=6. No IMF re-query.
- Bounded display /1e6 yields assets 0.009793617m, liabilities 1960.492267786m; residuals +0.000206383m and -0.002267786m within ±0.005m. Numeric dual-leg comparison PASS at displayed precision.
- Time-basis caveat: “end of period” needs workbook header clarification for BOP transaction rows. BCU update 29-Sep-2026 and IMF retrieval 19-Nov-2026 are not same-vintage evidence. Full UZB validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_UZBEKISTAN_UZB_Q2_2026_CBU_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_CONTINUATION123_20261121.md (commit bbce4b2aeefb6786eb706d8a32dd9f38c4fd12eb).
- Next: byte-preserving CBU XLSX retrieval and unit/time-basis/vintage inspection; if unsupported, preserve UZB blocker and advance VNM after preflight. ₹0; no production changes; UNKNOWN is never PASS.


## CG. Vietnam VNM — official quarterly Q2-2026 portfolio source closure (Continuation 124, 2026-11-21)
- Re-fetched Master Ledger, GCR queue, fixed 63-country cohort and prior VNM C59 report; completed C59's exact next action to search for a distinct official SBV quarterly Q2-2026 BOP dual-leg publication/API/export.
- No qualifying Q2 national portfolio assets/liabilities rows located. SBV annual reports show separate asset/liability labels through annual 2023 only. NSO official Q2/H1 and Q3/9M 2026 releases do not provide BOP portfolio legs; FDI/securities/trade aggregates rejected as proxies.
- IMF e-GDDS DQAF BOP metadata search-indexed text states no portfolio asset/liability data currently available, but page's update date not visible; treat as corroborative/possibly legacy, not definitive current 2026 publication evidence.
- No raw national Q2 file/hash; no annual-to-quarter allocation, sign inference, IMF re-query or cohort rebuild. VNM remains PARTIAL / NOT PASS; dual-leg NOT_DONE; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_VIETNAM_VNM_Q2_2026_SBV_OFFICIAL_QUARTERLY_SOURCE_CLOSURE_CONTINUATION124_20261121.md (commit 4e56a8919fb4478997dd624c8c0605df4bd70db8).
- Next fixed cohort member WSM (Samoa), subject to preflight. ₹0; no production changes; UNKNOWN is never PASS.


## CH. Samoa WSM — CBS Q2-2026 quarterly BOP portfolio source-boundary audit (Continuation 125, 2026-11-21)
- Re-fetched Master Ledger, GCR queue, immutable 63-country cohort; WSM follows VNM; scoped repo search found no dedicated WSM Q2 national report.
- Official CBS quarterly bulletin index says releases cover quarter-end data and are published with three-month delay. Latest listed June-2026 bulletin, but its contents/narrative explicitly cover March 2026 / Q1; Table B-1 columns stop at 2026-I. Table B-1 (Tala million) contains separate portfolio net/assets/liabilities and BPM6 note.
- Q2-2026 national legs NOT_CAPTURED; numeric comparison NOT_DONE; WSM PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Annual forecasts, IMF Article IV estimates and IIP stocks rejected as substitutes.
- Report: docs/GCR_SAMOA_WSM_Q2_2026_CBS_QUARTERLY_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION125_20261121.md (commit 92260e1155d537f6fe2f2cdc2d35fb50a35d79c9).
- Next: locate a later CBS bulletin that actually reports June-2026 Q2; archive raw bytes/URL/time/size/SHA256 and extract Q2-II legs. If unavailable, preserve blocker and advance after preflight. ₹0; production unchanged; UNKNOWN is never PASS.


## CH. Samoa WSM — Q2-2026 CBS release-status recheck (Continuation 126, 2026-11-21)
- Re-fetched current Master Ledger, queue, fixed 63-country cohort, and prior WSM Continuation 125 report. Fixed order after WSM is ZAF (South Africa).
- Direct CBS index https://cbs.gov.ws/quarterly-bulletin lists June 2026 as latest and footer last updated 18 Aug 2026; September 2026 is not listed. Conflicting search snippet treated as stale/unverified.
- June-2026 PDF internal contents/title identify March 2026 / Q1; Table B-1 has distinct portfolio net/assets/liabilities, Tala million, BPM6, but latest quarter 2026-I only.
- Q2-2026 WSM legs NOT_CAPTURED; numeric comparison NOT_DONE; WSM PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. No raw Q2 archive/hash.
- Report: docs/GCR_SAMOA_WSM_Q2_2026_CBS_RELEASE_STATUS_RECHECK_CONTINUATION126_20261121.md (commit 0b7d5d9bd57def55020f8b4139f7445605a57d6f).
- Next: after preflight, move to ZAF South Africa. Recheck CBS only when a later bulletin is officially listed. ₹0; production unchanged; UNKNOWN is never PASS.


## Continuation 127 — ZAF Q2-2026 FX conversion methodology boundary (2026-11-21)
- Reopened current Master Ledger, queue, fixed cohort and ZAF Parts 3/4 + 20-Nov numeric reconciliation. Existing SARB/IMF values retained; no re-extraction or IMF query.
- Prior ZAF liabilities residual +0.007354619 USDm remains prior PASS; asset residual -0.056053395 USDm remains REVIEW, outside prior 0.0304 USDm rounding bound.
- IMF BPM6 §§3.104–3.106 and draft BPM7 §§4.258–4.259 require transaction-date rates or shortest-period averages in principle; the OECD quarterly average used in the prior comparison is not proven to be SARB's compilation conversion method. ZAF DQAF page fetch returned generic shell only. Quarter-average equivalence NOT_ESTABLISHED.
- ZAF full validation PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Report: docs/GCR_ZAF_Q2_2026_FX_CONVERSION_METHODOLOGY_BOUNDARY_CONTINUATION127_20261121.md (commit b008571b86b3ebe8855b1c7170ee64a722e20f50).
- Next rank-1 task: CHN official SAFE detailed Q2-2026 BOP XLSX byte retrieval/workbook inspection. Existing CHN audit says URL located but bytes not retrieved; retry only via a genuinely different supported transfer route, otherwise preserve BLOCKED and move on. ₹0; no production changes; UNKNOWN is never PASS.


## Batch 1 — 10-country national Q2-2026 dual-leg validation (Continuation 128, 2026-11-21)
- User asked to work in batches of 10/15/20 rather than one country per prompt. Fixed batch size 10 adopted for this cycle; no need for user to reselect between countries.
- Preflighted latest Master Ledger, GCR queue, fixed cohort, and ten prior reports. PASS work excluded.
- Batch order: CHN, COL, POL, TUR, PER, ROU, NPL, RWA, SLV, SLB.
- CHN new distinct browser link route to official SAFE XLSX still returned 400 unsupported XLSX MIME; no bytes/hash; PARTIAL/BLOCKED.
- COL new official BanRep SUAMECA multiple-download catalogue result lists separate quarterly portfolio net acquisition of assets and net incurrence of liabilities through Q2-2026 in USDm, update 2026-09-01. Page open returned 502; no raw export, series IDs or numeric values; PARTIAL/BLOCKED.
- Full per-country next actions and evidence boundary are in docs/GCR_Q2_2026_NATIONAL_DUAL_LEG_VALIDATION_BATCH10_CONTINUATION128_20261121.md (commit 5a1952a9b3b89db59e4d9dbdc53760aa509aab02).
- Next batch item: POL official NBP XLSX retrieval through a genuinely supported file route; if unavailable, record once and proceed to TUR. No IMF re-query/cohort rebuild. ₹0; production unchanged; UNKNOWN never PASS.


## Batch 1 execution update — POL/TUR/PER/ROU (Continuation 129, 2026-11-21)
- POL: direct official NBP XLSX browser fetch returned 400 unsupported content type; separate container download failed. BLOCKED; no raw bytes/hash.
- TUR: direct official TCMB ZIP route inaccessible. BLOCKED for ZIP; existing asset numeric match remains displayed PASS; liability +87 USDm REVIEW; full validation PARTIAL.
- PER: official BCRPData quarterly catalogue and three result pages re-opened. Q2-2026 private portfolio assets +1,749 USDm; private liabilities +279; public liabilities +1,421. Combined liabilities +1,700 vs IMF +1,699.664071, residual +0.335929 within ±0.5 = numeric PASS. Public portfolio asset-specific series absent from listed 25-series public block; full asset coverage PARTIAL. No raw API bytes/hash.
- ROU: official BNR methodology confirms portfolio investment uses title-by-title monthly compilation at market value/accrual and distinguishes IIP stocks from BOP flows. No Q2 transaction-leg extract/raw bytes; PARTIAL.
- Updated batch report: docs/GCR_Q2_2026_NATIONAL_DUAL_LEG_VALIDATION_BATCH10_CONTINUATION128_20261121.md, update commit d255c5bbeb286087a9a9ff185162f6372bcbe7ff.
- Next: NPL NRB alternate API/export route; then RWA, SLV, SLB. No IMF query/cohort rebuild. ₹0; production unchanged; UNKNOWN never PASS.


## Batch 1 execution update — NPL / RWA (Continuation 130, 2026-11-21)
- NPL: official NRB External Sector BPM6 workbook confirmed as correct source family but current XLSX retrieval remains unsupported. Distinct NSDP route checked: Browse Data maps to general macro-report archive, SDMX Download is stale 2024-Q1 XML. No alternate Q2-2026 official export/API found. NPL separate national portfolio legs NOT_EXTRACTED; PARTIAL/BLOCKED. Stop repeating identical routes.
- RWA: BNR External Sector portal search result lists 30-Jun-2026 “Balance of Payment” and BPM6 compilation, but direct portal is JS-only and exact downloadable locator unresolved. August-2026 BNR summary BOP table is Q1 and omits portfolio legs; 2026H1 net-only and annual FY separate legs are not Q2 substitutes. RWA remains PARTIAL/NOT PASS.
- Next: resolve BNR June-30 item through a supported document/API route; if unavailable, advance to SLV. ₹0; no IMF re-query/cohort rebuild; no production changes; UNKNOWN never PASS.


## Batch 1 execution update — SLV (Continuation 131, 2026-11-21)
- Official BCR Revista Trimestral Abril–Junio 2026 publication calendar schedules Q2-2026 BOP for 30-Sep-2026; PDF Table II.2 still has Q1-2026 as latest displayed quarter. Q1 portfolio asset +282.76 USDm / liability -56.61 USDm values are explicitly not Q2.
- Distinct BCR SDDS Quarterly BOP Data Base route (cdr=130) timed out; NSDP last updated 2022-12-23. Exact Q2 values, raw bytes/hash and vintage not captured. SLV PARTIAL/BLOCKED; aggregate NOT_AUTHORIZED.
- Next: SLB Solomon Islands primary-methodology resolution of CBSI Table 1.17 sign conflict, reusing archived IMF rows. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## Batch 1 execution update — SLB (Continuation 132, 2026-11-21)
- CBSI June-2026 Table 1.17: Q2 portfolio assets +38 SBDm, liabilities nil. Chapter IV narrative “deficit 38” is conceptually consistent as the reverse net-inflow perspective; under BPM6 +38 asset acquisition contributes positive net lending. Do not flip sign. CBSI does not explicitly define narrative deficit convention.
- Extracted exact archived IMF SLB Q2 rows without a new query: A_NFA_T OBS_VALUE 4675384.136569459 SCALE=6; L_NIL_T OBS_VALUE 0 SCALE=6. Raw CSV blob SHAs 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- Provisional arithmetic only using Q2 average 8.08 SBD/USD: 38/8.08=4.702970297 USDm vs IMF candidate OBS_VALUE/1e6=4.675384137 USDm; residual -0.027586160, within ±0.061881188 USDm SBD table-rounding bound. Liability zero vs nil. Not PASS: SLB-specific SCALE/display and CBSI BOP transaction FX method not proven; PDF original bytes/hash unavailable.
- SLB remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Next: explicit CBSI transaction FX method or advance to next eligible fixed cohort member. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## Sequential cohort continuation — TJK/TLS/TZA screened; UKR progressed (Continuations 133–134, 2026-11-21)
- TJK: NBT 2026 archive label “FOR THE 2 QUARTER” conflicts with filename “нимсолаи 1” (H1); PDF bytes inaccessible; no same-vintage Q1 separate legs. H1−Q1 prohibited. TJK Q2 national legs NOT_CAPTURED; PARTIAL/BLOCKED.
- TLS: official BCTL live chart ends Q1-2025; export workbook filename Q3-2025; H1-2026 report net-only; archive PDF upload label Aug-2026 actually contains data only through 2016. No Q2-2026 dual legs in inspected official public routes; NOT_VALIDATED / NOT PASS.
- TZA: BoT Q2-2026 Table 6.1 has only portfolio net -USD14.0m; separate legs absent. BoT quarterly “Balance of Payments in USD” archive entry is dated 25-Aug-2020, not current. No back-solving; PARTIAL / NOT PASS.
- UKR: NBU Q2-2026 IIP report explicitly separates transaction changes from opening/closing stocks. Portfolio transaction changes: assets +159 USDm, liabilities +34 USDm. Existing IMF raw Q2 UKR rows: A_NFA_T OBS_VALUE 159000000 SCALE=6; L_NIL_T OBS_VALUE 34000000 SCALE=6. Country-specific /1e6 display matches 159/34 exactly at whole-million precision; both leg residuals zero. This is a transaction-column cross-check, not a stock substitution. NBU IIP report updated 23-Sep-2026; standalone BOP PDF is stale (last update 18-Sep-2025); formal IIP-transaction ↔ BOP P_F equivalence and same-vintage Q2 revision alignment remain open. UKR PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- UKR detailed report: docs/GCR_UKRAINE_UKR_Q2_2026_NBU_IIP_TRANSACTION_BRIDGE_AND_IMF_DUAL_LEG_CHECK_CONTINUATION134_20261121.md. Next exact action: obtain current NBU Q2-2026 BOP standard/analytical source or documented crosswalk, then verify same-vintage revision alignment. No IMF query/cohort rebuild; ₹0; production unchanged; UNKNOWN never PASS.

## Continuation 135 — UKR BOP vintage gate and CHN SAFE file-route boundary (2026-11-21)
- UKR C135 rechecked official NBU current IIP Q2 transaction columns (+159 assets, +34 liabilities) but found no current Q2-2026 BOP analytical/standard PDF or accessible API. The p4 BOP PDF last updated 21-Mar-2025; the finliteracy mirror last updated 19-Dec-2025 and ends at Q3-2025 / I-III 2025. NBU methodology confirms quarterly BOP publication/revisions and separate IIP revision policy. UKR transaction-column numeric cross-check remains PASS; formal IIP-to-BOP P_F and same-vintage bridge NOT_ESTABLISHED; PARTIAL / NOT PASS.
- CHN C135 followed the official SAFE English detail-page attachment. It resolves to the same XLSX endpoint already tested; web retrieval returns unsupported XLSX MIME. No alternate file bytes or workbook hash. Stop repeating the endpoint; CHN remains PARTIAL / NOT PASS.
- Reports: docs/GCR_UKRAINE_UKR_Q2_2026_NBU_IIP_TRANSACTION_BRIDGE_AND_IMF_DUAL_LEG_CHECK_CONTINUATION134_20261121.md; docs/GCR_CHINA_CHN_SAFE_DETAILED_BOP_TIME_SERIES_ACCESS_AUDIT_20261120.md. Next action: choose the next executable high-weight unvalidated country from fixed cohort after checking current priority queue; do not rebuild cohort or re-query IMF. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 136 — CHN SAFE Chinese attachment and COL BanRep series discovery (2026-11-21)
- CHN: found the distinct official Chinese-language SAFE record (index 000014453-2019-00427; dispatch 2026-09-29) and a different XLSX attachment URL: https://www.safe.gov.cn/safe/file/file/20260929/6674650e17de4f20a45c64610118a96f.xlsx. Browser retrieval returned 400 unsupported XLSX MIME; direct container download also failed. No bytes/hash/workbook content. Stop both known endpoint retries. CHN remains PARTIAL / NOT PASS.
- COL: official BanRep SUAMECA catalogue confirms separate quarterly portfolio net-acquisition-of-assets and net-incurrence-of-liabilities BOP series, both current USDm, 2000-Q1 through 2026-Q2, disclosed 2026-09-01. Catalogue/series pages returned 502/timeout in this retrieval bridge; no series IDs, exact Q2 values, raw bytes or hash. Series discovery PASS; values and national sign/vintage validation NOT_DONE; COL PARTIAL/BLOCKED.
- Detail: docs/GCR_CHN_SAFE_CHINESE_ATTACHMENT_AND_COL_BANREP_SERIES_DISCOVERY_CONTINUATION136_20261121.md.
- Next: retrieve the two already identified COL series through a genuinely different supported export/API route; compare separately to existing archived IMF rows. No IMF re-query/cohort rebuild. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 137 — Banxico MEX Q2-2026 dual-leg check; COL API migration root-cause (2026-11-21)
- COL: official BanRep notice states the SDMX API was updated from 26-Oct-2026 and the previous API version retired after 15-Nov-2026. New October-2026 v4.0 guide documents REST endpoint https://totoro.banrep.gov.co/sdmx/rest/, agency BANREP.CIE and XML/JSON/CSV. Its listed DataFlows do not include BOP; do not invent a BOP Flow ID. Official multiple-download catalogue still lists separate quarterly portfolio asset/liability BOP series through Q2-2026 in current USDm, disclosed 01-Sep-2026, but exact export remains inaccessible. COL stays PARTIAL/BLOCKED; stop old REST retries.
- MEX: used existing IMF 12-country exact-key receipt only; no IMF re-query/cohort rebuild. Official Banxico Q2-2026 BOP report (25-Aug-2026), Cuadro 3, reports portfolio asset net acquisition +USD8,937m, liability net incurrence +USD10,561m, A-B=-USD1,624m. Archived IMF exact rows: asset OBS_VALUE 8,937,255,098 SCALE=6; liability OBS_VALUE 10,561,285,114 SCALE=6. USDm residuals vs Banxico whole-million values: -0.255098m assets and -0.285114m liabilities, both inside ±0.5m rounding. Separate-leg numeric comparison and sign/period checks PASS at published rounding; same-vintage/revision bridge NOT_ESTABLISHED. MEX PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_IMF_DUAL_LEG_VALIDATION_CONTINUATION137_20261121.md.
- Next: seek dated Banxico Q2 revision/vintage bridge for MEX; for COL wait for a supported BOP data export or move to the next fixed-cohort member. No IMF re-query/cohort rebuild. ₹0; protected production invariants unchanged; UNKNOWN never PASS.


## Continuation 138 — Hungary HUN Q2-2026 MNB separate portfolio legs and methodology gate (2026-11-21)
- Preflight reopened Master Continuity Ledger, GCR Master Priority Queue, fixed 63-country cohort, MEX C137 and existing archived IMF raw asset/liability panels. HUN is a fixed-cohort member with no dedicated national Q2 portfolio dual-leg report in the repository tree; no IMF re-query or cohort rebuild.
- Official MNB Statistics Portal Q2-2026 BOP/IIP release, published 25-Sep-2026, reports portfolio net assets -EUR6,277m, assets expanded +EUR2,104m and liabilities expanded +EUR8,380m in the “Net lending (FA) by instruments” section. These are separate financial-account flow legs, not IIP closing stocks. Rounded component arithmetic differs by EUR1m (2,104−8,380=-6,276 vs reported -6,277); retained as a rounding REVIEW, not forced.
- Official MNB BPM6 methodology (Sep-2024) establishes currency-by-currency monthly flows converted to HUF using MNB daily middle-rate monthly averages; quarterly flows sum monthly; EUR presentation derives from HUF via monthly-average HUF/EUR. March/September are longer 4-year revision windows; Q2 2026 publication revised BOP back to 2022. Portfolio transactions derive from security-position changes adjusted for price/FX effects; some household foreign-custody holdings are estimated.
- Reused existing archived IMF HUN Q2 rows without new query: A_NFA_T OBS_VALUE=2,434,272,117.820269 USD, SCALE=6; L_NIL_T=9,813,617,187.260281 USD, SCALE=6. Original values/attributes preserved.
- MNB national separate-leg source and methodology PASS; exact cross-currency reconciliation NOT_DONE because MNB's prescribed monthly conversion method cannot be reproduced by a simple quarterly EUR/USD average; item-level IMF equivalence and same-vintage bridge NOT_ESTABLISHED. HUN PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_HUNGARY_HUN_Q2_2026_MNB_IMF_PORTFOLIO_SOURCE_AND_METHOD_CROSSWALK_CONTINUATION138_20261121.md.
- Next: obtain MNB monthly BOP and exact monthly conversion series; reproduce the MNB method; verify item-level mapping and same-vintage. No IMF re-query/cohort rebuild. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 139 — HUN monthly portfolio route closed; ALB Bank of Albania Q2 source gate opened (2026-11-21)
- HUN official MNB monthly-data route bounded: index lists HUF/EUR monthly BOP categories updated 13-Nov-2026, but the dedicated monthly publication page explicitly states only selected estimates are published for the open quarter and monthly time series are not published. No continuous monthly portfolio asset/liability rows for Apr–Jun 2026 are available on that route. HUN remains PARTIAL / NOT PASS; no monthly synthetic split or quarterly FX shortcut. HUN C138 report addendum records closure.
- Selected ALB from the existing immutable 63-country Q2 cohort after preflight; no dedicated ALB Q2 national portfolio report found. Official Bank of Albania Statistics Calendar schedules Q2-2026 BOP for 10-Sep-2026. Official quarterly BOP table, updated 10-Sep-2026, is in EUR millions and explicitly exposes portfolio asset parent C.2.A and liability parent C.2.L, each with equity and debt subcomponents.
- ALB national numeric Q2 rows and raw export were not captured; taxonomy/source route PASS only. No unsupported value inference. Reused archived IMF Q2 rows without new request: A_NFA_T OBS_VALUE=181700604.8387097 USD, SCALE=6; L_NIL_T=145011618.7096774 USD, SCALE=6. Numeric comparison NOT_DONE; sign/item mapping and same-vintage NOT_ESTABLISHED; ALB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_BOP_PORTFOLIO_SOURCE_GATE_CONTINUATION139_20261121.md. HUN addendum is in docs/GCR_HUNGARY_HUN_Q2_2026_MNB_IMF_PORTFOLIO_SOURCE_AND_METHOD_CROSSWALK_CONTINUATION138_20261121.md.
- Next: capture Bank of Albania's official Q2 machine-readable BOP table export/raw bytes and exact C.2.A/C.2.L values; verify sign, aggregation, scale and vintage. No IMF re-query/cohort rebuild. ₹0; protected production invariants unchanged; UNKNOWN never PASS.


## Continuation 140 — ALB official BPM6 sign/methodology verified; exact interactive Q2 export remains unextracted (2026-11-21)
- Official Bank of Albania confirms BPM6 BOP compilation and distinguishes BOP transaction flows from IIP stocks. Official 2014 BPM6 transition commentary: financial-account increases in assets/liabilities positive, decreases negative; balance = assets minus liabilities. IMF GDDS/DQAF ALB BOP metadata: EURm publication, non-EUR transactions converted to ALL using monthly transaction-time rates, financial transactions accrual basis, revision policy fixed in methodological notes; detailed time-series downloadable in Excel and dynamic HTML copyable to Excel.
- Reopened official Bank of Albania Main data page cregtab_id=645: Q2 BOP dataset, quarterly, EURm, update 10-Sep-2026; C.2.A and C.2.L with equity/debt children confirmed. Current web retrieval surface returns index/interactive controls only, not selected observation cells or workbook bytes. This is a retrieval-channel boundary, not source absence. No numeric national values or SHA-256 claimed.
- ALB sign/methodology PASS; exact Q2 asset/liability values NOT_CAPTURED; raw export/hash NOT_CAPTURED; numeric comparison NOT_DONE; vintage NOT_ESTABLISHED; ALB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Archived IMF exact rows retained; no new IMF request.
- Detail: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_BOP_PORTFOLIO_SOURCE_GATE_CONTINUATION139_20261121.md (Continuation 140 addendum).
- Next: obtain official interactive Excel/HTML export through supported browser route; preserve raw bytes and SHA-256, extract parent/child portfolio legs, compare separately to archived IMF rows. If unavailable, retain PARTIAL and advance fixed cohort. No guessed API, IMF re-query or cohort rebuild. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 141 — ALB Main-data period ceiling confirmed (2026-11-21)
- Reopened official Bank of Albania Main data page: quarterly, EURm, C.2.A/C.2.L taxonomy visible, but browser-readable period picker ends Q3-2025 and methodology note references 2017 vintage. It cannot serve as Q2-2026 numeric evidence. The statistics index separately advertises the quarterly BOP dataset updated 10-Sep-2026; that index does not expose selected Q2-2026 observations. Direct interactive detail URL retrieval also returned inaccessible. No guessed API/export request and no invented numeric data.
- Official 2014 BPM6 commentary confirms financial-account asset/liability increases positive, decreases negative; financial-account balance is asset change minus liability change; BOP flows published in EUR with average exchange rate for flows (end-period rate for stocks). Exact 2026 transaction FX and vintage bridge remain unestablished.
- ALB remains PARTIAL / NOT PASS; Q2 national legs NOT_CAPTURED, raw export/hash NOT_CAPTURED, dual-leg numeric comparison NOT_DONE, vintage NOT_ESTABLISHED; aggregate NOT_AUTHORIZED. Stop retrying this legacy Main-data view. Next: Q2-specific supported export or advance to another fixed-cohort member. No IMF re-query/cohort rebuild; ₹0; no production changes; UNKNOWN never PASS.


## Continuation 142 — Angola AGO Q2-2026 BNA source-family gate opened (2026-11-21)
- Reopened Master Ledger, Priority Queue and fixed 63-country cohort; AGO is an eligible fixed-cohort member and no dedicated AGO Q2-2026 national portfolio dual-leg validation report existed in repository inventory. Selected as a high-priority oil-exporting EMDE. No IMF re-query/cohort rebuild.
- BNA official portal identifies External Statistics and BOP/IIP report publication family, but current browser-readable SPA route exposes no extractable content or report bytes. BNA Q2-2026 External Statistics Information Note was publicly announced 4-Sep-2026; contemporaneous reporting quotes current-account surplus ~USD2.07–2.08bn and capital-and-financial-account deficit USD2,516.6m. These are broad account-level totals only, not portfolio asset/liability legs. IMF GDDS metadata describes historic annual BOP/IIP dissemination and quarterly bulletin mailing-list distribution; plausible access boundary, not proof of missing detailed data.
- Reused exact archived IMF rows: AGO A_NFA_T OBS_VALUE=23014088.470948 USD SCALE=6; L_NIL_T=1500000000 USD SCALE=6. Asset/liability raw panel blob SHAs remain 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1. No conversion, netting, or IMF re-query.
- National Q2 portfolio legs/raw bytes/hash NOT_CAPTURED; taxonomy/sign/FX bridge NOT_ESTABLISHED; same-vintage NOT_ESTABLISHED; dual-leg reconciliation NOT_DONE; AGO PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Do not infer legs from the reported capital-and-financial-account net deficit.
- Detail: docs/GCR_ANGOLA_AGO_Q2_2026_BNA_EXTERNAL_STATISTICS_PORTFOLIO_SOURCE_GATE_CONTINUATION142_20261121.md.
- Next: obtain Q2 BNA note/report attachment or official quarterly-bulletin source via supported official route; preserve bytes/metadata/SHA-256; extract separate portfolio legs and verify sign/FX/scale/vintage. If unavailable, retain PARTIAL and advance. No repeated SPA retry, IMF re-query or cohort rebuild. ₹0; no production changes; UNKNOWN never PASS.

## Continuation 143 — Armenia ARM Q2-2026 CBA BOP XLS route identified; stock/flow boundary enforced (2026-11-21)
- Reopened Master Ledger, Priority Queue and immutable 63-country cohort; ARM is a cohort member with no dedicated ARM Q2-2026 national portfolio flow dual-leg report in repository inventory. No IMF re-query/cohort rebuild.
- Official CBA legacy External Sector Statistics page exposes direct BPM6 BOP workbook: https://old.cba.am/stat/stat_data_eng/BOP_eng_for_site_BPM6_rev.xls. Browser fetch failed with 400 Unsupported content-type application/vnd.ms-excel; direct container download also failed. Exact workbook bytes/sheets/hash not captured.
- CBA BOP metadata: USD millions, quarterly/annual, BPM6, residency/accrual/double-entry, annual revisions generally end-June. CBA methodology note records 2026 revisions to 2022–2025 goods/imports, insurance/freight, telecom/computer/information services and 2024–2025 compensation/personal transfers; no portfolio unchanged assumption.
- Armstat NSDP Q2/26 BOP flows (USDm) visible: current account -749.7; capital +13.2; financial account -421.4; direct investment -287.5; derivatives +2.6; other investment -235.0; reserves +357.0. Portfolio flow not shown in visible summary; this is not zero. Same page shows IIP END-OF-PERIOD portfolio asset stock 2,131.2 USDm and liability stock 2,526.7 USDm; strictly excluded from BOP flow test. IMF DSBB metadata confirms national BOP FA classification includes portfolio investments.
- Reused archived IMF exact rows: ARM A_NFA_T OBS_VALUE=-206248729.725102 USD SCALE=6; L_NIL_T=52279059.5905749 USD SCALE=6. Raw panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- National portfolio flow legs NOT_CAPTURED; workbook bytes/hash NOT_CAPTURED; sign/scale/vintage bridge NOT_ESTABLISHED; numeric comparison NOT_DONE; ARM PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. IIP stocks are not substitutes.
- Detail: docs/GCR_ARMENIA_ARM_Q2_2026_CBA_BOP_XLS_SOURCE_AND_STOCK_FLOW_BOUNDARY_CONTINUATION143_20261121.md.
- Next: recover exact official XLS via supported spreadsheet/browser or owner-side save, preserve raw bytes/hash, extract Q2 portfolio legs and verify vintage/sign/scale. If inaccessible, retain PARTIAL and advance. No repeated identical XLS fetch, IMF re-query, cohort rebuild; ₹0; no production changes; UNKNOWN never PASS.
## Continuation 144 — Kazakhstan KAZ Q2-2026 NBK portfolio dual-leg numeric reconciliation (2026-11-21)
- Reopened Master Ledger, Priority Queue and immutable 63-country cohort; KAZ is a cohort member and repo search found no dedicated KAZ Q2-2026 national dual-leg report. No IMF re-query/cohort rebuild.
- Official NBK Statistical Bulletin N09 (382), September 2026, table 1.3, pp.9–10, https://nationalbank.kz/file/download/138795, provides Q2-2026 portfolio legs in USDm: net acquisition of financial assets +1,545.1; net incurrence of liabilities +4,448.9.
- Reused archived IMF exact rows: A_NFA_T OBS_VALUE=1545080690.27593 USD SCALE=6; L_NIL_T=4448877446.24013 USD SCALE=6. Raw panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- Expressing archived USD raw values in USDm using declared SCALE=6: assets 1,545.08069027593 vs NBK 1,545.1 (difference +0.01930972407); liabilities 4,448.87744624013 vs NBK 4,448.9 (difference +0.02255375987). Both PASS at national displayed precision 0.1 USDm. No sign inversion/netting.
- NBK published financial-account sign commentary: minus indicates inflow and plus outflow. National unit USDm and quarterly frequency supported by NBK/BNS metadata. Same-vintage remains NOT_ESTABLISHED: archived IMF 19-Nov panel vs NBK bulletin/revision history not bridged. PDF binary/hash NOT_CAPTURED.
- KAZ dual-leg numeric gate PASS at publication rounding; full vintage acceptance PARTIAL; aggregate NOT_AUTHORIZED. Do not claim same vintage or aggregate eligibility.
- Detail: docs/GCR_KAZAKHSTAN_KAZ_Q2_2026_NBK_PORTFOLIO_DUAL_LEG_NUMERIC_RECONCILIATION_CONTINUATION144_20261121.md.
- Next: archive NBK PDF bytes/hash and secure exact vintage bridge; retain dual-leg numeric PASS; then advance cohort. ₹0; no production changes; UNKNOWN never PASS.
## Continuation 145 — KAZ N09 publication-date and revision-window correction (2026-11-21)
- Correction to Continuation 144 wording: the cited NBK Statistical Bulletin N09 (382) is the issue labelled N09, but NBK's official bulletin index explicitly lists its publication date as 30-Oct-2026. The 30-Sep-2026 issue is N08. Do not call N09 the September 2026 bulletin. Official index: https://nationalbank.kz/en/news/statisticheskiy-byulleten/rubrics/2596.
- The official NBK Q2-2026 table values remain +1,545.1 USDm portfolio asset net acquisition and +4,448.9 USDm liability net incurrence; the linked official N09 table source remains https://nationalbank.kz/file/download/138795. Numeric comparison against archived 19-Nov IMF raw panel remains PASS at 0.1 USDm publication precision.
- Crucial vintage evidence: NBK BOP metadata states final quarterly data are published 90 days after quarter-end; earlier quarters are updated when final data are released; revisions occur twice yearly, in October and April, covering two years before the reporting year. Source: https://nationalbank.kz/en/news/metadannye/7253. Thus Q2-2026 falls inside the October revision window; N09 published 30-Oct is an October-vintage publication, not a September vintage.
- The IMF archive snapshot date is 19-Nov-2026, later than N09. However, no NBK revision ledger / exact release payload timestamp tied to the two portfolio rows and no IMF extraction-vintage metadata proving same synchronized vintage has been captured. Therefore same-vintage remains NOT_ESTABLISHED; do not infer same vintage merely from dates or rounded numeric equality.
- Official index distinguishes N09 (30-Oct-2026) from N08 (30-Sep-2026). Earlier text in Continuation 144 saying 'September 2026 Statistical Bulletin' is corrected by this addendum; the table values and separate-leg numeric calculations are unchanged.
- Current acceptance: national dual-leg numeric comparison PASS at 0.1 USDm; source issue date corrected to 30-Oct-2026; vintage alignment NOT_ESTABLISHED; PDF bytes/SHA256 NOT_CAPTURED; aggregate NOT_AUTHORIZED.
- Next: only promote vintage gate if an exact archived October NBK payload/revision history and IMF series-vintage provenance are obtained. Otherwise retain PARTIAL and advance to next eligible cohort member. No repeat numeric extraction, IMF re-query or cohort rebuild.
## Continuation 146 — Azerbaijan AZE Q2-2026 CBAR portfolio-only source scope gate (2026-11-21)
- Reopened Master Ledger, Priority Queue and immutable 63-country cohort. AZE is an eligible member; no dedicated Q2-2026 national portfolio-only dual-leg validation report found. No IMF re-query/cohort rebuild.
- Official CBAR Statistical Bulletin 09/2026, Table 1.4, USDm, QII 2026: https://uploads.cbar.az/assets/34f2e92e50d556d098dd5b36f.pdf. It publishes top-level net acquisition of financial assets and net incurrence of liabilities, but both subcategory rows combine 'portfolio and other investments'; no separate Q2 portfolio-only values are exposed. Combined category is not a valid portfolio-only proxy.
- CBAR 15-Sep-2026 H1 briefing as reported by APA gives six-month portfolio component figures (assets -USD0.3bn, liabilities -USD2.0bn). These are H1 cumulative, not Q2-only, and cannot substitute for Q2 or be differenced absent Q1 same-vintage portfolio-only rows.
- Reused archived IMF exact rows: AZE A_NFA_T OBS_VALUE=-333337000 USD SCALE=6; L_NIL_T=-8044000.0000001 USD SCALE=6. Raw panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1. No conversion, netting, residual inference or IMF re-query.
- National Q2 portfolio-only asset/liability legs NOT_CAPTURED; Q2 combined portfolio+other rows explicitly excluded; national sign/scale/vintage bridge NOT_ESTABLISHED; numeric comparison NOT_DONE; AZE PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_AZERBAIJAN_AZE_Q2_2026_CBAR_PORTFOLIO_SOURCE_SCOPE_GATE_CONTINUATION146_20261121.md.
- Next: obtain official detailed Q2 BOP annex/workbook with portfolio separated from other investment, preserve bytes/hash, compare two legs and vintage. If unavailable, retain PARTIAL and advance; do not derive Q2 from H1 or combined rows. ₹0; no production changes; UNKNOWN never PASS.
## Continuation 147 — Ecuador ECU Q2-2026 BCE portfolio dual-leg numeric reconciliation (2026-11-21)
- Reopened Master Priority Queue, Master Continuity Ledger and immutable 63-country Q2 cohort; ECU is eligible and no dedicated ECU Q2-2026 dual-leg report was found. No IMF re-query/cohort rebuild.
- Official BCE SDDS/NEDD English external-sector page, last updated 10-Nov-2026, publishes Q2/26 BOP USDm with separate portfolio rows: asset net acquisition -595.2; liability net incurrence +1,000.3. Page says unless otherwise indicated data are final and BOP/IIP follow IMF BPM6. BCE Q2 press release dated 1-Oct-2026 independently confirms portfolio assets decreased USD595.2m and total liabilities incurred USD1,519.3m.
- Reused archived IMF rows: ECU A_NFA_T OBS_VALUE=-595164167.96001 USD SCALE=6; L_NIL_T=1000348809 USD SCALE=6. Raw panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- Declared SCALE=6 display conversion only: assets -595.16416796001 USDm vs BCE -595.2 (difference -0.03583203999); liabilities +1,000.348809 USDm vs BCE +1,000.3 (difference -0.048809). Both PASS at national 0.1 USDm precision; no sign inversion or netting.
- National separate-leg/period/unit/BPM6 scope PASS; archived IMF raw row provenance PASS. Same-vintage NOT_ESTABLISHED (BCE NEDD update 10-Nov; IMF archive 19-Nov but no exact synchronized release/extraction vintage). National raw HTML/PDF SHA256 NOT_CAPTURED. ECU numeric dual-leg gate PASS at publication precision; full acceptance PARTIAL; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_ECUADOR_ECU_Q2_2026_BCE_PORTFOLIO_DUAL_LEG_NUMERIC_RECONCILIATION_CONTINUATION147_20261121.md.
- Next: archive exact national page/report bytes and SHA256, obtain same-vintage metadata, then advance cohort. No repeated numeric extraction, IMF re-query or cohort rebuild. ₹0; no production changes; UNKNOWN never PASS.
## Continuation 148 — Costa Rica CRI Q2-2026 SECMCA/BCCR portfolio dual-leg numeric comparison (2026-11-21)
- Reopened Master Priority Queue, Master Continuity Ledger and fixed 63-country cohort; CRI is a cohort member and no dedicated CRI Q2-2026 portfolio dual-leg report found. No IMF re-query/cohort rebuild.
- SECMCA ESEA analytical BOP page for Costa Rica displays separate Q2-2026 portfolio investment asset and liability flows in USDm: assets +1,275.5; liabilities +1,167.5. Q2 is the second-quarter column (not H1). It further splits assets into equity/fund shares 998.7 and debt 276.7; liabilities into equity/fund shares 16.0 and debt 1,151.5. SECMCA describes BOP as transactions over a period and units USDm.
- BCCR NEDD page independently shows Q2/26 and DSBB standards/final-data statement, but its visible summary only gives total financial account -2,474.6 USDm; separate IIP portfolio rows are stocks and excluded from flow test. Thus detailed flow legs are from SECMCA regional statistical portal, not yet captured from BCCR primary export.
- Reused IMF raw rows: CRI A_NFA_T OBS_VALUE=1275459662.03478 USD SCALE=6; L_NIL_T=1167506330.15469 USD SCALE=6. Panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- Display conversion only via SCALE=6: assets +1,275.45966203478 vs SECMCA +1,275.5 (difference +0.04033796522); liabilities +1,167.50633015469 vs SECMCA +1,167.5 (difference -0.00633015469). Both PASS at 0.1 USDm precision; no sign inversion/netting.
- National primary BCCR raw export/series IDs and SHA256 NOT_CAPTURED; exact same-vintage NOT_ESTABLISHED (SECMCA row-specific revision vintage and IMF extraction-vintage not linked). Numeric dual-leg gate PASS at portal precision; full acceptance PARTIAL; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_COSTA_RICA_CRI_Q2_2026_SECMCA_BCCR_PORTFOLIO_DUAL_LEG_NUMERIC_RECONCILIATION_CONTINUATION148_20261121.md.
- Next: capture SECMCA export and metadata, map to BCCR primary series, verify revision/vintage; then advance cohort. No repeated numeric extraction, IMF re-query or cohort rebuild. ₹0; no production changes; UNKNOWN never PASS.
## Continuation 149 — Dominican Republic DOM Q2-2026 BCRD quarterly BOP source gate (2026-11-21)
- Reopened Master Priority Queue, Master Continuity Ledger and fixed 63-country cohort; DOM is a member, no dedicated Q2-2026 national portfolio dual-leg report found. No IMF re-query/cohort rebuild.
- BCRD official Sector Externo page lists quarterly BPM6 BOP dataset 2010–2026 and direct XLSX: https://cdn.bancentral.gov.do/documents/estadisticas/sector-externo/documents/bpagos_trim_6.xlsx. Browser fetch failed with unsupported content-type application/octet-stream; direct download failed; workbook bytes/sheets/hash not captured.
- BCRD Informe Enero-Junio 2026 (Sept 2026), pp.41–42 / Anexo 3 pp.80–81 provides H1 cumulative portfolio legs: assets +305.2 USDm; liabilities +2,366.5 USDm. Explicitly not Q2-only. BCRD preliminary Jan-Sep 2026 report gives 9M cumulative legs: assets +136.3 USDm; liabilities +2,473.9 USDm. Explicitly not Q2-only. No H1/9M-to-Q2 inference or netting.
- H1 table's sign note: negative = Dominican net borrowing from rest of world; positive = net lending. Do not infer exact Q2 signs from cumulative rows.
- Reused IMF raw rows: DOM A_NFA_T OBS_VALUE=340200000 USD SCALE=6; L_NIL_T=-184000000 USD SCALE=6. Raw panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1. No transformation or IMF re-query.
- Q2 national portfolio asset/liability legs NOT_CAPTURED; H1/9M separate legs captured but wrong period; sign/scale/vintage bridge NOT_ESTABLISHED; numeric comparison NOT_DONE; DOM PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_DOMINICAN_REPUBLIC_DOM_Q2_2026_BCRD_QUARTERLY_BOP_XLS_SOURCE_GATE_CONTINUATION149_20261121.md.
- Next: recover exact BCRD quarterly XLSX, preserve bytes/hash and inspect Q2-only portfolio legs, then compare and establish vintage. If inaccessible, retain PARTIAL and advance. Do not repeat same unsupported fetch, use H1/9M as Q2, or infer residuals. ₹0; no production changes; UNKNOWN never PASS.
## Continuation 150 — Panama PAN Q2-2026 INEC MBP6 Excel access and period gate (2026-11-21)
- Reopened Master Priority Queue, Master Continuity Ledger and fixed 63-country cohort. PAN is a cohort member; no dedicated Q2-2026 national portfolio dual-leg report found. No IMF re-query/cohort rebuild.
- INEC official BOP publication dated 25-Sep-2026 is explicitly January–June 2026 (H1), uses BPM6 tables and public/private aggregate sector. Official page exposes MBP6 Table 1 Excel: https://www.inec.gob.pa/archivos/P0774740120260925095521Cuadro%201.%20Componentes%20Normalizados%20-%20MBP6.xlsx. Browser retrieval failed with 400 Unsupported content-type application/vnd.openxmlformats-officedocument.spreadsheetml.sheet; workbook bytes/sheets/hash not captured.
- Current INEC publication index lists the H1-2026 release and prior Q1-2026 release dated 26-Jun-2026, but no Q2-only 2026 BOP release. H1 must not be treated as Q2 or differenced with Q1 without exact same-vintage portfolio-only rows.
- Reused exact IMF rows: PAN A_NFA_T OBS_VALUE=3328699298.09 USD SCALE=6; L_NIL_T=450738775.03 USD SCALE=6. Raw panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1. No conversion, netting or IMF re-query.
- National Q2 portfolio legs NOT_CAPTURED; Q2-only publication NOT_ESTABLISHED; H1 substitute prohibited; national sign/scale/vintage bridge NOT_ESTABLISHED; numeric comparison NOT_DONE; PAN PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_PANAMA_PAN_Q2_2026_INEC_BOP_MB6_EXCEL_ACCESS_AND_PERIOD_GATE_CONTINUATION150_20261121.md.
- Next: recover official workbook and await/locate Q2-only release; preserve bytes/hash, extract separate Q2 legs, compare only after period and vintage proof. If absent, retain PARTIAL and advance. ₹0; no production changes; UNKNOWN never PASS.

## Continuation 151 — Colombia COL Q2-2026 BanRep quarterly source confirmation (2026-11-21)
- Reopened Master Ledger, Priority Queue, immutable 63-country cohort, prior COL source-boundary report and batch-10 queue. Reused archived IMF rows; no IMF re-query or cohort rebuild.
- New official BanRep Q2-2026 BOP/IIP report (published 1-Sep-2026) explicitly says Q2 net portfolio-instrument liquidations partially offset net capital inflows, but the accessible narrative does not publish separate numerical asset/liability transaction legs. End-June IIP portfolio positions are stocks and excluded.
- Official SUAMECA multiple-download catalogue independently lists separate quarterly portfolio asset net-acquisition and liability net-incurrence series, each in current USDm, from 31-Mar-2000 through 30-Jun-2026, last updated 1-Sep-2026. This confirms the correct official series families and Q2 coverage; exact series IDs and Q2 values were not exposed in the captured catalogue response.
- BanRep's official user guide confirms the multiple-download service is designed to select historical variables and generate tables; the documented export control is desktop-only. The previously tested direct portal page returned 502. No raw export, response bytes, retrieval timestamp, SHA-256, or exact vintage metadata captured.
- Detail: docs/GCR_COLOMBIA_COL_Q2_2026_BANREP_SUAMECA_OFFICIAL_QUARTERLY_SOURCE_CONFIRMATION_CONTINUATION151_20261121.md (commit c3ddbbbfedc47208aeee8460d59dabbc7e4e099d).
- Acceptance: cohort PASS; official separate series identity/quarterly frequency/USDm/Q2 coverage PASS; exact values/IDs/raw export/hash NOT_CAPTURED; sign/vintage NOT_ESTABLISHED; numeric comparison NOT_DONE; COL PARTIAL / BLOCKED, NOT PASS; aggregate NOT_AUTHORIZED.
- Next: use documented desktop SUAMECA export or a genuinely different supported official export route for both legs together; if inaccessible, stop repeating the same 502 route and advance. Do not use IIP stocks, narrative, or net flow as substitutes. ₹0; no production changes; UNKNOWN never PASS.


## CPV — Cabo Verde Q2-2026 BCV official BOP source gate (Continuation 153, 2026-11-21)
- Selected from the immutable 63-country Q2-2026 dual-leg cohort after Continuation 152 retained COL PARTIAL/BLOCKED and the prior queue preflight found no CPV country report. No cohort rebuild or IMF re-query.
- BCV official BOP catalogue (page rendering 17-Nov-2026) lists XLS “Balança de Pagamentos” covering 2012-Q1 through 2026-Q2. Exact workbook URL was followed via web and attempted via separate direct byte-download route; both failed (timeout/download failure). No workbook bytes, sheet structure, Q2 values, raw receipt or SHA-256. Catalogue coverage is not proof of separate portfolio legs.
- BCV Q1 bulletin shows a net portfolio line only and is not a Q2 substitute. BCV statistical overview distinguishes quarterly BOP transactions from quarter-end IIP stocks.
- Methodology conflict: IMF e-GDDS metadata describes BPM5/CVE and average monthly FX; BCV March-2026 bulletin footnote says BPM6. Metadata freshness not established; do not silently choose a standard.
- Reused exact archived IMF Q2 rows: CPV A_NFA_T OBS_VALUE=364678.4706264281 USD SCALE=6; L_NIL_T OBS_VALUE=0 USD SCALE=6. Raw panel Git blob SHAs 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1. No conversion or comparison admitted.
- CPV cohort/IMF row presence PASS; official workbook locator and period coverage PASS; national dual-leg layout NOT_VERIFIED; current BPM version CONFLICT; national values/raw bytes/hash NOT_CAPTURED; sign/scale/vintage NOT_ESTABLISHED; numeric comparison NOT_DONE; CPV PARTIAL/BLOCKED, NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_CABO_VERDE_CPV_Q2_2026_BCV_OFFICIAL_BOP_SOURCE_GATE_CONTINUATION153_20261121.md (commit c5199494261675cc599bd5f82e3862ba9cf41c9d). Next: genuinely different supported BCV export route and current methodology evidence; otherwise advance. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 154 — Georgia GEO Q2-2026 NBG official BOP source-boundary audit (2026-11-21)
- Re-fetched current ledger (pre-task blob SHA c6a953ff88dcae619023bfd11235a1e7936ad12a), GCR queue (0e5fb9304e5af696042aa1919f2f1fa49f651850), immutable 63-country cohort (31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8) and CPV Continuation 153. GEO is in fixed cohort with both IMF panel legs present; no prior dedicated GEO Q2 national dual-leg report found. No IMF query or cohort rebuild.
- Official NBG “Balance of Payments of Georgia (II Quarter 2026)” release, 30-Sep-2026, confirms Q2 and explicitly states BPM5. Accessible release text does not publish separate Q2 portfolio-asset/liability transaction amounts. Official NBG NSDP labels separate “Portfolio investment: Assets” and “Portfolio investment: Liabilities” in USDm, but the visible data period is Q3/21, stale for Q2-2026. NBG BOP publication page says data are regularly revised and revisions may apply to any period.
- Official NBG Q2 IIP release reports quarter-end stock positions; excluded from BOP transaction-flow validation. No current Q2 separate-leg dataset/API response, national raw bytes, receipt, timestamp or SHA-256 captured.
- Reused archived IMF raw rows: GEO A_NFA_T OBS_VALUE=325871168.2 USD SCALE=6; L_NIL_T OBS_VALUE=416264206.49 USD SCALE=6. Existing raw panel blob SHAs 15449e87c9057291a1f52f2f8cd9805df55f9fb8 and 15f379dc42e2760eb5f2384618e48f5ddc3177f1. No conversion or numeric comparison.
- Acceptance: cohort/IMF row presence PASS; official Q2 BOP release and BPM5 statement PASS; separate Q2 national transaction legs NOT_CAPTURED; visible NSDP labels PASS for taxonomy only but period stale; item/sign/scale/vintage equivalence NOT_ESTABLISHED; national raw bytes/hash NOT_CAPTURED; numeric comparison NOT_DONE; GEO PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_GEORGIA_GEO_Q2_2026_NBG_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION154_20261121.md (commit 3af8633ad131bf2aa95da82a48b4e4c8aff9c8f9).
- Next: investigate a genuinely different NBG current statistics export/API for Q2 separate portfolio transaction legs and dated revision metadata; do not retry same release page, use stale NSDP values or substitute IIP stocks. If unavailable, retain GEO PARTIAL and advance. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 155 — BDI Burundi Q2-2026 official BRB source boundary (2026-11-21)
- Rank-1 country validation continues from GEO. BDI is confirmed in the immutable 63-country cohort with both archived IMF Q2 rows present; no prior dedicated BDI Q2 national dual-leg report.
- BRB Q4-2025 Monetary Policy Report (published 26-Feb-2026) Table 9 supplies historical separate portfolio asset/liability legs in MBIF, but not target Q2-2026. Current BRB “Autres Documents” index shows Q4-2025/Q3-2025 reports; no Q2-2026 BOP table captured.
- Reused IMF Q2 raw rows: A_NFA_T=130723.2699945969 USD SCALE=6; L_NIL_T=0 USD SCALE=6. Raw panel blobs unchanged. No conversion or numeric comparison.
- BDI Q2 national legs NOT_CAPTURED; unit/sign/BPM/vintage bridge NOT_ESTABLISHED; BDI PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail report: docs/GCR_BURUNDI_BDI_Q2_2026_BRB_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION155_20261121.md.
- GEO source-route addendum: official NBG NSDP advertises BOP Browse Data / Download in SDMX, but exact download URL/current Q2 data not captured. NBG Q2-2026 release's BPM5 statement conflicts with NBG's own official notice that BPM6 applies from 2015 onward; GEO remains PARTIAL pending resolution.
- Next: continue rank-1 validation with the next eligible immutable-cohort member after duplicate-report and official-source feasibility checks. No IMF re-query/cohort rebuild, stock-as-flow, annual-to-quarter allocation, net-to-leg back-solving or production change. ₹0; UNKNOWN never PASS.


## Continuation 156 — BIH Bosnia and Herzegovina Q2-2026 CBBH source boundary (2026-11-21)
- Selected after BDI from immutable 63-country cohort; duplicate search found no dedicated BIH Q2 national dual-leg report. BGD skipped as its national net-only and annual-survey routes were already exhausted.
- CBBH release calendar schedules Q2-2026 BOP by 30-Sep-2026. Bulletin 2 2026 T15 contains BPM6 KM-million BOP and separate portfolio asset/liability legs only through Q1 2026 (Q1 asset=-101 KMm, liability=0 KMm; not Q2). CBBH official portal guide documents anonymous access and Excel/PDF export; dynamic Panorama Necto portal was inaccessible in this browser session, so Q2 export NOT_EXECUTED.
- IMF e-GDDS confirms quarterly CBBH BOP, KM million and revision practices. Reused exact archived IMF Q2 rows: BIH A_NFA_T=61489941.04204912 USD SCALE=6; L_NIL_T=1324417089.731674 USD SCALE=6. Raw panel blobs unchanged. No conversion/comparison.
- Q2 national legs/raw bytes/hash NOT_CAPTURED; portal execution NOT_EXECUTED; sign/scale/vintage bridge NOT_ESTABLISHED; BIH PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail report: docs/GCR_BOSNIA_HERZEGOVINA_BIH_Q2_2026_CBBH_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION156_20261121.md.
- Next: attempt exact anonymous CBBH portal Q2 export only through supported interactive access; if unavailable, retain BIH PARTIAL and advance to next eligible cohort member. No Q1/IIP/BIS/projection substitute, net-to-leg inference, IMF re-query, cohort rebuild or production changes. ₹0; UNKNOWN never PASS.


## Continuation 157 — BLZ Belize Q2-2026 CBB official BOP source boundary (2026-11-21)
- Selected after BIH from fixed cohort; no prior dedicated BLZ Q2 national dual-leg report. BIH CBBH dynamic portal remains NOT_EXECUTED; no repeat.
- Official CBB June-2026 Quarterly Review Table A.22 (page 51, $mn) publishes separate portfolio asset=0.0 and liability=0.0 for Jan–June 2026, H1 cumulative only. 2026 figures provisional. Table A.21 net-only and IIP Table A.31 not substitutes.
- Official BOP page exposes full XLSX locator; browser fetch returned HTTP 400 unsupported XLSX MIME, so no workbook bytes/sheets/Q2 values/hash. IMF e-GDDS describes quarterly BOP and separate portfolio legs.
- Reused IMF Q2 raw rows: BLZ A_NFA_T=142.2106890070215 USD SCALE=6; L_NIL_T=0 USD SCALE=6. Raw panel blobs unchanged. No conversion/comparison. BLZ Q2-only national legs NOT_CAPTURED; BLZ PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail report: docs/GCR_BELIZE_BLZ_Q2_2026_CBB_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION157_20261121.md.
- Next: supported raw-byte/export retrieval of CBB official XLSX; inspect exact Q2 dual legs. If inaccessible, retain BLZ PARTIAL and advance. No H1-to-Q2 inference, IIP substitution, net-to-leg inference, IMF query, cohort rebuild or production changes. ₹0; UNKNOWN never PASS.


## Continuation 158 — BOL (Bolivia) Q2-2026 source-gate result
- BOL was selected from the immutable 63-country cohort after checking the latest ledger/queue and confirming no prior dedicated BOL Q2 national dual-leg report. Both archived IMF Q2 rows are present; no re-query or cohort rebuild.
- BCB's official VI Manual page lists two quarter-specific files: “Balanza de Pagos” XLSX and “Series de tiempo: Balanza de Pagos” XLSX for SEGUNDO TRIMESTRE 2026. Both XLSX retrieval attempts failed at the supported web route (HTTP 400 unsupported XLSX MIME) and separate byte-download attempt did not yield bytes. The H1-2026 publication is not a Q2 substitute.
- IMF raw values reused exactly: A_NFA_T OBS_VALUE=-154107393.924487, SCALE=6; L_NIL_T OBS_VALUE=974071938.904098, SCALE=6. Raw panel blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 / 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- Status: official Q2 locators PASS; national values/bytes/layout NOT_CAPTURED; Q2 methodology/sign/unit/scale/vintage NOT_ESTABLISHED; comparison NOT_DONE; BOL PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_BOLIVIA_BOL_Q2_2026_BCB_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION158_20261121.md (commit 88a2d13a353f73a2af386fc1f31deaa4ab7879be).
- Next rank-1 bounded item: BLR Belarus source feasibility, after duplicate-report check; retain BOL PARTIAL and revisit only with a genuinely supported official BCB byte/export route. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 159 — BLR (Belarus) Q2-2026 source-gate result — Chapter 47 Part 7
- Selected after BOL from the immutable 63-country cohort; no duplicate dedicated BLR Q2 national dual-leg audit. Both archived IMF Q2 raw rows present; no IMF re-query/cohort rebuild.
- NBRB official BPM6 methodology and metadata confirm quarterly BOP, standard/analytic presentations, separate net asset acquisition/liability incurrence by functional category, portfolio investment classification, USD/BYN, and preliminary/revision policy. Live data page timed out/inaccessible; Q2-2026 national asset/liability values and raw bytes NOT_CAPTURED.
- Exact archived IMF values reused: A_NFA_T OBS_VALUE=6414501.08999999, SCALE=6; L_NIL_T OBS_VALUE=-325487157.39, SCALE=6. Raw panel Git blob SHAs unchanged: 15449e87c9057291a1f52f2f8cd9805df55f9fb8 / 15f379dc42e2760eb5f2384618e48f5ddc3177f1.
- Status: cohort/IMF row presence PASS; official BPM6/quarterly methodology PASS; national Q2 dual legs/raw bytes NOT_CAPTURED; Q2 vintage/item/sign/scale bridge NOT_ESTABLISHED; comparison NOT_DONE; BLR PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_BELARUS_BLR_Q2_2026_NBRB_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION159_20261121.md (commit 47c7d96056c770943d12cd7040b5cf95d726f2d2).
- Next rank-1 bounded action: supported NBRB Q2-2026 bulletin/data-export raw-byte retrieval; if inaccessible, retain BLR PARTIAL and advance. No IIP/annual/adjacent-quarter/net-total substitute, no production changes; ₹0; UNKNOWN never PASS.


## Continuation 160 — Chapter 47 Part 8 update (2026-11-21)
- BLR follow-up: NBRB official latest 2026 publication locator is Jan–June; exact PDF timeout/direct download failure; Q2 national legs remain uncaptured. Keep BLR PARTIAL; no H1 substitution.
- CHL selected after cohort/duplicate preflight. Official BCCh Q2 BOP publication + official BDE monthly source independently expose both portfolio transaction legs. Q2 BDE sums: assets USD 5,098.91m; liabilities USD 5,397.51m; net difference USD 298.60m, rounding to Q2 report's USD 299m net. No net-to-leg back-solving.
- IMF archived CHL Q2 values: asset 5,098,898,918.11 USD SCALE=6; liability 5,397,501,758.8 USD SCALE=6. Diagnostic /1e6 is near BDE sums but not admitted as PASS; exact same-vintage cut-off and source raw bytes/SHA-256 remain missing. CHL PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detailed report: docs/GCR_CHILE_CHL_Q2_2026_BCCH_BDE_MONTHLY_DUAL_LEG_VINTAGE_AUDIT_CONTINUATION160_20261121.md (commit df6d0252ef70c345308a1da44574671050f8141e).
- Next: documented raw export/API capture for the two BCCh BDE series, with response bytes, timestamp, series codes, vintage metadata and SHA-256; then exact sign/scale/vintage reconciliation. If unavailable, retain PARTIAL and advance. No IMF re-query/cohort rebuild or production changes; ₹0; UNKNOWN never PASS.


## Continuation 161 — Chapter 47 Part 9 priority update (2026-11-21)
- CHL Part 8 established separate official monthly BDE portfolio asset/liability flows and Q2 arithmetic, but not immutable raw bytes. Part 9 confirms the official free REST API is account/token-gated; no authorized BDE token in context, so no API request was made. The public Canasta UI advertises Excel export, but export action and bytes remain NOT_EXECUTED/NOT_CAPTURED.
- CHL stays PARTIAL / NOT PASS; raw SHA-256 and same-vintage metadata unresolved; aggregate NOT_AUTHORIZED.
- Rank-1 next: authorized BDE API or Canasta Excel export capture if available; otherwise stop retrying credential-gated endpoint and advance to next eligible immutable-cohort country. Do not request/store secrets or change production. ₹0; UNKNOWN never PASS.


## Continuation 162 — Chapter 47 Part 10 priority update (2026-11-21)
- COL remains PARTIAL/BLOCKED: official BanRep catalogue exposes separate quarterly portfolio asset/liability series through Q2-2026, but SUAMECA multiple-download returned 502 and prebuilt dashboard timed out; no exact Q2 observations/raw export captured. Do not substitute IIP stocks or financial-account net totals.
- Next eligible queue item: POL (Poland) per existing batch priority, after avoiding further identical COL 502/timeout/SDMX probes. For POL, use only a genuinely new XLSX-capable raw-byte route; prior exact NBP workbook endpoint already failed, so no identical retries. Preserve status until source bytes/legs/vintage/sign are evidenced. ₹0; UNKNOWN never PASS.


## Continuation 163 — Chapter 47 Part 11 priority update (2026-11-21)
- POL Q2 blocker partially resolved: distinct official NBP Q2 release (30-Sep-2026) Appendix 1 publishes separate portfolio assets 24,144 mn PLN and liabilities 70,910 mn PLN, with equity/debt components summing exactly to each leg. Prior bopa_en.pdf date mismatch does not apply to this separate Q2 PDF.
- Existing IMF exact values reused: +USD6,602m assets and +USD19,391m liabilities. NBP PDF raw-byte SHA-256 not captured; transaction USD/PLN conversion method and same-vintage bridge not established. No cross-currency comparison; POL remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Rank-1 next: obtain NBP PDF raw bytes/hash and authoritative transaction FX/vintage bridge or matched USD legs. If no route, preserve captured PLN legs and advance to next eligible country. Do not retry known NBP XLSX unsupported route. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 164 — Chapter 47 Part 12 priority update (2026-11-21)
- POL NBP methodology gate: official Sep-2023 methodological notes establish quarterly publication timing, September Q2 revision cycle (up to nine quarters), security-by-security source and portfolio transaction valuation, but do not specify exact Q2 portfolio transaction FX conversion rule. NBP Q2 release is Sep-30 vintage; IMF raw archive Nov-19; vintage equivalence NOT_ESTABLISHED.
- Raw Q2 PDF download via new container route failed; raw SHA-256 not captured. POL retains PARTIAL / NOT PASS. Next: seek explicit official reporting-form FX conversion spec or matched-vintage USD dual-leg table; otherwise advance, no repeated PDF attempts or ad-hoc FX. ₹0; UNKNOWN never PASS.


## Continuation 165 — Chapter 47 Part 13 priority update (2026-11-21)
- POL: Official NBP reporting notes v1.8 establish transaction FX rule for portfolio securities: actual exchange rate on transaction date (or §6 fallback actual rate / NBP average rate on preceding day); quarter-end average rate applies to end-period balances, not flows. PW-AIN and PW-RIN examples demonstrate trade-date rate distinctly from end-period rate.
- This closes the methodology-rule discovery gap, but does not permit converting national Q2 PLN aggregate totals to USD without transaction-level currency/date weights or an official matched USD Q2 dual-leg aggregate. NBP PDF SHA-256 and Sep-30 NBP vs Nov-19 IMF same-vintage bridge remain open. POL PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Next: seek official NBP Q2 USD dual-leg aggregate/series and vintage metadata; if unavailable, preserve PLN values and advance. No quarter-average/quarter-end/implied-rate aggregate conversion. ₹0; UNKNOWN never PASS.


## Continuation 166 — Chapter 47 Part 14 priority update (2026-11-21)
- POL: no official matched Q2-2026 USD portfolio asset/liability table found in bounded NBP official-domain search. Retain NBP Q2 legs in PLN (assets 24,144m; liabilities 70,910m); do not infer USD using aggregate FX. POL PARTIAL / NOT PASS.
- TUR: TCMB official page confirms monthly BPM6/EVDS and separate USD portfolio assets/liabilities. September summary table is Sep monthly + Jan-Sep cumulative + 12-month, not Q2-only. Existing Q2 PDF sums remain assets 5,749 vs IMF 5,749; liabilities 9,183 vs IMF 9,270 (87m unexplained). Exact official ZIP endpoint previously timed out; no new byte-preserving route, do not repeat. TUR PARTIAL / NOT PASS.
- Next eligible cohort member NPL: avoid previously failed NRB XLSX and stale NSDP/SDMX routes; use only a genuinely new official supported API/export. If unavailable, close once and advance to RWA. ₹0; no IMF re-query/cohort rebuild; aggregate NOT_AUTHORIZED; UNKNOWN never PASS.


## 2026-11-21 — Duplicate-prevention handoff correction
- Mandatory GCR historical task registry: `docs/GCR_Q2_2026_HISTORICAL_TASK_REGISTRY_AND_DUPLICATE_PREVENTION_GATE_20261121.md`.
- Correction to stale Continuation 166 handoff: NPL is NOT a fresh next task. Its NRB BPM6 XLSX, stale NSDP XML and wrong-family archive routes were already audited/closed across Continuations 55/56/58/94/128/130. Do not repeat absent a genuinely new supported official route.
- RWA is also NOT a fresh task: BNR portal source gate Continuation 97 and portal recheck Continuation 130 already exist; exact JS-only portal route remains unresolved. Do not repeat absent a new exact download/API/export route.
- SLV has Continuation 100 history and is not a new-country candidate. Reconcile the complete queue and report inventory before selecting any next country; stale rank snippets cannot override prior work.
- Enforce route fingerprints, PASS skip, named unmet gate for PARTIAL, no retry of closed BLOCKED routes without new evidence, and final re-fetch verification of report/ledger/queue. Aggregate remains NOT_AUTHORIZED; no production changes; ₹0; UNKNOWN never PASS.


## Continuation 167 — Honduras HND BCH Q2-2026 source gate (2026-11-21)
- Selected HND from the immutable 63-country cohort after preflight; no dedicated HND Q2 national dual-leg report found. Reused existing cohort; no IMF re-query/cohort rebuild.
- BCH official dynamic BOP page confirms quarterly/annual frequency and provides an XLSX locator. Official calendar specifies quarterly BOP reporting and a 90-day release schedule; SDDS page lists BOP Browse Data/SDMX.
- XLSX locator redirects to SharePoint WOPI app shell; container byte-download failed. Official SDMX XML route returned HTTP 400 unsupported text/xml. No raw bytes, sheets, observations, Q2 portfolio legs or SHA-256 captured. Q3-2025 chart is not Q2 evidence.
- HND PARTIAL / NOT PASS; Q2 portfolio assets/liabilities NOT_CAPTURED; sign/unit/vintage NOT_ESTABLISHED; comparison NOT_DONE; aggregate NOT_AUTHORIZED. Detail: `docs/GCR_HONDURAS_HND_Q2_2026_BCH_OFFICIAL_BOP_SOURCE_AND_XLSX_ACCESS_GATE_CONTINUATION167_20261121.md` (commit `bb1df78f301d016ab90b13c0d6fcbd2f342a0335`).
- Do not repeat identical XLSX/WOPI/XML routes. Reopen only with a new supported official API/export/byte route. Next selection must follow complete report-history preflight. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 168 — Chapter 47 Part 16: Kosovo KOS BQK Q2-2026 ROW transaction-matrix source gate (2026-11-21)
- Re-fetched current ledger, GCR queue, duplicate registry and immutable 63-country cohort before selection. KOS is in the fixed Q2-2026 both-leg cohort (A_NFA_T and L_NIL_T PRESENT); no dedicated prior KOS national dual-leg report found in scoped repository search. No IMF re-query/cohort rebuild.
- New official BQK route identified: External Sector Statistics → Financial Accounts Statistics → REST OF THE WORLD (S.2) → ROW Matrix — Transactions, period Q2 2026. Exact XLS locator: https://bqk-kos.org/wp-content/uploads/2024/09/ROW%20Matrix%20%E2%80%93%20Transactions.xls . BQK methodology states financial-account statistics record transaction flows by financial instrument and assets/liabilities for relations with non-residents; methodology aligned with ESA 2010/SNA 2008 and BPM6.
- Browser XLS fetch returned HTTP 403 Forbidden; no workbook bytes/sheets/rows/portfolio leg values/hash. Separate BQK monthly Financial account XLS route returned HTTP 400 unsupported Excel MIME; container download failed. These identical routes are closed absent a new supported transfer capability.
- Q2 IIP International Investment Portfolio is a stock product and is NOT_ADMITTED as a transaction-flow substitute. Do not use financial-account net totals or net-to-leg back-solving.
- Status: cohort membership PASS; official ROW transaction-matrix locator/methodology PASS; actual workbook bytes NOT_CAPTURED; portfolio leg exposure NOT_VERIFIED; Q2 national asset/liability legs NOT_CAPTURED; sign/unit/vintage NOT_ESTABLISHED; KOS PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_KOSOVO_KOS_Q2_2026_BQK_ROW_TRANSACTION_MATRIX_SOURCE_GATE_CONTINUATION168_20261121.md (commit 8bdb4ee396a68591f46fdcd56f75a365ea48c501).
- Next exact action: only retrieve the exact ROW transaction XLS through a genuinely new supported official byte-transfer/export route; inspect S.2 transactions, instrument labels, Q2 header and separate portfolio asset/liability legs. Then reuse archived IMF rows for separate-leg sign/unit/vintage comparison. No repeated failed XLS requests, no production changes; ₹0; UNKNOWN never PASS.


## Continuation 169 — Chapter 47 Part 17: The Gambia GMB CBG Q2-2026 BOP source-feasibility gate (2026-11-21)
- Re-fetched current Master Ledger, GCR Priority Queue, Historical Task Registry and immutable 63-country Q2 both-leg cohort. GMB is present with A_NFA_T_PRESENT and L_NIL_T_PRESENT; scoped repository search found no prior dedicated GMB national portfolio dual-leg report. No IMF re-query/cohort rebuild.
- Official CBG Monetary Policy Report August 2026 inspected. It confirms preliminary Q2-2026 BOP; current account deficit USD34.6m, capital account surplus USD26.2m, financial-account net inflow USD95.4m. Narrative names FDI inflows USD83.3m, other investment net inflows USD24.1m and reserve-asset net acquisition USD12.0m. Appendix Table 2 reports Q2 financial-account net -95.4; Table 5 only current account/capital account/net lending-borrowing. No portfolio investment row found in report; national Q2 portfolio asset/liability legs NOT_CAPTURED. Absence does not imply zero.
- CBG Statistics page points to its Macroeconomic Data Warehouse; linked URL redirects to an interactive app shell with generic editor/CSV-upload instructions and no visible BOP catalogue, series IDs, export payload or API. CBG quarterly-bulletin page rendering lists files through 2018 only. Historical 2017/18 portfolio-net rows are not Q2-2026 evidence.
- IMF DSBB metadata search result states CBG compiles BOP quarterly using BPM5. This confirms frequency/methodology metadata only, not BPM6 comparability or national Q2 dual legs.
- Status: fixed cohort membership PASS; official Q2 report inspected PASS; quarterly compilation metadata PASS; Q2 national portfolio asset/liability legs NOT_CAPTURED; data warehouse payload NOT_EXTRACTED; sign/unit/classification/vintage NOT_ESTABLISHED; GMB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_GAMBIA_GMB_Q2_2026_CBG_BOP_QUARTERLY_REPORT_AND_DATAWAREHOUSE_SOURCE_GATE_CONTINUATION169_20261121.md (commit ac53489c52ff5bcc4389cdb1a4969c6ecfe13023).
- Next: seek only a distinct public CBG Q2 BOP table or documented data-warehouse API/export payload with separate portfolio asset/liability transaction legs and metadata. If unavailable, close this route and advance after full preflight. No net-to-leg back-solving, no zero inference, no old-quarter substitute, no production changes; ₹0; UNKNOWN never PASS.


## Continuation 170 — Chapter 47 Part 18: Guinea GIN BCRG Q2-2026 BOP source-boundary audit (2026-11-21)
- Re-fetched current Master Ledger, GCR Priority Queue, Historical Task Registry, immutable 63-country cohort, and previous GMB Continuation 169 report. GIN is in the fixed cohort with both IMF rows present; scoped repository searches found no prior dedicated GIN Q2 national dual-leg report. GMB remains PARTIAL and its same route was not repeated. No cohort rebuild or IMF re-query.
- Official BCRG 2026 index and 22nd MPC page (22-Sep-2026 listing; meeting document download label) located. The rendered MPC page did not expose a retrievable document URL. Official BCRG BOP statistics index and Balance des paiements page located; rendered BOP page exposes title but no visible dataset, series IDs, download or API payload.
- Inspected official BCRG June-2025 Q1 monetary policy report. Its Table 11 and Appendix Table 17 show portfolio investment as a single net functional-category row only, not separate asset/liability transaction legs. Historical 2024–Q1 2025 net values are explicitly not used for Q2-2026 and do not prove 2026 detailed data lack a split.
- Current Q2-2026 national portfolio assets/liabilities NOT_CAPTURED; September 2026 MPC raw bytes/hash NOT_CAPTURED; BOP statistics API/export NOT_EXTRACTED; sign/unit/classification/vintage NOT_ESTABLISHED; comparison NOT_DONE; GIN PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_GUINEA_GIN_Q2_2026_BCRG_OFFICIAL_BOP_SOURCE_BOUNDARY_AND_REPORTING_ROUTE_CONTINUATION170_20261121.md (commit f524e985d943eb180db883adcc047567005393d4).
- Next: find the actual document URL behind the official September 2026 MPC download control or a distinct public BCRG BOP export/API. Preserve raw bytes/hash and metadata before inspecting Q2 separate portfolio legs. If no new locator exists, retain PARTIAL and advance after full preflight. No historical net-to-leg back-solving, no production changes; ₹0; UNKNOWN never PASS.


## Continuation 171 — Chapter 47 Part 19: Lao PDR LAO BOL Q2-2026 BOP dual-leg source-boundary audit (2026-11-21)
- Re-fetched Master Ledger, GCR Priority Queue, Historical Task Registry, immutable 63-country Q2 cohort and GIN Continuation 170 report. LAO exact cohort row has A_NFA_T_PRESENT and L_NIL_T_PRESENT; scoped repository search found no dedicated LAO national Q2 dual-leg report. GIN remains PARTIAL and no BCRG page retries. No IMF re-query/cohort rebuild.
- Official BOL External Sector Statistics page located: https://www.bol.gov.la/en/External_Sectors. It lists Balance of Payments, Official Reserve Assets, Exchange Rate and FDI netflow, with Download Excel/Metadata columns; indexed rendering shows no populated download link for BOP. Direct open returned HTTP 502. Annual Reports index lists 2025 report last updated 19-Aug-2026; no Q2-2026 file locator or bytes captured.
- Official BOL Annual Economic Report 2023 Table 13 demonstrates historical reporting can split Portfolio investment into net total, assets and liabilities (assets further by equity/fund shares and debt securities), in million USD. Historical values are schema-only and not Q2-2026. Official BOL historical Q4/2016 report used a net-only portfolio row, showing layout varied by vintage; current layout cannot be presumed.
- AMRO 2024 Lao PDR consultation assessment says BOL BOP is quarterly, BPM6, with 1–2 quarter publication lag. Official BOL legal PDF dated 18-Dec-2025 says BOL compiles BOP quarterly and annually, including portfolio investment among transaction types. This is methodology/compilation context, not proof Q2-2026 legs are public.
- Q2-2026 national portfolio asset/liability values NOT_CAPTURED; current Excel/metadata URL NOT_EXPOSED; raw bytes/hash NOT_CAPTURED; sign/unit/classification/vintage NOT_ESTABLISHED; comparison NOT_DONE; LAO PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_LAO_PDR_LAO_Q2_2026_BOL_OFFICIAL_BOP_DUAL_LEG_SOURCE_BOUNDARY_CONTINUATION171_20261121.md (commit ed3ca079ce3e347e64e1ee46bf57b7ba2fda98cb).
- Next: resolve actual Download Excel/Metadata URLs behind BOL External Sector Statistics via a distinct supported route; capture Q2-2026 workbook bytes/hash and inspect separate portfolio asset/liability rows, sign/unit/BPM6/vintage. If unavailable/not released, retain PARTIAL and advance after full preflight. No historical/annual/H1 substitute, net-to-leg back-solving or production changes; ₹0; UNKNOWN never PASS.


## Continuation 172 — Chapter 47 Part 20: LAO official NSDP BOP XLSX/SDMX locator discovery (2026-11-21)
- Re-fetched Master Ledger, GCR Priority Queue, Historical Task Registry, Continuation 171 LAO report and immutable Q2 cohort. LAO is in fixed cohort with both IMF legs; no cohort rebuild or IMF re-query.
- New official source discovered: Lao Statistics Bureau National Summary Data Page https://www.lsb.gov.la/lsb-en.htm . Its Balance of Payments row explicitly links Browse Data, Download in SDMX and DSBB Metadata.
- Exact BOL XLSX locator resolved from Browse Data: https://www.bol.gov.la/statistics/BOP6_Lao%20PDR.xlsx . Exact BOL SDMX XML locator resolved from Download in SDMX: https://www.bol.gov.la/statistics2/BOP6_Lao%20PDR.xml . Official IMF DSBB metadata locator: https://dsbb.imf.org/egdds/dqaf-base/country/LAO/category/BOP00 . These exact links are new discoveries and close Continuation 171's locator-identification gap.
- Both BOL downloads were followed from official NSDP page but retrieval returned HTTP 400 Timeout fetching; no bytes, headers, length, XML keys, workbook sheets, observations or SHA-256. A separate container request failed DNS resolution (no HTTP response). DSBB page opened to a general shell; country-specific extracted fields not visible. Do not infer absence/zero or claim data absent.
- Q2-2026 presence, separate portfolio asset/liability legs, sign, units, BPM6 and revision vintage remain NOT_VERIFIED / NOT_ESTABLISHED. LAO PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_LAO_PDR_LAO_Q2_2026_BOL_NSDP_SDMX_EXPORT_LOCATOR_DISCOVERY_CONTINUATION172_20261121.md (commit 0628b1ba96b4e3ab31e4530373c7bdb8f5070826).
- Next: retrieve exact XLSX or XML through a genuinely different supported byte-transfer route; record URL/time/status/content type/byte count/SHA-256; inspect Q2-2026 portfolio assets and liabilities separately, signs/units/vintage; only then reconcile archived IMF rows. Do not repeat same timed-out fetch path. No production changes, ₹0, UNKNOWN never PASS.


## Continuation 173 — Chapter 47 Part 21: LAO BOL SDMX Central / DSBB metadata cross-check (2026-11-21)
- Re-fetched Master Ledger, Priority Queue, Historical Registry, Continuation 172 and 171 before work. LAO fixed cohort and both IMF rows remain as previously established; no IMF re-query/cohort rebuild.
- Live official NSDP page https://www.lsb.gov.la/lsb-en.htm reconfirmed BOP Browse Data, Download in SDMX and DSBB Metadata links. Clicking BOL XLSX https://www.bol.gov.la/statistics/BOP6_Lao%20PDR.xlsx and XML https://www.bol.gov.la/statistics2/BOP6_Lao%20PDR.xml now returns HTTP 502 Bad Gateway (C172 recorded HTTP 400 timeout; retain both outcomes as separate attempts). No bytes/headers/length/sheets/series/observations/hash.
- DSBB URL https://dsbb.imf.org/egdds/dqaf-base/country/LAO/category/BOP00 resolves but extracted view is a generic dynamic shell with {{country.CountryName}} and no LAO-specific BOP periodicity/timeliness/methodology/revision fields. Only locator PASS.
- Public IMF SDMX Central registrations page https://sdmxcentral.imf.org/data/registrations.html inspected; find exact “LAO” returned no match. This is scoped absence in that registry page only, not proof no feed exists. No alternate registered mirror identified.
- Q2-2026 period, portfolio asset/liability legs, signs, units, BPM6 and vintage NOT_VERIFIED/NOT_ESTABLISHED; raw data/hash NOT_CAPTURED; LAO PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_LAO_PDR_LAO_Q2_2026_BOL_SDMX_CENTRAL_REGISTRY_AND_DSBB_METADATA_CROSSCHECK_CONTINUATION173_20261121.md (commit 39fd1886b182f813a3101905a2bee93bd26f61b8).
- Next: only a distinct official BOL mirror/export, public NSDP data-service endpoint, or genuinely new supported byte-transfer capability; preserve bytes/hash and inspect two Q2 portfolio legs. If unavailable, keep PARTIAL and advance after full preflight. No historical/IMF-only substitutes, production changes; ₹0; UNKNOWN never PASS.


## Continuation 174 — Chapter 47 Part 22: Sri Lanka LKA Q2-2026 CBSL/Treasury portfolio dual-leg reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Registry, LAO C173 and fixed 63-country cohort. LKA row: A_NFA_T_PRESENT and L_NIL_T_PRESENT; scoped repo search found no prior dedicated LKA national dual-leg reconciliation. No IMF re-query/cohort rebuild; LAO failed route not repeated.
- Official Ministry of Finance, Planning and Economic Development Sri Lanka, Budget Economic and Fiscal Position Report–2027, issued 12-Nov-2026, official PDF https://treasury.gov.lk/api/file/04b45c52-3ded-4621-86c7-b8c67455c9d8 , Table 7 page 102, BOP 2026, USD million, source explicitly CBSL. Separate provisional Q2-2026 Portfolio Investment Assets +26 and Liabilities -351.
- Reused archived IMF raw rows, asset file blob SHA 15449e87c9057291a1f52f2f8cd9805df55f9fb8 exact Q2 value USD +25,676,196.5415909; liability file blob SHA 15f379dc42e2760eb5f2384618e48f5ddc3177f1 exact Q2 value USD -350,932,889.850796. In USD mn: +25.6761965 rounds to +26; -350.9328899 rounds to -351. Both legs independently agree with national published rounded values. No net-to-leg back-solving.
- National values are provisional. CBSL primary statistical tables page direct access returned HTTP 403; no original CBSL workbook or Ministry PDF raw bytes/hash captured. IMF row's revision date unavailable, so exact same-vintage bridge NOT_ESTABLISHED. Classification: strong dual-leg reconciliation / provisional; final same-vintage pass pending. Aggregate remains NOT_AUTHORIZED.
- Detail report: docs/GCR_SRI_LANKA_LKA_Q2_2026_CBSL_TREASURY_BOP_PORTFOLIO_DUAL_LEG_RECONCILIATION_CONTINUATION174_20261121.md (commit 8b9f7f96657d6974a456672b65dfa2dc9180393b).
- Next: obtain underlying CBSL Table 2.10 BPM6 quarterly export + metadata and SHA-256; establish IMF observation revision date vs 12-Nov-2026 national vintage. Upgrade only if bridge is confirmed. No production changes, ₹0; UNKNOWN never PASS.


## Continuation 175 — Chapter 47 Part 23: LKA CBSL Table 2.10 release-vintage / raw-export access gate (2026-11-21)
- Preflight re-fetched Master Ledger, GCR Priority Queue, Historical Registry, C174 and fixed cohort. LKA remains in immutable 63-country Q2-2026 cohort; no IMF re-query/cohort rebuild; no repeat Treasury Table 7 extraction.
- Official CBSL External Sector landing page identifies “Balance of Payments (BPM6 Basis) - Quarterly (2012 1Q to Latest)”. Direct page open HTTP 403. Official source: https://www.cbsl.gov.lk/en/statistics/statistical-tables/external-sector.
- Distinct exact versioned CBSL Table 2.10 XLSX locator found via secondary source catalogue: https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/statistics/sheets/table2.10_20260930_e.xlsx ; filename date 2026-09-30; reported Last-Modified Wed, 30 Sep 2026 15:06:48 GMT; third-party-reported SHA-256 2d6e3ebd5c4305028a3693d9e1c25a0c64c606616f0b24cf334695e1ad3d62f6. Exact workbook sheet described as “BPM6-Financial AC - Quarterly”, through 2026Q2, with separate quarterly asset/liability column pairs. This SHA is NOT independently verified; no bytes or hash captured.
- Direct web open of exact XLSX HTTP 403; container download failed. No bytes, headers, length, sheet inspection or local SHA. Do not mark raw file PASS.
- CBSL-authored article states full BOP including financial account generally published quarterly with 3-month lag, compiled under BPM6, and monthly data revisions occur with regular quarterly BOP releases; full two-year revision with annual publication. Source article: https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/statistics/otherpub/information_series_note_20250310_a_key_milestone_in_external_sector_statistics_current_account_statistics_on_a_monthly_e.pdf . Exact Q2 observation revision vintage remains unavailable.
- The reported 30-Sep-2026 workbook marker and Treasury report issue date 12-Nov-2026 are different markers; no evidence yet that they are the same revision snapshot. LKA remains STRONG DUAL-LEG RECONCILIATION / PROVISIONAL, NOT FINAL SAME-VINTAGE PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_SRI_LANKA_LKA_Q2_2026_CBSL_TABLE210_RELEASE_VINTAGE_AND_RAW_EXPORT_ACCESS_CONTINUATION175_20261121.md (commit 47e35b88c497177e593a8b587ac2371debbd42a9).
- Next: obtain official XLSX via a genuinely distinct supported byte-transfer route; verify reported SHA-256 against bytes; inspect Q2 asset/liability cells; identify exact revision/vintage identifier. If no new route, close this route and advance after preflight. No production changes, ₹0; UNKNOWN never PASS.


## Continuation 176 — Chapter 47 Part 24: LKA Table 2.10 series cross-check and revision-risk gate (2026-11-21)
- Preflight re-fetched Master Ledger, Priority Queue, Historical Registry, C175, C174 and fixed cohort. No cohort rebuild/IMF re-query; no repeat of blocked direct CBSL XLSX route.
- Secondary Macro Lab pages explicitly identify CBSL as source, BPM6 quarterly Table 2.10, and 30-Sep-2026 release: Portfolio Investment Assets Q2 +25.68 USD mn; Liabilities Q2 -350.9 USD mn; liabilities equity/fund shares -38.90; liabilities debt securities -312.0; assets debt securities +25.68. Liabilities components sum to -350.90 at displayed precision. These are secondary corroboration only; Macro Lab states it is independent and not affiliated with CBSL/government.
- Pages expose CSV/JSON affordances; clicking JSON resolved back to HTML, so no raw machine-readable export bytes/hash. Secondary source also reports 2021 Table 2.10 vs older BOP mirror discrepancies: Q1 -742.213 vs -92.73 (diff -649.483); Q2 2.025 vs 3.24 (diff -1.215); Q3 -794.206 vs -1,156.54 (diff +362.334), attributed by catalogue to CBSL revision year. This is secondary QA evidence, not official revision log. Older mirror is rejected as substitute.
- C174 national Treasury values remain provisional +26/-351 USD mn; C175 same-vintage bridge still NOT_ESTABLISHED. Primary CBSL workbook bytes/hash NOT_CAPTURED; LKA remains strong dual-leg reconciliation / provisional, not final PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_SRI_LANKA_LKA_Q2_2026_TABLE210_SERIES_CROSSCHECK_AND_REVISION_RISK_CONTINUATION176_20261121.md (commit 1df18af6c399d01d92962180bf1502fc8fe4e24b).
- Next: seek genuinely different official CBSL/SDDS raw export and exact release-vintage metadata; if none, close LKA retrieval as PARTIAL and advance after preflight. No production changes, ₹0; UNKNOWN never PASS.


## Continuation 177 — Chapter 47 Part 25: LKA official SDDS alternate BOP workbook route (2026-11-21)
- Re-fetched Master Ledger, Priority Queue, Historical Registry, C174–C176 and fixed cohort before work. LKA remains cohort member; no IMF re-query/cohort rebuild. Prior Table 2.10 XLSX and Macro Lab HTML routes not repeated.
- CBSL official SDDS/NSDP page https://www.cbsl.gov.lk/en/node/1809 was reopened. It explicitly says “Last Updated On: 11th November 2017”; its BOP rows display Q2/17 observations. The BOP “More Data” link 191 resolves to distinct official file https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/statistics/sdds/BOP.xlsx.
- The click returned HTTP 400 unsupported content-type for XLSX; container download failed. No bytes, headers, workbook sheets, Q2-2026 rows or SHA-256. The separate erd.cbsl.gov.lk SDDS portal click timed out HTTP 400.
- Important: BOP.xlsx is a valid official alternate locator, but the linked NSDP page is stale 2017; no evidence the workbook contains Q2-2026. Route discovery PASS only; currentness/data NOT_VERIFIED. LKA remains strong provisional reconciliation, not final PASS; aggregate NOT_AUTHORIZED.
- Detail report: docs/GCR_SRI_LANKA_LKA_Q2_2026_SDDS_BOP_OFFICIAL_ALTERNATE_WORKBOOK_ROUTE_CONTINUATION177_20261121.md (commit 392722448bcea6ed8697efad140dc8b986508b9e).
- Next: inspect workbook only if a genuinely new supported byte-transfer route becomes available; otherwise close stale legacy route and advance to next fixed-cohort member after full preflight. No production changes, ₹0; UNKNOWN never PASS.


## Continuation 178 — Lesotho (LSO) CBL BPM6 portfolio source boundary (2026-11-21)
- LSO is in the immutable 63-country 2026-Q2 dual-leg cohort; no dedicated LSO national portfolio dual-leg report found in scoped repository search. No cohort rebuild/IMF re-query.
- Official CBL Statistical Research Portal BOP6 catalogue lists `BPI_BPM6_XDC` Portfolio investment in Million Maloti as a single aggregate series; no separate portfolio assets/liabilities series or equity/debt children are exposed in that category.
- CBL Quarterly Economic Review September-2025 Table 19 reports Portfolio Investments net only and ends Q3-2025. It is not Q2-2026 evidence.
- Net-only BPI and government-finance foreign asset/liability balance-sheet series rejected as dual-leg substitutes. No back-solving or unsupported conversion.
- LSO PARTIAL / NOT PASS; national Q2-2026 dual legs NOT_CAPTURED; aggregate NOT_AUTHORIZED.
- Detail report: `docs/GCR_LESOTHO_LSO_Q2_2026_CBL_BPM6_PORTAL_PORTFOLIO_DUAL_LEG_SOURCE_BOUNDARY_CONTINUATION178_20261121.md` (commit `683d34767c3a8ec8b75b470ca8c704469582d418`).
- Next: only reopen LSO on a genuinely new official detailed Q2 dual-leg route; otherwise select next cohort member after full duplicate-prevention preflight.


## Continuation 179 — Mongolia (MNG) NSO PxWeb quarterly BOP source/API gate (2026-11-21)
- MNG fixed-cohort membership PASS; no dedicated prior MNG Q2-2026 national dual-leg report found. No cohort rebuild or IMF re-query.
- Official NSO quarterly BOP PxWeb table `DT_NSO_0100_001V10_quarter` located; source metadata = Bank of Mongolia, unit million USD, frequency quarterly, period includes `2026-2`; 69 indicator values.
- The web-readable page did not expose indicator labels or observations. Documented PxWeb API base found in public client references, but actual API metadata retrieval was inaccessible (web layer) and DNS failed in container. No raw API response/hash, no separate portfolio legs.
- MNG PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Do not use net-only/annual/H1/IIP substitutes.
- Detail: `docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_BOP_QUARTERLY_SOURCE_AND_API_GATE_CONTINUATION179_20261121.md` (commit `6b01b968365b9f2b8e636518f8458079e2ab090b`).
- Next: obtain official PxWeb codebook and exact JSON-stat2 data query through a supported API/export path; otherwise request official export attachment and move to next eligible cohort member.


## Continuation 180 — Montenegro (MNE) CBCG / NSDP SDMX source boundary (2026-11-21)
- MNE selected after current continuity preflight and no dedicated prior country dual-leg report in scoped repository search. MNG C179 inaccessible PxWeb API route not repeated.
- Official CBCG BOP page: BPM6 2010–2026, quarterly EUR, financial account displayed as net acquisition of assets / net incurrence of liabilities; page updated 19-Nov-2026.
- Official CBCG ZIP archive locator found but download blocked HTTP 400 application/zip; no bytes/hash.
- Official MONSTAT NSDP BOP Browse Data endpoint on legacy CBCG domain timed out; SDMX download resolves to official DSBB XML `https://dsbb.imf.org/xml/MNE/BOP6_Montenegro.xml`, but XML retrieval blocked HTTP 400 text/xml. These are locator-only, not content validation.
- Official Q2-2026 release date 19-Aug-2026. MONSTAT metadata confirms quarterly BPM6 BOP and portfolio investment coverage; metadata unit EUR thousands.
- No Q2-2026 separate portfolio legs captured; MNE PARTIAL / NOT PASS; exact cohort-row membership not re-extracted; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BOP6_NSDP_SDMX_SOURCE_BOUNDARY_CONTINUATION180_20261121.md` (commit `04fc8bbbf529eed183eaa9453496de2df12bc3f0`).
- Next: new supported transfer for ZIP/XML + exact MNE cohort-row check; no retry of same blocked routes.


## Continuation 181 — Poland (POL) NBP USD publication gate closure (2026-11-21)
- Current NBP public BOP PDF remains PLN-million; no current Q2-2026 official USD portfolio assets/liabilities table surfaced in the bounded public publication search. NBP Web API documentation concerns currency quotations and does not supply transaction-level weights.
- Prior national PLN legs and transaction-date FX principle are retained; no guessed conversion or quarter-end FX.
- POL PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_POLAND_POL_Q2_2026_NBP_USD_DUAL_LEG_PUBLICATION_SEARCH_CLOSURE_CONTINUATION181_20261121.md (commit 5ab4cf466d2caab451674faa0d65666426ae5084).
- Next: next unexhausted fixed-cohort country after repository/registry duplicate-prevention preflight.


## Continuation 182 — MNE Montenegro CBCG Bulletin 9/2026 export locator (2026-11-21)
- Exact fixed-cohort row verified against immutable cohort SHA-256 31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8: MNE has both IMF panel legs present, national validation pending, aggregate NOT_AUTHORIZED.
- Distinct official CBCG Bulletin 9/2026 PDF route identified; BOP section points to Tables 5.1–5.4 download tables. Quarterly EUR BPM6 methodology, FX treatment and preliminary/revision warning verified.
- The PDF contains no Q2-2026 portfolio asset/liability values; table export payload not retrieved. MNE PARTIAL / NOT PASS.
- Detail: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_9_2026_TABLE_EXPORT_LOCATOR_CONTINUATION182_20261121.md (commit 6ec0f976e2a5fdb26c704b0991b5cd0e5f3fa888).
- Next: resolve the linked official Tables 5.1–5.4 export, or move on without repeating blocked C180 transfer paths.


## Continuation 183 — MNE PDF table-export annotation access boundary (2026-11-21)
- Reopened official CBCG Bulletin 9/2026 PDF and confirmed the BOP Tables 5.1–5.4 download affordance, quarterly EUR/BPM6 methodology, FX methodology, and preliminary/revision caveat.
- Available PDF extraction exposed the affordance text but not the annotation target URL; direct PDF byte download failed. No table bytes, MIME, timestamp, hash, or Q2 portfolio legs were captured. This is an access boundary, not evidence of data absence.
- MNE remains PARTIAL / NOT PASS; fixed cohort and IMF archive unchanged; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_PDF_ANNOTATION_ACCESS_AUDIT_CONTINUATION183_20261121.md` (commit 54e8d2efe633049b7aef672ff84339d8ee18a741).
- Next: do not repeat the same PDF extraction/download route. Select the next eligible fixed-cohort country only after complete historical/queue preflight; reopen MNE only on a genuinely new official export locator or supported annotation-download capability.


## Continuation 184 — North Macedonia (MKD) Q2-2026 official source-boundary audit (2026-11-21)
- Fresh continuity preflight and duplicate check completed; MKD had no prior dedicated national-validation report in the repository inventory. Exact MKD row confirmed in the immutable 63-country cohort; both IMF Q2 legs present; no cohort rebuild or IMF re-query.
- Official NBRNM PxWeb quarterly financial-account table located (matrix ES-001; source NBRNM; created 23-Sep-2026; units million EUR/USD; 210 item values; 114 quarters). Full codebook and selected observation payload were not exposed by the available page rendering; raw API/export bytes/hash not captured.
- Official SSO Bulletin 10/2026 reports Q2-2026 portfolio investment net +USD227.7m only. Its +USD144.9m net acquisition of financial assets and +USD431.0m net incurrence of liabilities are financial-account-wide totals, not portfolio-specific legs. 2025/2026 data are marked provisional.
- NBRNM methodology and revision PDFs linked from PxWeb returned 403 via the available retrieval path. MKD remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_NORTH_MACEDONIA_MKD_Q2_2026_NBRNM_PXWEB_AND_SSO_PORTFOLIO_SOURCE_BOUNDARY_CONTINUATION184_20261121.md` (commit 049aa09b4dd0df397364cd16fc76f5160eefd00c).
- Next: retrieve NBRNM full table metadata/codebook and Q2-2026 portfolio asset/liability observations through a supported official export/API path; preserve bytes, MIME, UTC timestamp, hash and vintage. If unavailable, retain PARTIAL and move to next eligible cohort member after full preflight.


## Continuation 185 — Indonesia (IDN) BI BPM5-to-IMF BPM6 sign crosswalk (2026-11-21)
- Selected the open actionable dependency in the existing IDN report after fresh Master Ledger / Priority Queue / Historical Registry / cohort / exact-key receipt preflight. No later IDN follow-up report was found. Reused archived IMF exact-key rows; no IMF re-query or cohort rebuild.
- Bank Indonesia's official BOP metadata explicitly says data are compiled using BPM6 concepts but published financial-account asset/liability sides remain presented under BPM5 as net inflow/outflow (positive inflow/credit, negative outflow/debit). IMF BPM6 Compilation Guide Table 8.10 supplies the exact sign conversion: BPM5 asset increases negative vs BPM6 asset increases positive; liability increases positive in both.
- Therefore reverse BI's asset sign only and retain BI's liability sign. Mapped BI assets +1,488 USDm vs IMF +1,487.605237 (absolute residual 0.394763); liabilities +11,440 vs IMF +11,440.221642 (residual 0.221642). Both within ±0.5 USDm BI whole-million rounding. No net-to-leg back-solving.
- Sign bridge and both numeric checks PASS. BI Q2 2026 is explicitly **Very Temporary**; same-vintage/revision identity remains NOT_ESTABLISHED. IDN overall PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_INDONESIA_IDN_Q2_2026_BI_BPM5_TO_IMF_BPM6_SIGN_CROSSWALK_CONTINUATION185_20261121.md` (commit d7c62b821f7b7cb439c46cbc691eb674924b7099).
- Next: inspect subsequent official BI SEKI V.7 Q2-2026 vintages/revision markers and establish same-vintage match; retain overall PARTIAL until evidenced.


## Continuation 186 — Indonesia (IDN) latest BI Q2 revision vs archived IMF vintage (2026-11-21)
- Selected the exact open C185 next action after fresh Ledger/Priority Queue/Registry/C185/IDN prior-report/IMF receipt preflight. No duplicate BI Table V.7 extraction, IMF re-query or cohort rebuild.
- New official BI Q3-2026 BOP report, published 20-Nov-2026, provides Table 7 (PDF p.37): Q2-2026 provisional portfolio assets -1,466 USDm, liabilities +11,399 USDm, total +9,934. Box 1 (PDF p.28) explicitly states Q1–Q2 2026 portfolio-investment data were updated due to updated LLD and ULN data. This supersedes the older 21-Aug Q2** values -1,488 / +11,440 / +9,953.
- Retained official BI BPM5→IMF BPM6 sign mapping: reverse asset sign only; retain liability sign. Reused archived IMF snapshot retrieved 19-Nov: A_NFA_T +1,487.605237 USDm; L_NIL_T +11,440.221642 USDm. Residuals against latest BI mapped values: asset +21.605237; liability +41.221642 USDm, both > ±0.5 rounding.
- Current sign mapping PASS; latest national revision evidence PASS; numeric match to archived IMF snapshot FAIL/REVIEW; exact same-vintage bridge NOT_ESTABLISHED; IDN PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_INDONESIA_IDN_Q2_2026_BI_NOV2026_REVISION_VINTAGE_RECHECK_CONTINUATION186_20261121.md` (commit 51ba355709893c89a718d0eb94d87c98ad22e277).
- Next: inspect only a later IMF snapshot already in the archive with explicit retrieval/revision metadata. If none exists, do not re-query IMF; retain mismatch and advance to next eligible cohort country after preflight.


## Continuation 187 — India (IND) Q1-2026 RBI published-value persistence (2026-11-21)
- Selected exact open Continuation 41 item after fresh preflight of Ledger, Queue, Registry, India prior reports and existing IMF exact rows. No new IMF request/cohort rebuild.
- Official RBI Table 43/42 pages dated 22-Jun, 22-Jul and 25-Aug 2026 show Q1-2026 portfolio investment in India net -12,121 USDm (July/August), portfolio investment by India net +74 USDm, total net -12,047 USDm; same Q1 values persisted across the inspected releases. October Table42 captured in prior work is Q2-only, not a newer Q1 release.
- Existing IMF Q1 values: A_NFA_T -74.050352868 USDm; L_NIL_T -13,633.508347332 USDm. Asset comparison remains PASS (+0.050353 residual); liability remains REVIEW (-1,512.508347 residual); combined net REVIEW (-1,512.457994). RBI published-value revision does not explain discrepancy on evidence inspected; underlying cause/vintage NOT_ESTABLISHED.
- India remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: `docs/GCR_INDIA_IND_Q1_2026_RBI_TABLE42_RELEASE_PERSISTENCE_AUDIT_CONTINUATION187_20261121.md` (commit c4f73d755090a71c0312f9f82ac7afecd7b226ab).
- Next: genuinely distinct official RBI Q1 revision-history/transaction-level data or already archived IMF vintage metadata; otherwise retain REVIEW and advance. Do not repeat known releases or issue new IMF GET.


## Continuation 188 — LKA CBSL official page freshness gate (2026-11-21)
- Reused LKA C174–C177 and fixed cohort; no IMF re-query/cohort rebuild. Treasury Table 7 Q2 assets +26 and liabilities -351 USDm remain provisional and numerically corroborated at published rounding.
- New CBSL official search-indexed External Sector page metadata: page content updated 01-Oct-2026 11:30; describes BPM6 quarterly BOP 2012Q1–Latest. Direct page open 403; no current workbook/export URL, raw bytes/hash, or statistical revision identifier exposed.
- This is page freshness only, not data vintage. It does not bridge C175's 30-Sep-2026 workbook filename marker to the 12-Nov-2026 Treasury report. LKA remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- C188 detail: `docs/GCR_SRI_LANKA_LKA_Q2_2026_CBSL_EXTERNAL_SECTOR_PAGE_FRESHNESS_AND_EXPORT_GATE_CONTINUATION188_20261121.md` (commit 2971a494803edc77b51290e607c8aa2af763a44b).
- Close repeat C175–C177 route attempts. Reopen only on distinct official export/API locator or actual current Table 2.10 revision identifier.


## Continuation 189 — GIN BCRG official MPC download-affordance boundary (2026-11-21)
- Selected GIN after C188 and fresh preflight of Ledger/Queue/Registry/C170/C188/fixed cohort. No IMF re-query or cohort rebuild.
- Official 22nd MPC page directly opens and shows “Télécharger”, but the extracted page link inventory exposes no attachment href/document URL. No URL guessed; no bytes/hash or Q2 portfolio observations captured.
- GIN remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: `docs/GCR_GUINEA_GIN_Q2_2026_BCRG_MPC_DOWNLOAD_AFFORDANCE_AND_LINK_TARGET_ACCESS_GATE_CONTINUATION189_20261121.md` (commit 9bebc3da4f89d745c4599d0d0e4da39339c0f7ab).
- Reopen only on a distinct official BCRG attachment/API export target; do not repeat static page inspection.


## Continuation 190 — MNG NSO PxWeb API metadata-route recheck (2026-11-21)
- Selected MNG's open C179 dependency after fresh preflight of Ledger/Queue/Registry/C189/MNG report/fixed cohort.
- Official table metadata confirms quarterly BOP flow scope, Bank of Mongolia source, million USD, and Q2-2026 period example. Direct PxWeb v1 metadata URL tested but retrieval surface returned “URL not accessible”; no HTTP response/body/bytes/hash or indicator labels captured.
- MNG remains PARTIAL / NOT PASS; national portfolio A/L NOT_CAPTURED; aggregate NOT_AUTHORIZED. Detail: `docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_API_METADATA_ROUTE_RECHECK_CONTINUATION190_20261121.md` (commit b34c392e7cac13b24e260ee2bd5e3011004a5e13).
- Do not repeat the same API URL through the same retrieval surface. Reopen only on a genuinely different official export/attachment capability.


## Continuation 191 — MNG corrected PxWeb metadata endpoint and page update check (2026-11-21)
- C190 endpoint audit found its metadata URL omitted the table filename suffix `.px`; corrected the endpoint using the public PxWeb client construction. The corrected URL was tested but remains inaccessible through the current retrieval bridge; no raw JSON/HTTP response captured.
- Official NSO table now displays update marker 09-Nov-2026 and Q2-2026 among periods; quarterly, million USD, Bank of Mongolia source. Page metadata only; not observation vintage. Indicator codebook and separate portfolio legs still NOT_CAPTURED.
- MNG PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: `docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_CORRECTED_METADATA_ENDPOINT_AND_ACCESS_GATE_CONTINUATION191_20261121.md` (commit 3dddaefe0093bd366a7c755e5407a088f498517e).
- Do not retry same blocked API surface; reopen only with a distinct supported official export/attachment capability.


## Continuation 192 — ALB Q2 release calendar vs legacy Main-data ceiling (2026-11-21)
- Official Bank of Albania calendar confirms Q2-2026 BOP release date 10-Sep-2026; official time-series landing page shows the same page update marker.
- Click-through legacy quarterly table has EURm and C.2.A/C.2.L taxonomy but its displayed methodology cites the 11-Sep-2017 publication/revision and exposes no Q2-2026 observation cells or export bytes. Same route family as C140/C141; closed for repeat.
- ALB remains PARTIAL / NOT PASS; Q2-specific export and values NOT_CAPTURED; aggregate NOT_AUTHORIZED. Detail: `docs/GCR_ALBANIA_ALB_Q2_2026_BOA_Q2_RELEASE_CALENDAR_VS_LEGACY_TABLE_CEILING_CONTINUATION192_20261121.md` (commit 46725db533106245fa306ad2387720b59a9392f9).
- Reopen only on distinct Q2-specific official export/API/workbook locator; otherwise advance to next eligible fixed-cohort member.


## Continuation 193 — IDN archived IMF vintage inventory closure (2026-11-21)
- Current repository tree and IMF exact-sample/coverage manifests were inspected after re-fetching Ledger, Queue, Registry and IDN C185/C186 reports. Only the 19-Nov-2026 exact-key IMF transport snapshot is archived for IDN; no later snapshot or observation-level revision metadata found.
- The coverage QA manifest explicitly describes a current retrieval snapshot with no point-in-time historical vintages. BI's 20-Nov revised Q2 legs remain discrepant against the 19-Nov IMF snapshot by +21.605237 USDm assets and +41.221642 USDm liabilities; same-vintage NOT_ESTABLISHED.
- C186 archive-follow-up branch closed NOT_AVAILABLE. IDN remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. No new IMF GET, BI extraction or cohort rebuild.
- Detail: docs/GCR_INDONESIA_IDN_Q2_2026_IMF_ARCHIVED_VINTAGE_INVENTORY_AND_MATCH_GATE_CONTINUATION193_20261121.md (commit d1319128935b78064c01edc66e0458759de19ca7).
- Next: choose the next eligible fixed-cohort country only after full history and route-fingerprint preflight.


## Continuation 194 — CHN SAFE detailed time-series workbook locator (2026-11-21)
- After C193, CHN's open prior-report next action was selected: inspect the official SAFE detailed BOP time-series attachment, not IIP stocks. Ledger/Queue/Registry and CHN report were re-fetched; cohort and IMF receipt reused.
- SAFE time-series page exposes exact linked XLSX target `https://www.safe.gov.cn/en/file/file/20260929/20c1e5e45d704a77b302ba234211a75b.xlsx`. Official locator recovered; web surface rejected XLSX MIME and direct container download failed. No raw bytes/hash/workbook cells.
- CHN remains PARTIAL / NOT PASS; asset sign unresolved; aggregate NOT_AUTHORIZED. No IMF GET/cohort rebuild.
- Detail: `docs/GCR_CHINA_CHN_Q2_2026_SAFE_OFFICIAL_TIMESERIES_WORKBOOK_LOCATOR_AND_RAW_ACCESS_GATE_CONTINUATION194_20261121.md` (commit 265712fed07a20bed233e29c9ab77cdd7ea742ea).
- Next: retrieve this exact official workbook via supported browser/file workflow; otherwise wait for a distinct official machine-readable export. Do not repeat identical unsupported fetch.


## C194 correction — CHN duplicate route; restore COL next action (2026-11-21)
- C194's SAFE English XLSX URL was not a new route. C135 already established English and Chinese links resolve to the same XLSX and ordered no same-endpoint retries; C136 explicitly prohibited retrying either known XLSX URL through the same unsupported retrieval paths.
- Retract C194's “newly recovered locator” characterization. Mark C194 DUPLICATE / NO PROGRESS. CHN remains PARTIAL / NOT PASS; do not repeat either known XLSX route on the same access surfaces.
- Restore C136's next actionable item: COL — retrieve the already identified separate BanRep/SUAMECA quarterly portfolio asset and liability transaction series through a genuinely different supported route. Recheck current COL reports and route fingerprints first; do not repeat same 502/timeout catalogue route. No IMF GET/cohort rebuild.
- All future selections must pass full Ledger/Queue/Registry + prior report + URL/API/file fingerprint preflight; skip PASS and exhausted routes before selecting the highest-value unfinished task.


## Continuation 195 — MKD NBRNM PxWeb API metadata route boundary (2026-11-21)
- Re-fetched Ledger/Queue/Registry and full MKD history; C184 was the only dedicated MKD report. Selected its open official ES-001 codebook/dual-leg extraction dependency; reused fixed cohort and archived IMF panel.
- Tested a distinct PxWeb v1 metadata API path constructed from the exact official `.px` table URL. Retrieval surface returned inaccessible; no JSON/body/headers/bytes/hash. Do not repeat same route/surface.
- MKD remains PARTIAL / NOT PASS; separate portfolio A/L cells and vintage bridge NOT_CAPTURED; aggregate NOT_AUTHORIZED. No IMF GET/cohort rebuild.
- Detail: `docs/GCR_NORTH_MACEDONIA_MKD_Q2_2026_NBRNM_PXWEB_API_METADATA_ROUTE_ACCESS_GATE_CONTINUATION195_20261121.md` (commit c85f91b43b4fae8941613b1f29b42e7ac20b7b5d).
- Next: select next eligible fixed-cohort member after full prior-report and route-fingerprint preflight.


## Continuation 196 — Peru PER BCRP current-catalogue scope refresh (2026-11-21)
- Fresh official BCRP quarterly catalogue (inspected 21-Nov; rows last updated 20-Nov) reconfirms PN39278BQ private-sector portfolio assets and PN39285BQ private-sector portfolio liabilities through T3-2026. Public-sector list includes PN39402FQ aggregate assets, PN39403FQ aggregate liabilities and PN39404FQ portfolio liabilities, but no public-sector portfolio-specific asset series in the displayed 25-series group.
- No API retry: prior exact route is inaccessible through current retrieval bridge. No Q2 observations/raw bytes/hash captured. Do not add aggregate public assets to private portfolio assets or treat IIP stocks/net totals as substitutes.
- PER remains PARTIAL / NOT PASS; full national asset scope NOT_ESTABLISHED; aggregate NOT_AUTHORIZED. Detail: docs/GCR_PERU_PER_Q2_2026_BCRP_CATALOGUE_REFRESH_AND_PUBLIC_ASSET_SCOPE_GATE_CONTINUATION196_20261121.md.
- Reopen only on a distinct official public-sector portfolio-asset transaction series or explicit full-economy scope statement; otherwise advance after full history/route preflight.


## Continuation 197 — ROU BNR Interactive Database route discovery (2026-11-21)
- C95/C96 and full route history rechecked; same ECB SDW API endpoints remain closed and were not retried. New distinct official route: BNR Interactive Database https://www.bnr.ro/en/2550-interactive-database. IMF DSBB metadata confirms detailed BOP data are disseminated through Statistics → Interactive Database and Statistics → Data Sets.
- The BNR landing page is a JS shell in this text retrieval; no table locator, Q2 portfolio A/L observations, export bytes, receipt or SHA-256 captured. Route-discovery PASS only; ROU remains PARTIAL / NOT PASS; external-custodian portfolio coverage caveat remains.
- Detail: docs/GCR_ROMANIA_ROU_Q2_2026_BNR_INTERACTIVE_DATABASE_OFFICIAL_ROUTE_DISCOVERY_CONTINUATION197_20261121.md. Next: use JS-capable interactive browser to export exact Q2 separate portfolio A/L rows and preserve native bytes/metadata/hash; if unavailable, advance without retrying ECB endpoints.


## Continuation 198 — Interactive portal execution-mode gate (2026-11-21)
- C197 ROU BNR Interactive Database remains a valid official locator but is not executable in the current session: BNR page is a JS shell and no JS-capable browser / Computer Use action is exposed. No query/export/bytes; ROU PARTIAL / NOT PASS.
- Cross-check: NBG NSDP shows BOP “Download in SDMX” label without an exposed BOP href/target; Statistics Data page is a JS search shell. CBBH C156 and BNM C86 also have documented UI export controls but no executed workboards.
- Process improvement PASS: new Execution-Mode Gate requires route classification (static/API/UI) before selection. Select UI routes only when a JS-capable browser is actually available; otherwise mark NOT_EXECUTED — UI CAPABILITY UNAVAILABLE and advance to a retrievable static official route. Never count page-shell inspection as export/data PASS.
- Detail: `docs/GCR_INTERACTIVE_OFFICIAL_PORTAL_EXECUTION_CAPABILITY_GATE_CONTINUATION198_20261121.md`. No country validation progress; ROU/GEO/BIH/MDA remain PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. No IMF re-query/cohort rebuild; all protected invariants unchanged.


## Continuation 199 — Armenia ARM current CBA Financial Account export route (2026-11-21)
- Reused fixed 63-country cohort and archived ARM IMF rows; no IMF request/cohort rebuild. Full C143 reviewed; its legacy XLS URL remains closed and was not retried.
- Distinct current official route: CBA Financial Account page https://www.cba.am/en/statistics/financial-account/275 exposes XLSX/XML/JSON export controls. Exact export-all target https://www.cba.am/en/statistics/financial-account/275/export-all/ timed out once; no body/bytes/hash or Q2 portfolio series captured.
- CBA metadata: BPM6, USD millions, quarterly/annual BOP, annual revision practice. Armstat NSDP's Q2 financial-account aggregate omits portfolio flow line; not zero. IIP portfolio positions excluded as stocks.
- ARM remains PARTIAL / NOT PASS; no numeric validation or aggregate admission. Detail: docs/GCR_ARMENIA_ARM_Q2_2026_CBA_CURRENT_FINANCIAL_ACCOUNT_EXPORT_ROUTE_GATE_CONTINUATION199_20261121.md. No repeat of either C143 legacy XLS or C199 same-surface export timeout. Next: move to another eligible fixed-cohort member with a retrievable static official source under C198 Execution-Mode Gate.


## Continuation 200 — 63-country national validation master matrix
- Matrix report: `docs/GCR_63_COUNTRY_Q2_2026_NATIONAL_VALIDATION_MASTER_MATRIX_CONTINUATION200_20261121.md`.
- CSV: `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`.
- Fixed cohort SHA-1 `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`; exactly 63 rows. All 63 have IMF A_NFA_T and L_NIL_T entries present; national validation is a separate gate.
- Snapshot stage counts: SOURCE_FOUND 20; DATA_CAPTURED 23; BLOCKED 19; NOT_STARTED 1; FULL_PASS 0. Therefore 63/63 remain outside full national validation; aggregate NOT_AUTHORIZED.
- Asset gate: PASS 15 / REVIEW 7 / NOT_CAPTURED 41. Liability gate: PASS 15 / REVIEW 8 / NOT_CAPTURED 40. Vintage: PENDING 23 / UNKNOWN 40.
- This is a first consolidated inventory, not a complete re-audit of every historical report. Continue from latest country-specific report; do not repeat PASS work or closed routes. Update a country only with new primary evidence and read-back verification.


## Continuation 200 — 63-country Q2-2026 master status matrix (2026-11-21)
- Added `docs/GCR_2026Q2_63_COUNTRY_MASTER_STATUS_MATRIX_CONTINUATION200_20261121.md` and machine-readable companion `docs/evidence/gcr_2026q2_country_master_status_matrix.csv`.
- Immutable cohort input reused unchanged: `docs/evidence/imf_bop_emde_20261119/coverage_qa/2026Q2_both_legs_candidate_cohort.csv`, blob SHA `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`; 63 rows, both IMF Q2 legs present for each. No cohort rebuild or IMF re-query.
- Bounded inventory snapshot: SOURCE_FOUND or later 58/63; DATA_CAPTURED 12; ASSET_PASS 6; LIABILITY_PASS 6; VINTAGE_PASS 0; FULL_PASS 0; BLOCKED 24; NOT_STARTED 4. All aggregate_admission remain NOT_AUTHORIZED.
- Important limitation: matrix is a first conservative inventory, not exhaustive 63-country report-history re-audit. NOT_STARTED means no evidence surfaced in bounded inventory, not proof of no prior work. The per-country notes and gates are explicit in the matrix; statuses must be refined only after exact report inspection.
- Next: complete exhaustive 63-country report-history audit, then reconcile leg-specific and vintage statuses. Never promote a country to FULL_PASS without both separate national legs, scope/sign/scale, same-vintage and provenance gates.


## Continuation 201 — 63-country Q2-2026 national validation matrix reconciled (2026-11-21)
- Immutable cohort CSV SHA-1: `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`; exactly 63 unique members.
- Matrix CSV: `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`; explicit YES/NO flags added for NOT_STARTED, SOURCE_FOUND, DATA_CAPTURED, ASSET_PASS, LIABILITY_PASS, VINTAGE_PASS, FULL_PASS and BLOCKED.
- Exact cohort-to-matrix reconciliation: 63/63; missing 0; extra 0; duplicate 0.
- Current stages: NOT_STARTED 1; SOURCE_FOUND 20; DATA_CAPTURED 23; BLOCKED 19. Therefore 40 countries remain below DATA_CAPTURED (20+19+1); 23 have captured national values, not necessarily accepted.
- Independent gates: ASSET_PASS 15; LIABILITY_PASS 15; VINTAGE_PASS 0; FULL_PASS 0. These gate counts overlap; do not sum them.
- No country has FULL_PASS; aggregate remains NOT_AUTHORIZED. Matrix is a status inventory, not a complete line-by-line re-audit of every historical report; latest country continuations control promotions.
- Detail: `docs/GCR_63_COUNTRY_Q2_2026_NATIONAL_VALIDATION_MASTER_MATRIX_RECONCILIATION_CONTINUATION201_20261121.md`.
- CSV update commit: `f596dc889642e3a9262f2fd7b7dc9b02a6a57a0a`; CSV blob SHA-1: `45e466c72c034d460dfccf57474b07bfb6d12ea9`.
- Preserve immutable cohort, no IMF re-query/rebuild, no unsupported inference, ₹0, and all V11.3 production invariants.


## GCR Continuation 200 — country master matrix baseline (2026-11-21)
- Matrix `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`: 63/63 fixed cohort rows matched; 0 key/period/leg mismatches.
- Overall stages: SOURCE_FOUND 20; DATA_CAPTURED 23; BLOCKED 19; NOT_STARTED 1; FULL_PASS 0.
- Continue one country at a time. Resolve captured-but-REVIEW/PENDING gates and prioritize executable official sources among SOURCE_FOUND. Do not retry BLOCKED routes without genuinely new official route or supported retrieval capability.
- Check underlying country reports and raw evidence before status promotion. Matrix is a baseline, not a substitute for source reports. Aggregate NOT_AUTHORIZED; no cohort rebuild, IMF re-query, production changes or paid data.


### C201 read-back correction — final matrix snapshot
- Final read-back matrix CSV blob SHA-1: `64bb4a85cb2f004b5faa906b6353a6f71ecb9ad2`. The CSV currently has 63 data rows and 30 columns, including the eight requested YES/NO status flags plus detailed source/data/asset/liability/vintage/overall status and evidence_ref fields.
- The earlier C201 CSV commit blob SHA `45e466c72c034d460dfccf57474b07bfb6d12ea9` is a prior intermediate snapshot; use the final read-back blob SHA above.
- Recomputed from the final CSV: NOT_STARTED 1; SOURCE_FOUND 20; DATA_CAPTURED 23; BLOCKED 19; ASSET_PASS 15; LIABILITY_PASS 15; VINTAGE_PASS 0; FULL_PASS 0. Cohort membership remains exact 63/63.
- Interpretation unchanged: 40 are below DATA_CAPTURED; 23 have national data recorded but remain short of FULL_PASS; all 63 remain not fully accepted; aggregate NOT_AUTHORIZED.


## Continuation 202 — Nigeria NGA historical evidence reconciliation (2026-11-21)
- Existing report `docs/GCR_IMF_BOP_SCALE_RECONCILIATION_NIGERIA_20261119.md` was inspected; CBN Q2-2026 BOP Highlights national source and both portfolio legs are already captured. Six comparisons (assets/liabilities across Q2-2025, Q1-2026, Q2-2026) PASS within the report's ±USD 5m rounding tolerance. Q2-2026 is provisional; same-vintage bridge remains pending.
- Corrected stale NGA row in `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`: DATA_CAPTURED; ASSET_PASS; LIABILITY_PASS; VINTAGE_PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED. evidence_ref now points to the Nigeria report.
- Final matrix blob SHA-1 read-back verified: `f9d68b4a24d92c41e6c72db776d89254a8f6d7de` (63 rows, 30 columns; NGA row verified).
- Detail: `docs/GCR_NIGERIA_NGA_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION202_20261121.md`.
- Recomputed stages after this single-country correction: SOURCE_FOUND 19; DATA_CAPTURED 24; BLOCKED 19; NOT_STARTED 1; ASSET_PASS 16; LIABILITY_PASS 16; VINTAGE_PASS 0; FULL_PASS 0. Below DATA_CAPTURED: 39. Counts are not additive across independent gates.
- No IMF re-query/cohort rebuild; aggregate remains NOT_AUTHORIZED; ₹0; all production invariants unchanged; UNKNOWN never PASS.


## Continuation 203 — Pakistan PAK matrix evidence reconciliation (2026-11-21)
- PAK C51–C52 already captured official SBP CY26 Q2(R) portfolio asset/liability values (-2 / -243 USDm), reused exact archived IMF rows, documented SBP BPM6 sign framework, and passed separate numeric comparisons 2/2 at published USDm precision.
- Rejected repeat source fetch, IMF extraction, sign crosswalk and numeric comparison. Selected the actionable stale-matrix correction only: PAK was still SOURCE_FOUND despite the accepted C51–C52 evidence.
- Matrix row corrected to DATA_CAPTURED; ASSET_PASS; LIABILITY_PASS; VINTAGE_PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED. Read-back: 63 rows / 30 columns; CSV blob SHA-1 `2e9b5a9246cebc249acc2e615cae5e43d4d8f4ac`.
- Counts after PAK correction: SOURCE_FOUND 18; DATA_CAPTURED 25; BLOCKED 19; NOT_STARTED 1; ASSET_PASS 17; LIABILITY_PASS 17; VINTAGE_PASS 0; FULL_PASS 0. Independent gate counts overlap.
- PAK exact SBP revision timestamp / IMF same-vintage bridge remains NOT_ESTABLISHED; do not promote to FULL_PASS. Detail: `docs/GCR_PAKISTAN_PAK_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION203_20261121.md`. Next: continue the same fixed-cohort historical evidence reconciliation with another demonstrably stale matrix row; inspect its latest country report first and do not re-run completed PASS work or closed routes. No IMF re-query/cohort rebuild; aggregate NOT_AUTHORIZED; production invariants unchanged.


## Continuation 204 — BOL Bolivia matrix status reconciliation (2026-11-21)
- Reused C158 official BCB Q2 locator report; no repeated XLSX route, no IMF request, no cohort rebuild.
- Corrected the stale 63-country matrix row from NOT_STARTED/NOT_FOUND to BLOCKED / SOURCE_FOUND, because official Q2 locators exist but both XLSX retrievals returned HTTP 400 and no national bytes/legs were captured.
- Read-back matrix: 63 rows; NOT_STARTED 0; SOURCE_FOUND 18; DATA_CAPTURED 25; BLOCKED 20; ASSET_PASS 17; LIABILITY_PASS 17; VINTAGE_PASS 0; FULL_PASS 0. Aggregate remains NOT_AUTHORIZED.
- Detail: `docs/GCR_BOLIVIA_BOL_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION204_20261121.md`.
- Next: select the next demonstrably stale matrix row only after checking current Ledger, Registry, full country report history and route fingerprint. Prefer an executable new official static/API route; do not retry closed routes or treat a status correction as country validation. ₹0; protected production invariants unchanged.


## Continuation 205 — India IND Q2-2026 matrix evidence correction (2026-11-21)
- Reused existing RBI Table 42 Apr-Jun 2026 release (23-Oct-2026), current-vintage supplement, archived exact IMF observations and comparison CSV; no re-fetch/re-query.
- The prior IND matrix row was stale at SOURCE_FOUND despite 3/3 Q2 asset/liability/combined-net comparisons PASS within ±USD0.5m. Corrected IND to DATA_CAPTURED, asset PASS, liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED.
- Q2 residuals: assets -0.489413221 USDm; liabilities +0.240053743 USDm; combined net -0.270533037 USDm. RBI source raw HTML SHA-256 075c28122d588e5bce0ff45c8c8d5d8b453c53dc5b9a20f79d5cd3a6e54f5396; comparison CSV SHA 8ff2534dc730c822b20351530b9379fb86369cb2.
- C187 India Q1 liability REVIEW (-1,512.508347 USDm residual) remains open; no all-period FULL_PASS. BOJ API C84-C85 is closed for repeated same-route probes.
- Detail: docs/GCR_INDIA_IND_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION205_20261121.md.
- Next: only seek new primary same-vintage/revision evidence for the open Q1 liability or vintage bridge; do not repeat completed Q2 comparison or BOJ inaccessible API route. ₹0; protected production invariants unchanged; UNKNOWN never PASS.


## Continuation 206 — Argentina ARG matrix evidence-link reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, 63-country matrix and ARG INDEC–IMF report before selection. Completed PASS work and closed INDEC vintage routes were not repeated.
- Existing report `docs/GCR_ARGENTINA_ARG_Q2_2026_INDEC_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md` already records Q2-2026 assets/liabilities numeric PASS at ±USD0.5m; residuals +0.206322m / +0.052824m. Same-vintage remains NOT_ESTABLISHED.
- Defect: ARG matrix row had evidence_ref=NO_DEDICATED_REPORT_REF_IN_BASELINE despite the dedicated report. Corrected only evidence_ref to `GCR_ARGENTINA_ARG_Q2_2026_INDEC_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120`; no stage or gate promotion.
- Matrix commit `c8b346302cea6197b0de577ef26045fd7dc0eb70`; blob SHA-1 `1fa8a1e7c57b064ad58f51e6ae18ebe8c3336daf`. Detail: `docs/GCR_ARGENTINA_ARG_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION206_20261121.md`.
- ARG remains DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. No IMF re-query/cohort rebuild, no new national data, no production change; ₹0; UNKNOWN never PASS.
 

## Continuation 207 — Burundi BDI matrix evidence-link reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Registry, 63-country matrix and BDI C155 report before selection.
- Existing C155 report `docs/GCR_BURUNDI_BDI_Q2_2026_BRB_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION155_20261121.md` documents BRB Q4/Q3-2025 historical dual-leg table only; Q2-2026 national legs remain NOT_CAPTURED. No BRB or IMF retrieval repeated.
- Corrected only BDI matrix evidence_ref from `NO_DEDICATED_REPORT_REF_IN_BASELINE` to the C155 report basename. No stage/gate promotion; BDI remains SOURCE_FOUND, Q2 national legs NOT_CAPTURED, vintage UNKNOWN, aggregate NOT_AUTHORIZED.
- Matrix commit `641e119f6a7dd13a2fd4893bf3549592152acb62`; blob SHA-1 `7a27ec249675fb40721340f3ed065ca9a2c5bb5c`. Detail: `docs/GCR_BURUNDI_BDI_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION207_20261121.md`.
- Do not substitute historical quarters or annual estimates; reopen only on new official Q2-2026 dual-leg evidence. No IMF re-query/cohort rebuild; ₹0; protected invariants unchanged; UNKNOWN never PASS.


## Continuation 208 — Mexico MEX matrix evidence-link reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Registry, 63-country matrix and MEX Banxico reconciliation before selection.
- Existing MEX report records Q2-2026 Banxico–IMF asset residual +0.255098 USDm and liability residual +0.285114 USDm; both PASS within ±0.5 USDm. Exact same-vintage identity remains NOT_ESTABLISHED because Banxico values are revisable and no dated bridge is preserved.
- Corrected only MEX matrix evidence_ref from `NO_DEDICATED_REPORT_REF_IN_BASELINE` to `GCR_MEXICO_MEX_Q2_2026_BANXICO_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120`. No stage/gate promotion; MEX remains DATA_CAPTURED, asset/liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED.
- Matrix commit `f9094b380ff959e13d59a9d68713cb35fe82e42c`; blob SHA-1 `efcc44b085abd2ff250a82c988b9a4fa2dc69c23`. Detail: `docs/GCR_MEXICO_MEX_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION208_20261121.md`.
- No Banxico/IMF re-fetch or cohort rebuild; ₹0; protected invariants unchanged; UNKNOWN never PASS.


## Continuation 209 — Thailand THA Q2-2026 matrix evidence-link correction (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Registry, 63-country matrix and dedicated BOT–IMF report before selection. Rejected repeat numeric PASS and same-page source retrieval.
- Existing BOT report records Q2 assets +4,679.07 USDm and liabilities -238.36 USDm; archived IMF residuals +0.00342150334 / +0.001811289819 USDm, both PASS at ±0.005 USDm. BOT source remains preliminary; same-vintage NOT_ESTABLISHED.
- Corrected only THA matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_THAILAND_THA_Q2_2026_BOT_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_20261120. THA remains DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_THAILAND_THA_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION209_20261121.md`. Matrix commit `0c3e3c46b5d56678295e2e02dfe0f4637ccc9b78`; matrix blob SHA `a9162af9a86514eaf78f741ba5e8c5927da50a7d`. Detail report commit `0be627c2d5aed9f94e017e4752602f71ad406209`.
- No BOT/IMF re-fetch, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 210 — Costa Rica CRI Q2-2026 matrix evidence-link correction (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Registry, 63-country matrix and dedicated SECMCA/BCCR report before selection; no repeat numeric work or source retrieval.
- Existing report records Q2 portfolio assets +1,275.5 USDm and liabilities +1,167.5 USDm; residuals +0.04033796522 / -0.00633015469 USDm, both PASS at 0.1 USDm display precision. Direct BCCR raw-file SHA-256 and exact same-vintage bridge remain NOT_ESTABLISHED.
- Corrected only CRI matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_COSTA_RICA_CRI_Q2_2026_SECMCA_BCCR_PORTFOLIO_DUAL_LEG_NUMERIC_RECONCILIATION_CONTINUATION148_20261121. CRI remains DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_COSTA_RICA_CRI_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION210_20261121.md`. Matrix commit `a442364f24dc3bfae527e2a6d3965613da9d1138`; matrix blob SHA `027d23b1a5ba868dad697d92061425d6c7915c37`; detail report commit `f42b0369004e20c3bc1034c64885683b4d64cc85`.
- No SECMCA/BCCR re-fetch, IMF re-query/cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 211 — Ecuador ECU Q2-2026 matrix evidence-link reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, 63-country matrix and dedicated BCE report before selection. Rejected repeat numeric comparison and source retrieval.
- Existing BCE report records Q2 assets -595.2 USDm and liabilities +1,000.3 USDm; residuals -0.03583203999 / -0.048809 USDm, both PASS at 0.1 USDm publication precision. National raw-file SHA-256 NOT_CAPTURED; same-vintage NOT_ESTABLISHED.
- Corrected only ECU matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_ECUADOR_ECU_Q2_2026_BCE_PORTFOLIO_DUAL_LEG_NUMERIC_RECONCILIATION_CONTINUATION147_20261121. ECU remains DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_ECUADOR_ECU_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION211_20261121.md`; matrix commit `7ab32d8bb18a77b6c4ed8837a71fc4de2d8b444d`; matrix blob SHA-1 `15b89466d49e1f38c2d9c01a9dd3041f7971126b`; detail report commit `b48a52c2b92ad0a61e8df2a4f7920218b27568de`.
- No BCE/IMF re-fetch, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 212 — Philippines PHL Q2-2026 matrix evidence-link reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, 63-country matrix and controlling BSP–IMF report before selection. Completed parser/capture/numeric work and closed generic vintage-search routes were not repeated.
- Existing report records BSP Q2 assets +1,331 USDm and liabilities +1,798 USDm; IMF differences -0.35704894474 / +0.28261626536 USDm, both within ±0.5 USDm. Successful raw/parsed artifact and release parity are documented; same-vintage remains NOT_ESTABLISHED.
- Corrected only PHL matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_PHILIPPINES_PHL_Q2_2026_BSP_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_20261120. Preserved DATA_CAPTURED, asset REVIEW, liability REVIEW, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED; no gate promotion.
- Detail: `docs/GCR_PHILIPPINES_PHL_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION212_20261121.md`; matrix commit `4de3e0c125678ba9dfbe75b8358ae29478f9cdb8`, blob SHA-1 `a1a49e1d9517f09afcf584286d698aac637307a4`; report commit `270f5714db041305fd8839639804e2a4cb5c6c9e`.
- No BSP/IMF re-fetch, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 213 — Cabo Verde CPV Q2-2026 BPM6 methodology conflict resolution (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, 63-country matrix and C153 BCV source-gate report. Excluded repeated failed XLS retrieval; selected the distinct open BPM5/BPM6 methodology conflict.
- Official BCV June-2016 external-sector methodology explicitly documents BPM6 adoption, distinguishes BOP flows from IIP stocks, defines portfolio investment, and states BPM6 sign convention/gross reporting. The IMF e-GDDS BPM5 entry is therefore treated as likely legacy metadata, not current proof. The 12-Nov-2026 BCV methodology notice concerns monetary/financial statistics and does not supersede the external-sector note.
- Updated only CPV matrix descriptive note; retained SOURCE_FOUND, NOT_CAPTURED legs, UNKNOWN vintage, FULL_PASS NO and aggregate NOT_AUTHORIZED. No numeric gate promotion.
- Detail: `docs/GCR_CABO_VERDE_CPV_Q2_2026_BCV_BPM5_BPM6_METHODOLOGY_CONFLICT_RESOLUTION_CONTINUATION213_20261121.md`; matrix commit `d5c778f5ad1063a3d39ade392d2224bb6c04b1ce`, blob SHA-1 `1569f1eb77b5ad3eaddea881f72e5ca23ab5522e`; report commit `79d2ff1f143d1e17ce3b1d6013a101846978fd72`.
- No BCV XLS retry, IMF re-query, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 214 — CPV C213 matrix evidence-reference read-back correction (2026-11-21)
- Preflighted the current Master Ledger, Priority Queue, Historical Task Registry and 63-country matrix; reopened C213. Found C213 had updated the CPV descriptive note but left evidence_ref at older C153.
- Corrected only CPV evidence_ref to `GCR_CABO_VERDE_CPV_Q2_2026_BCV_BPM5_BPM6_METHODOLOGY_CONFLICT_RESOLUTION_CONTINUATION213_20261121`. Matrix commit `e794becb96cf8342c3a285f156138b444f29731e`; blob SHA-1 `c14f4f8799e2c25cf054fbac4366c5840cf3c66e`.
- Preserved SOURCE_FOUND; data_capture NO; asset/liability NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED. No numeric or country gate promotion.
- Detail: `docs/GCR_CABO_VERDE_CPV_Q2_2026_MATRIX_EVIDENCE_REFERENCE_READBACK_CORRECTION_CONTINUATION214_20261121.md`; report commit `f0483d5696df1122b98195e273de5b0363d58cdf`.
- No BCV XLS retry, IMF re-query, cohort rebuild, synthetic data or production changes; ₹0; protected invariants unchanged; UNKNOWN never PASS.


## Continuation 215 — ZAF official SARB daily FX API route discovery (2026-11-21)
- Preflighted current Master Ledger, Priority Queue, Historical Task Registry and 63-country matrix; reopened controlling ZAF reconciliation and C127 FX boundary. Existing liability PASS and asset REVIEW were not recalculated.
- Discovered official SARB OpenAPI contract: `GET /WebIndicators/HistoricalExchangeRatesDaily`; live snapshot identifies “Rand per US Dollar”, series `EXCX135D`, latest observation 2026-11-20 = 17.4429. OpenAPI also documents date-bounded `GetTimeseriesObservations/{timeseriesCode}/{startDate}/{endDate}`.
- Attempted Q2 2026 date-bounded endpoint; current retrieval channel returned inaccessible/internal error. No Q2 rows, raw bytes/hash or response metadata captured. This is a retrieval-channel boundary, not proof SARB lacks the data. BOP transaction FX convention remains NOT_ESTABLISHED; ZAF asset REVIEW / NOT PASS; aggregate NOT_AUTHORIZED.
- Updated only ZAF matrix descriptive note; all stage/gate fields preserved. Matrix commit `95540297274a9a6f001e7b0f49dd47050f5acce2`; blob SHA-1 `3758ed7d60f65fffeffbd43d7228ffeb92bbc3f6`.
- Detail: `docs/GCR_ZAF_Q2_2026_SARB_OFFICIAL_DAILY_FX_API_ROUTE_DISCOVERY_CONTINUATION215_20261121.md`; report commit `51b16cb4e839ca32337be1c6e1becfa4739f4a7f`.
- Next: obtain the documented historical payload through a supported HTTP/API-capable route; validate dates/coverage and only use a daily mean if SARB's BOP conversion convention supports it. No IMF re-query/cohort rebuild, synthetic data, tolerance widening or production change; ₹0; UNKNOWN never PASS.


### C215A — ZAF matrix gate-orientation correction (2026-11-21)
- Independent read-back found the ZAF matrix asset/liability gates inverted relative to the controlling reconciliation: matrix had asset PASS / liability REVIEW, while the report has asset REVIEW / liability PASS.
- Corrected matrix to asset_gate REVIEW, liability_gate PASS; status_ASSET_PASS NO, status_LIABILITY_PASS YES; asset_status DATA_CAPTURED, liability_status LIABILITY_PASS. Stage DATA_CAPTURED, vintage PENDING, FULL_PASS NO and aggregate NOT_AUTHORIZED preserved.
- Matrix correction commit `86dfe96ae4b3a71a78a0eebbabd4fd36bd4ac4e3`; blob `a4ed9fcf8732dd81a1d1563aaf5388ed6c2bbd0a`. C215 report addendum commit `96cf932d5345859c01b7fb92ade0986f992b0ec5`.
- New SARB API Q2 historical payload remains NOT_CAPTURED; asset FX REVIEW remains open. No gate promotion, IMF re-query, cohort rebuild, tolerance widening or production change; UNKNOWN never PASS.

## Continuation 217 — South Africa ZAF SARB alternate export-family boundary (2026-11-21)
- Official SARB Online Statistical Query workflow verified: KBP code/keyword, version, frequency/date-range selection and Excel/CSV/PDF/DOC export for Quarterly Bulletin series.
- It is not proven to expose EXCX135D; do not treat KBP exports as the daily ZAR/USD target or infer a code mapping. No payload/hash captured.
- ZAF asset REVIEW, liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED unchanged.
- Detail: docs/GCR_ZAF_Q2_2026_SARB_ONLINE_STATISTICAL_QUERY_EXPORT_FAMILY_BOUNDARY_CONTINUATION217_20261121.md. Next C218: prove or reject an official KBP daily USD/ZAR series and inspect the Selected Historical Rates export request via supported HTTP route.
## Continuation 218 — South Africa ZAF SARB KBP5339M monthly USD/ZAR cross-check (2026-11-21)
- Verified official SARB September 2026 Quarterly Bulletin p. S-114 series `(5339M)` (USA Dollar; monthly average; middle rates in SA cents per USD) and 10:30 weighted-average footnote.
- Q2 values: Apr 1,653.90 cents/R16.5390; May 1,648.06/R16.4806; Jun 1,639.70/R16.3970. No quarter aggregation.
- Monthly series is not daily EXCX135D; BOP transaction conversion convention remains NOT_ESTABLISHED. ZAF asset REVIEW, liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED unchanged.
- Detail: docs/GCR_ZAF_Q2_2026_SARB_KBP5339M_OFFICIAL_MONTHLY_USD_ZAR_SERIES_VERIFICATION_CONTINUATION218_20261121.md. Next C219: daily series and BOP FX methodology.
## Continuation 219 — ZAF SARB B03/B31 reporting-currency methodology boundary and CHN handoff (2026-11-21)
- New official SARB B03 (May 2021) and B31 (June 2021) guides reviewed. B03/B31 report monetary amounts in ZAR thousands; B03 specifies accrual/transaction-time and market-price valuation for traded equity/debt; B31 covers institutional-investor foreign-asset acquisitions/disposals and transaction-value/time reporting.
- Neither guide discloses the compiler-side FX rate source/method for conversion into published BOP USD series. BPM6 3.104–3.106 gives the general benchmark but not proof of SARB's actual implementation. Prior ZAF liability arithmetic PASS and asset REVIEW preserved; method equivalence NOT_ESTABLISHED; ZAF remains PARTIAL; aggregate NOT_AUTHORIZED.
- ZAF guide search is bounded; do not repeat absent a new official source/revision. Next rank-1 cohort task returns to CHN detailed SAFE workbook access audit per C127; no IMF re-query/cohort rebuild.
- Detail: docs/GCR_ZAF_Q2_2026_SARB_B03_B31_REPORTING_CURRENCY_FX_METHODOLOGY_BOUNDARY_CONTINUATION219_20261121.md.
## Continuation 220 — Montenegro MNE CBCG Bulletin alternate-host route; next MNG candidate (2026-11-21)
- New distinct official `www.cbcg.me` host renders Bulletin 9/2026 (65 pages); the Tables 5.1–5.4 download affordance is visually confirmed on page 54.
- Raw PDF download failed; link annotation target and table-export URL remain unresolved; no workbook bytes/hash or Q2 dual-leg observations captured. MNE remains PARTIAL / NOT PASS.
- Next candidate MNG NSO PxWeb BOP table: official table page is accessible; public JSON/XML API is stated in NSO terms, but do not guess API route/request/indicator codes. Require official endpoint and method evidence before query.
- Detail: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_9_2026_ALTERNATE_HOST_AND_TABLE_LINK_ACCESS_CONTINUATION220_20261121.md. No IMF re-query/cohort rebuild; aggregate NOT_AUTHORIZED.
## Continuation 221 — Mongolia MNG NSO official API contract boundary (2026-11-21)
- Official NSO terms confirm JSON/XML open-data API, CC BY 4.0 and one-request-per-second/IP limit; live BOP table confirms Bank of Mongolia source, quarterly frequency, million USD, 69 indicators, 71 quarters and Q2 `2026-2`.
- Exact API root/path, HTTP method, query schema and indicator codes are not stated in inspected official docs. C179's failed API base was not retried; no guessed third-party client route used. No data bytes or hash captured.
- MNG remains PARTIAL / NOT PASS; next action requires an official API manual/OpenAPI contract or official Q2 export. Detail: docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_OFFICIAL_API_CONTRACT_BOUNDARY_CONTINUATION221_20261121.md. No IMF re-query/cohort rebuild; aggregate NOT_AUTHORIZED.

## Continuation 222 — MNG matrix evidence-reference/read-back correction (2026-11-21)
- Reused C221 official NSO API-contract boundary; did not retry API or repeat source research.
- Corrected only the MNG national validation matrix evidence_ref to C221 and clarified its metadata/API boundary note. Preserved BLOCKED, both national legs NOT_CAPTURED, vintage UNKNOWN, FULL_PASS NO and aggregate NOT_AUTHORIZED.
- Final matrix commit `2074feae218e6890088d95412fbf7a1013c71bbf`; blob `b91df09667dc67b6b6fd595824606d324367b24f`. C222 report commit `7eea1f9e2341be21351a7e5201e95aa3c49a283b`.
- Next: MNG remains closed absent official API manual/OpenAPI or official Q2 export. Select another eligible fixed-cohort member only after exact report/route preflight. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 223 — GEO NBG statistics-data route boundary and matrix evidence correction (2026-11-21)
- New official NBG Statistics Data discovery surface confirms static Excel/interactive dashboards and title/code search; no accessible Q2 BOP table locator/API schema/payload found. C154's Q2 BPM5 release boundary and stale NSDP snapshot reused, not repeated.
- Corrected GEO matrix evidence_ref to C154 and clarified unresolved national Q2 dual-leg capture; all gates preserved (SOURCE_FOUND, national data NO, A/L NOT_CAPTURED, vintage UNKNOWN, FULL_PASS NO, aggregate NOT_AUTHORIZED).
- Matrix commit `9655247cb907dee8e4846bd9dd33e6b5d91f67c0`; blob `de7b182d3a3debee674c35c1e9fd980e99ab83b3`; C223 report commit `e279d4262f50e73311d1e306c812efb7909fdf67`.
- Next: GEO remains PARTIAL; reopen only on an exact official Q2 BOP export/API locator and raw data. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 224 — GIN BCRG MPC attachment resolution boundary (2026-11-21)
- Reused C170 BCRG source audit. Official 2026 archive links to the 22nd MPC article (22-Sep-2026); article exposes “Télécharger” text but no file target/attachment URL in the inspected page representation. No guessed media path or API; no raw bytes or Q2 portfolio legs.
- Corrected GIN matrix evidence_ref to C170 and clarified that the attachment target remains unresolved. GIN remains BLOCKED; A/L NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Matrix commit `0c4f29eebc6b508e7f17473a26f0c28f6bbd90be`; blob `d6b1986f1c029f0ea4b69dd77549e0b6cbd596b3`; C224 report commit `9415534d63c43c5d3d64acf3b225ad8fb0e7eb23`.
- Do not repeat the same article/archive extraction. Reopen only if BCRG exposes a distinct downloadable file target or documented data export/API.


## Continuation 225 — AZE CBAR external-sector index / combined-category boundary
- Distinct official CBAR External Sector Statistics index and Interactive Statistic Database navigation inspected. Database shell returned no data text; 2026 attachment controls did not expose a distinct Q2 raw export locator.
- CBAR Statistical Bulletin 09/2026 Table 1.4 confirms Q2-2026 asset/liability totals but only groups “portfolio and other investments” under each leg (-302 / +2,466 USDm). These combined figures are not portfolio-only and cannot validate IMF portfolio rows.
- AZE matrix note/evidence_ref updated to C225; country gates preserved: national A/L NOT_CAPTURED, vintage UNKNOWN, FULL_PASS NO, aggregate NOT_AUTHORIZED. No IMF re-query/cohort rebuild.
- Matrix commit `b85f7d9cfc927b7301bf91591ae0b004d54a0282`; blob `9b1b7a82cf43455eaba82cd0a054e3976e734f5d`; report commit `af4425511747a7dc3c91b68508e63023fe44d3f7`.
- Reopen only on a distinct detailed Q2 export/API with portfolio separated from other investment for both legs.


## Continuation 226 — BDI BRB June-2026 monthly indicators non-BOP boundary (2026-11-21)
- Fresh preflight reused C155/C207 and excluded completed historical-table audit/evidence-link correction. Inspected a distinct official BRB June-2026 “Indicateurs de conjoncture” PDF (18 pages) from the official index.
- PDF contents cover production, CPI, trade, FX, public finance, monetary/banking indicators; no BOP section. Full-text search for “Balance des paiements” returned no match. Trade and FX data are not portfolio transaction legs.
- No Q2-2026 portfolio asset/liability values, BOP raw bytes, revision metadata or SHA-256 captured. BDI remains PARTIAL / NOT PASS; national legs NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- No matrix change because this is a source-family exclusion only; no IMF re-query/cohort rebuild or production change. Detail: `docs/GCR_BURUNDI_BDI_Q2_2026_BRB_JUNE_2026_INDICATEURS_NON_BOP_SOURCE_BOUNDARY_CONTINUATION226_20261121.md`. Reopen BDI only on a distinct official Q2 BOP dual-leg export with dated revision metadata. ₹0; UNKNOWN never PASS.


## Continuation 227 — Malaysia MYS Q2-2026 matrix evidence-reference correction (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, fixed 63-country matrix and controlling MYS BNM reconciliation report before selection.
- Existing BNM official 1200-middle raw capture, FX QA and separate-leg comparisons were already complete; no BNM re-fetch, IMF re-query, cohort rebuild or numeric recalculation.
- Corrected only MYS matrix `evidence_ref` from `NO_DEDICATED_REPORT_REF_IN_BASELINE` to `GCR_MALAYSIA_MYS_Q2_2026_BNM_OFFICIAL_FX_AND_DUAL_LEG_RECONCILIATION_20261120`. Preserved DATA_CAPTURED, asset/liability PASS, vintage PENDING, FULL_PASS NO and aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_MALAYSIA_MYS_Q2_2026_MATRIX_EVIDENCE_REFERENCE_READBACK_CORRECTION_CONTINUATION227_20261121.md`. Matrix commit `7e544e73de2aac8c8f12d1e6e43391ae00ec3f05`, blob SHA `4a81b4216e37013e0dc1a60a3c00e9a682f6f059`.
- MYS remains PARTIAL / NOT PASS because same-vintage BNM preliminary ↔ IMF alignment is NOT_ESTABLISHED. Do not repeat FX capture or promote aggregate; ₹0; UNKNOWN never PASS.


## Continuation 228 — NSE Run #339 raw-source artifact packaging root cause and retention correction (2026-11-21)
- Inspected Run #339 job log and downloaded artifact 14660032260. ZIP SHA-256 `23e74e7f9ef2e32bf5b6bbc5a931814c06fe065835b8bdda74f3c00dbdafd213`; 17 entries, no NSE raw bhavcopy/delivery CSV, sessions file, acquisition diagnostics, security master or raw manifest. Job log/QA nevertheless records 200 successful full-delivery files / raw_files=200.
- Compared Run #416 artifact 14632139339 (SHA-256 `b12ea634f24af8241ee9a901635dd743195f4b8a3a1511cc2ffe3c3246282082`): normalized 200-session data and security master retained, but original raw files/manifest absent.
- Direct workflow inspection confirmed upload-artifact allowlist omitted `data/raw/sec_bhavdata_full_*.csv`, sessions, acquisition diagnostics and security master. Corrected the allowlist on isolated branch `audit/prospective-selector-tracking` only; commit `46f4a359f21da676cb0c92e874fb08f14ee20d90`.
- Future artifact-retention correction PASS by commit; future-run proof PENDING. Historical Run #339 raw bytes remain BLOCKED; per-file provenance manifest NOT_DONE. Do not redownload or infer old URL/timestamps.
- Detail: `docs/NSE_RUN339_RAW_SOURCE_ARTIFACT_PACKAGING_ROOT_CAUSE_AND_RETENTION_FIX_CONTINUATION228_20261121.md`. No production code/selector/ranking/CORE-672 changes; ₹0; UNKNOWN never PASS.

## Continuation 229 — CDSL daily archive raw freshness and arithmetic QA (2026-11-25)
- Reused existing verified artifact 14527092174 / run 44519322726; ZIP SHA-256 rechecked as 83048ea0bc712b6a453270f8fb5c3c6755b579857ff2ad9eb7d53c8ba1778fbd. No new source request.
- CDSL archive raw page capture: 19-Nov-2026 11:57:09.076562 UTC, HTTP 200, 73,784 bytes, SHA-256 aa2a03c6621772e52b0b9ac52f11b525d82f1ce80539554302eda861145304df; displayed investment/derivatives cutoff 02-Mar-2026.
- Scoped arithmetic QA: 75/75 daily/March/YTD numeric rows and 8/8 cumulative rows satisfy purchases-sales=net; INR subtotals 3/3 exact; USD daily and March subtotal sums each differ from published total by -0.01 USDm, retained as REVIEW; YTD USD sum exact.
- This artifact-specific 02-Mar snapshot conflicts with C39's 30-Sep and C68's 31-Oct rendered archive snapshots for the same URL. Preserve each raw capture; do not claim archive completeness or choose a canonical response. CDSL daily 18-Nov eServices and 15-Nov fortnightly sector results remain separate accepted evidence; no repeat.
- CDSL archive parsing/arithmetic subtask: PASS. Archive freshness/completeness: NOT PASS / UNKNOWN. NSDL Archive postback and matched-date reconciliation remain NOT_DONE.
- Detail: docs/GCR_CDSL_DAILY_ARCHIVE_RAW_FRESHNESS_AND_ARITHMETIC_QA_CONTINUATION229_20261125.md; report commit undefined.
- Next exact action: one fresh-state NSDL Archive public date selection + View Report using supported interactive browser; if unavailable, preserve NOT_DONE and do not guess POST/ViewState. No stale-state replay.

## Continuation 230 — NSDL archival permission gate reconciliation (2026-11-25)
- Re-read current ledger, queue, registry, C76 form-contract audit and C229 CDSL raw archive QA. C76/C229 suggest a fresh-state NSDL View Report postback, but the controlling Continuity Ledger explicitly marks NSDL FPI/DII archival BLOCKED pending written permission. No written permission evidence is present.
- Decision: NSDL postback NOT_AUTHORIZED; no postback, guessed POST, stale ViewState replay, scraping or reverse engineering. NSDL rows remain NOT_CAPTURED; matched-date reconciliation NOT_DONE. CDSL C229 arithmetic PASS retained; freshness/completeness remains NOT_PASS / UNKNOWN.
- CHN known XLSX routes and COL desktop-only/502 routes remain blocked; POL same-vintage USD bridge remains unresolved. Next cohort candidate may be reopened only on a genuinely new official route; TUR's known ZIP timeout is closed absent a distinct official route/source revision. No IMF re-query/cohort rebuild.
- Detail: docs/GCR_NSDL_ARCHIVAL_PERMISSION_GATE_RECONCILIATION_CONTINUATION230_20261125.md. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 231 — Rwanda RWA BNR WebDash alternate-route boundary (2026-11-25)
- Preflight: re-read current Master Ledger, GCR queue, 63-country registry, RWA C97/C130, NPL C58/C94/C130, SLV C100/C131, and Library Mother File 1–53 + GCR Gap Matrix. PASS work skipped.
- NPL: current NRB External Sector page still points to the known BPM6 XLSX; current NSDP BOP Download in SDMX resolves to the already known stale NEPAL_BOP_2024_Q1.xml (unsupported XML). No genuinely new official Q2 API/export route; NPL stays PARTIAL/BLOCKED. No repeated XLSX fetch.
- RWA: distinct official https://webdash.bnr.rw/ identified. Its indexed BOP table exposes annual USDm data 2019–2023 with a combined portfolio investment row, but no Q2-2026, separate asset/liability legs, API/export contract, or raw payload. BNR June-30-2026 portal item remains JS shell / exact file unresolved. October-2026 MPFSS Table 12 remains H1 net-only +USD14m, not Q2 or dual-leg. RWA remains PARTIAL/NOT PASS; both Q2 legs NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED.
- Matrix RWA evidence_ref/note updated only; no gate promotion. Report: docs/GCR_RWANDA_RWA_Q2_2026_BNR_WEB_DASH_ALTERNATE_ROUTE_BOUNDARY_CONTINUATION231_20261125.md (commit 719b1482b5b1216d0a3a6cb5ea73c6a002f81025).
- Next fixed-cohort follow-up: SLB official transaction-FX conversion-method boundary from C132, after exact route-history preflight. No generic quarterly FX conversion or inferred sign/scale. ₹0; no IMF re-query/cohort rebuild; production unchanged; UNKNOWN never PASS.


## Continuation 232 — Solomon Islands SLB CBSI official Q2 dataset locator / FX method boundary (2026-11-25)
- Mandatory preflight re-read current ledger, GCR queue, 63-country registry/matrix, SLB C99/C132 evidence, C128 batch handoff, C231 and Library Mother File 1–53 + GCR Gap Matrix. Existing PASS arithmetic and IMF archive rows were reused, not repeated.
- New official CBSI BOP page: https://www.cbsi.com.sb/data-statistics/economic-statistics/balance-payments explicitly states BPM6, quarterly/annual series, SB$ million presentation and latest Q2-2026. Its Download link resolves to https://www.cbsi.com.sb/sites/default/files/2026-09/Balance-of-Payment-Statistics-2006-2026-Q2.xlsx. Web retrieval returned HTTP 400 unsupported XLSX MIME; direct byte download also failed. No raw workbook/hash claimed.
- CBSI June-2026 Quarterly Review gives Q2 quarterly-average SBD/USD 8.08 and Table 1.17 portfolio assets +38 SBDm / liabilities nil. It does not say this quarterly average is the BOP compiler's transaction conversion rate. Official daily exchange-rate page describes daily SBD/USD rate publication, but does not link it to BOP conversion. Therefore transaction FX method and SLB-specific IMF SCALE/display bridge remain NOT_ESTABLISHED; 8.08 is context only, not a numeric PASS.
- SLB remains PARTIAL / NOT PASS; asset/liability numeric comparison REVIEW, vintage PENDING, aggregate NOT_AUTHORIZED. Matrix evidence_ref/note updated only; no gate promotion. Detail: docs/GCR_SOLOMON_ISLANDS_SLB_Q2_2026_CBSI_OFFICIAL_DATASET_AND_TRANSACTION_FX_METHOD_BOUNDARY_CONTINUATION232_20261125.md; report commit a5c7ecc52b89d8fff0d81bec0b00b785f123abf2.
- Next fixed-cohort unresolved item: SRB same-vintage/revision bridge, after re-reading C101/C103/C104/C109/C112 and current matrix/queue. Do not repeat its accepted monthly arithmetic or sign/FX method work. ₹0; no IMF re-query/cohort rebuild; no production change; UNKNOWN never PASS.


## Continuation 233 — Serbia SRB same-vintage / revision bridge route boundary (2026-11-25)
- Re-read current ledger, queue, 63-country registry and SRB C104/C109/C110/C111; C112 not found as a distinct SRB report in current repo docs or Library search. September-vintage May legs/arithmetic and NBS/IMF method semantics remain PASS; not repeated.
- Official NBS Bulletin archive only exposes generic Select/Input/Show controls; XLS link leads to general Statistics landing page. July issue chronology is confirmed but no July Table 2.3 header/May leg capture. Known July PDF direct URL remains closed after C109–C111 timeout; no duplicate fetch.
- SRB July-vintage May legs NOT_VERIFIED; July-to-September revision NOT_DONE; raw bytes/hash NOT_CAPTURED; national scope and USD/EUR bridge NOT_ESTABLISHED. SRB PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_CONTINUATION433_RESEARCH_VERIFICATION78_PART6_PERU_NANDINA_CROSSWALK_AND_FY25_26_MAPPING_QA_20261203.md; report commit ${created.result.commit_sha}. Resume only with supported browser DOM/download or a genuinely new official byte route. ₹0; no IMF re-query/cohort rebuild; no production changes; UNKNOWN never PASS.


## Continuation 234 — Mongolia MNG official Open Data API contract advance (2026-11-25)
- After C233 SRB route remained blocked, selected MNG from the fixed cohort after exact preflight C179/C190/C221/C222. PASS work and known failed endpoint attempts were not repeated.
- New official NSO Open Data documentation publishes GET route example, table metadata response fields (title, variables/code/text/values/valueTexts) and JSON/XML output. NSO terms include <=1 request/second/IP, <=100,000 responses/request and CC BY 4.0.
- Official MNG BOP table page confirms quarterly, million USD, Bank of Mongolia source, 69 Indicator and 71 Quarter values incl. 2026-2; no separate portfolio indicators yet captured. Candidate table-specific API route remains inaccessible through current retrieval surface; no HTTP response/body/hash or query claimed.
- MNG remains BLOCKED / PARTIAL / NOT PASS; national A/L NOT_CAPTURED; aggregate NOT_AUTHORIZED. Detail: docs/GCR_MONGOLIA_MNG_Q2_2026_OFFICIAL_OPEN_DATA_API_DOCUMENTATION_AND_TABLE_ROUTE_BOUNDARY_CONTINUATION234_20261125.md; report commit fc9d3bfb4503c75e30341f90277823977a417d52.
- Next: exact table metadata GET via supported client, then real indicator-code identification and Q2-only capture. No guessed query, IMF re-query/cohort rebuild, paid source or production change; ₹0; UNKNOWN never PASS.

## Continuation 235 — MNG documented GET .px metadata route test (2026-11-25)
- Fresh preflight: current ledger/queue/registry, MNG C179/C190/C221/C222/C234, matrix, C233 handoff and Library Mother File/Gap context. Reused C234's new official NSO Open Data GET/schema documentation.
- One distinct .px-suffix table metadata GET attempt for MNG returned “URL not accessible” from the current retrieval surface. No HTTP status/headers/body/bytes/hash; no indicator metadata or Q2 A/L values. Do not mislabel as HTTP 4xx/5xx.
- Close this exact URL variant for repeat through the same reader. MNG remains BLOCKED/PARTIAL/NOT PASS; A/L NOT_CAPTURED; aggregate NOT_AUTHORIZED. Detail: docs/GCR_MONGOLIA_MNG_Q2_2026_DOCUMENTED_GET_METADATA_ENDPOINT_SUFFIX_TEST_CONTINUATION235_20261125.md; report commit 08c32ffc9d205e7141118a98c71c9637bcee1ee0.
- Next: genuinely different supported GET-capable client/browser or official Q2 export; if unavailable, move to next eligible cohort member after fresh route-history preflight. No IMF re-query/cohort rebuild; ₹0; production unchanged; UNKNOWN never PASS.



## Continuation 236 — Angola AGO BNA dissemination schedule / public access boundary (2026-11-25)
- Preflight: current ledger/queue/registry/matrix, C142 and Library Mother File/GCR context re-read. Existing PASS and the previously attempted BNA SPA route were skipped.
- New official INE PASEN 2026 schedule: BNA BOP/IIP production is quarterly under MBP6; public availability is quarter n+1. BNA dissemination calendar specifies previous-quarter BOP/IIP, bimonthly, website placement after 60 days. Current IMF e-GDDS metadata says quarterly external-sector data are publicly posted on the BNA website simultaneously; hard-copy quarterly bulletin and annual BOP/IIP mailing-list language is separate.
- The 4-Sep-2026 Q2 release announcement is timing-consistent, but public text has only account-level current-account and capital/financial totals; no portfolio A/L rows or detailed raw attachment locator/API/schema identified. This corrects the overly broad mailing-list-only reading in C142 but does not validate national values.
- AGO remains SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. Matrix gate unchanged; evidence_ref points to C236.
- Report: docs/GCR_ANGOLA_AGO_Q2_2026_BNA_DISSEMINATION_CALENDAR_AND_PUBLIC_ACCESS_BOUNDARY_RECONCILIATION_CONTINUATION236_20261125.md (commit 7aec846aef1f3a1079ad503215fba3579f72eeae).
- Next: supported official BNA public download/browser route for detailed Q2 portfolio A/L, otherwise advance to next fixed-cohort country after fresh route-history preflight. No guessed API, no BNA SPA repeat, no IMF re-query/cohort rebuild; ₹0; production unchanged; UNKNOWN never PASS.


## Continuation 237 — Albania ALB official Q2-2026 portfolio dual-leg capture (2026-11-25)
- Preflight: current ledger/queue/registry/matrix, Library Mother File/GCR context, ALB C139–C141/C192 reread. Existing PASS sign/taxonomy and IMF rows reused; legacy Main-data route closed and not repeated.
- New distinct official BoA Monthly Statistical Report 08/2026 PDF https://www.bankofalbania.org/rc/doc/RSM_gusht_2026_anglisht_35170.pdf; Table 2-1 is quarterly BOP in EURm and separately reports Q2 assets +156.25, liabilities +124.70, net +31.55. Published net identity exact.
- Official PDF text captured through document reader; raw bytes/headers/hash not captured (direct download failed). Archived IMF rows reused: A=181700604.8387097 USD, L=145011618.7096774 USD (SCALE=6). No FX conversion or IMF re-query; implied ratios not admitted.
- ALB current_stage DATA_CAPTURED; asset/liability gates REVIEW pending approved EUR/USD flow conversion; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_MONTHLY_STATISTICAL_REPORT_OFFICIAL_DUAL_LEG_CAPTURE_CONTINUATION237_20261125.md (commit 214a86283beb2ecc1cca5dfabf7d39201ac748cd).
- Next: independent official Q2 transaction-FX conversion methodology and revision cutoff. Do not repeat legacy Main-data route or re-query IMF. ₹0; no production changes; UNKNOWN never PASS.


## Continuation 238 — Albania ALB official FX convention / revision boundary (2026-11-25)
- New official BoA June-2014 BPM6 commentary confirms EUR BOP presentation and user conversion convention: average FX for flows, end-period FX for stocks. BoA monthly average rates to ALL are simple averages of daily official rates. IMF BPM6 §§3.105–3.106 clarify transaction/shortest-period conversion and converting underlying flows before deriving net.
- Exact Q2-2026 portfolio-specific USD aggregation and same-vintage/revision cutoff remain NOT_ESTABLISHED. No inferred cross-rate or unweighted quarterly mean used; no conversion applied. ALB numeric gates REVIEW, vintage UNKNOWN, aggregate NOT_AUTHORIZED.
- Report: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_OFFICIAL_FLOW_FX_RULE_AND_REVISION_BOUNDARY_CONTINUATION238_20261125.md (commit 01d226cb0c6d751643e988ff6f5377600e87adc7). Next: distinct dated Q2 revision/methodology/transaction-rate evidence only; else advance fixed cohort. No legacy-route repeat, IMF re-query or cohort rebuild.


## Continuation 239 — BGD Bangladesh Q2-2026 official publication boundary (2026-11-25)
- Selected after C238 Albania boundary and exact current matrix/registry preflight. New official Bangladesh Bank Quarterly Vol XXIII No.4 covers April-June 2026; Table V.1 is USDm and maps calendar Q2-2026 to FY26 Q4.
- Portfolio investment is net-only in Table V.1; separate portfolio asset/liability legs are not exposed. Other-investment and reserve-asset leg rows are not portfolio substitutes. FY26 values provisional; no observation-specific vintage bridge.
- BGD remains SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. Report docs/GCR_BANGLADESH_BGD_Q2_2026_BB_Q4FY26_NET_ONLY_SOURCE_BOUNDARY_CONTINUATION239_20261125.md (commit 68b6eb13da5ca33ba26f4f8d0ec5734f041642f3).
- Reopen only on distinct official Q2 dual-leg data with revision metadata. No net-to-leg backsolve, IMF re-query, cohort rebuild or production change.


## Continuation 240 — TJK Tajikistan official NBT workbook route fingerprint (2026-11-25)
| Country | New official route | C240 finding | Status | Duplicate prevention / reopen condition |
|---|---|---|---|---|
| TJK Tajikistan | NBT BOP page https://www.nbt.tj/en/payments_balance/; Standard 2026 XLSX https://www.nbt.tj/upload/iblock/d9d/6x5djzg70lrzfq0t9f3pibhv3vmkb71x/st_pr_2026_2.xlsx; Analytical 2026 XLSX https://www.nbt.tj/upload/iblock/1fd/gt06fcxjn5ilv466tnxmf28usqj9vnc5/an_pr_2026_2.xlsx | Official BOP source and exact 2026 workbook locators confirmed; reader rejects XLSX MIME (400), direct standard-workbook byte download failed. No raw bytes/schema/Q2 A/L/vintage/hash. | SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Do not repeat same reader click/direct download. Reopen only through genuinely different supported XLSX-capable byte route or distinct official NBT export with revision metadata. |
- Detail: docs/GCR_TAJIKISTAN_TJK_Q2_2026_NBT_OFFICIAL_STANDARD_BOP_XLSX_LOCATOR_AND_BYTE_ACCESS_BOUNDARY_CONTINUATION240_20261125.md; report commit 35f0059e6d7a884db9f606d288c4d5919d0d1e85. No IMF re-query/cohort rebuild or production change. ₹0; UNKNOWN never PASS.


## Continuation 241 — Montenegro MNE CBCG Bulletin 9/2026 table-annotation boundary (2026-11-25)
- Re-read current Master Ledger/Queue/Registry/matrix and Library Mother File/GCR context; controlling MNE C182 report inspected. C237–C240 work skipped; no IMF re-query/cohort rebuild.
- Official CBCG Bulletin 9/2026 re-opened. PDF text reader exposes “Tables 5.1–5.4 - download tables” but not the annotation target/direct payload URL. Same PDF byte-preserving download failed in current runtime. No raw bytes, headers, SHA-256, table workbook or Q2 portfolio A/L values captured.
- Reconfirmed official methodology text: BPM6, quarterly EUR, transaction-day and average FX conventions; bulletin data preliminary/revisable. No conversion or stock/flow substitution.
- MNE remains PARTIAL / NOT PASS; both Q2 legs NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. Do not repeat same PDF text extraction/download, C180 ZIP or NSDP XML/Browse routes. Reopen only with supported annotation/link extraction or distinct official export endpoint.
- Detail: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_9_2026_TABLE_ANNOTATION_ACCESS_BOUNDARY_CONTINUATION241_20261125.md (commit c7eb31705caef3183f90a848a08551210026402a). ₹0; production unchanged; UNKNOWN never PASS.


## Continuation 242 — Paraguay PRY BCP Statistical Annex alternate export boundary (2026-11-25)
- Re-read current Ledger/Queue/Registry/matrix, Library Mother File/GCR context and PRY C60 report. C237–C241 and PASS work skipped; no IMF re-query/cohort rebuild.
- Distinct official BCP Statistical Annex page states the periodically updated file includes balance-of-payments statistics. Current XLSX locator: https://www.bcp.gov.py/documents/20117/213069/Anexo_Estad%C3%ADstico_del_Informe_Econ%C3%B3mico_23_11_2026.xlsx/1fc7fda2-74cf-e07c-be5b-535f02a89ba3?t=1795456089070 . Reader click returned HTTP 400 unsupported XLSX MIME and separate byte download failed.
- This is not the C60 Q2-specific BOP/IIP workbook URL. However, no annex bytes/sheets/Q2 coverage or portfolio A/L values were obtained. BCP BOP page confirms quarterly/annual dissemination with 3-month lag; next quarterly calendar date is 30-Dec-2026.
- PRY remains PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. No repeat of C60 workbook URL or this same annex reader/download path. Detail: docs/GCR_PARAGUAY_PRY_Q2_2026_BCP_STATISTICAL_ANNEX_ALTERNATE_EXPORT_ACCESS_BOUNDARY_CONTINUATION242_20261125.md (commit ec6e16fb0507a278cf1cc23e6c98548596cc81a5). ₹0; production unchanged.


## Continuation 243 — WSM Samoa release-status recheck (2026-11-25)
- Direct official CBS index recheck did not confirm the search-index “September 2026” snippet: the opened page's Latest list still begins with June 2026 and footer says 18-Aug-2026. C125/C126 June bulletin Q1 finding reused; no repeated PDF extraction.
- WSM Q2-II portfolio A/L remain NOT_CAPTURED; SOURCE_FOUND / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Do not treat the search snippet as release evidence.
- Next WSM action: wait for a later issue to appear on the direct CBS index; verify internal reporting period and Table B-1 before capture. Otherwise continue the next eligible fixed-cohort task after exact route-history preflight. Report: docs/GCR_SAMOA_WSM_Q2_2026_CBS_OFFICIAL_INDEX_RELEASE_STATUS_RECHECK_CONTINUATION243_20261125.md.


## Continuation 244 — MEX Banxico Q3 schedule / Q2 vintage precheck (2026-11-25)
- Re-read current Ledger, Priority Queue, Historical Registry, fixed 63-country matrix, Library Mother File GCR context, and controlling MEX C137/C208 reports. Existing Q2 dual-leg numeric PASS was reused; no repeat PDF/SIE extraction, no IMF re-query, no cohort rebuild.
- Official Banxico BOP page schedules quarterly releases on 25-May/August/November at 09:00 and still lists Q2 (25-Aug-2026) as latest. Indexed November calendar lists Q3-2026 BOP for 25-Nov-2026. At 19:10 IST (07:40 Mexico City), the scheduled 09:00 Mexico City publication was 80 minutes away; no Q3 release/Q2 revision was captured.
- MEX existing numeric legs remain PASS at ±USD0.5m; same-vintage remains NOT_ESTABLISHED; MEX PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Exact post-release action: after 20:30 IST, inspect official Banxico page; if Q3 release appears, capture bytes/metadata/hash and inspect only its Q2 revised legs and explicit vintage/version bridge. Release date alone is not same-vintage proof. If absent, stop; no inferred publication.
- Report: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_Q3_RELEASE_SCHEDULE_AND_VINTAGE_GATE_PRECHECK_CONTINUATION244_20261125.md; commit 86196e69abcd73f494e19e3ec2519e112f50e0d7. ₹0; invariants unchanged; UNKNOWN never PASS.


## Continuation 245 — Uzbekistan UZB CBU Q2 latest-vintage / release-calendar boundary (2026-11-25)
- Preflight: current Ledger/Queue/Registry/63-country matrix, Library Mother File GCR context and UZB C123 report re-read. Existing numeric comparison PASS reused; no IMF re-query/cohort rebuild or repeated prior XLSX-byte attempt.
- New official source audit: CBU standard BOP dataset page indexed update 29-Sep-2026, Q2/2026 latest; e-GDDS calendar schedules Q2 BOP 30-Sep and Q3 BOP 31-Dec. Official H1-2026 review (29-Sep) reports net portfolio investment inflows around USD2bn only; not separate Q2 A/L. H1 statistical bulletin XLSX appears in 24-Nov statistics-page search index, but current dynamic page surface was stale and workbook bytes/headers were not exposed.
- “million USD, end of period” remains ambiguous for BOP transaction rows without workbook headers. Same-vintage/revision bridge not established. UZB DATA_CAPTURED; existing asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_UZBEKISTAN_UZB_Q2_2026_CBU_LATEST_VINTAGE_AND_RELEASE_CALENDAR_BOUNDARY_CONTINUATION245_20261125.md (commit 5a4efbb7d5608682b482419d48e18070826ca6e9).
- Next: distinct supported byte-preserving CBU H1-2026 XLSX/Q2 workbook route and explicit time-basis/revision metadata only. No IMF re-query/cohort rebuild; ₹0; production unchanged; UNKNOWN never PASS.


## Continuation 245 — Uruguay URY BCU Q2 preliminary-status / Q3 release vintage gate (2026-11-25)
- Selected URY after C244 based on fixed-cohort matrix: prior numeric dual-leg PASS already exists; same-vintage gate remains open. Existing arithmetic and IMF rows reused, not repeated.
- New official BCU Q2 report remains explicitly preliminary; Table 9 sector-level portfolio flow table is confirmed. BCU official calendar lists Q3-2026 “Cuentas Internacionales” for 30-Dec-2026. No Q2 revision identifier or observation-specific BCU↔IMF vintage bridge found.
- URY remains DATA_CAPTURED; asset/liability numeric PASS reused; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. Matrix unchanged.
- Report: docs/GCR_URUGUAY_URY_Q2_2026_BCU_PRELIMINARY_STATUS_AND_Q3_RELEASE_VINTAGE_GATE_CONTINUATION245_20261125.md. Next: inspect Q3 publication after 30-Dec-2026 for Q2 revisions and explicit vintage bridge. No IMF re-query/cohort rebuild, ₹0; production unchanged; UNKNOWN never PASS.


## Continuation 246 — Mexico MEX Q3 release post-publication vintage recheck (2026-11-25)
- C244's scheduled 25-Nov post-release check was completed. Official Banxico Q3-2026 BOP PDF dated 25-Nov is now listed and inspected.
- Its Q2 portfolio rows show assets USD 9,480m and liabilities USD 10,561m (net balance -1,082m). Previously accepted numeric dual-leg comparison is reused; no recalculation or IMF re-query.
- The footnote identifies principal revisions in profits/dividends, direct investment and services, but does not identify whether Q2 portfolio asset/liability observations changed. No observation-specific revision timestamp/version bridge; MEX vintage remains PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED.
- Report: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_Q3_RELEASE_POSTPUBLICATION_VINTAGE_RECHECK_CONTINUATION246_20261125.md (commit 2a4e47d5d82933ffe11bedcc2a0738d4b8994458). Next: compare Q2 portfolio pair against the 25-Aug first-release table and capture explicit revision metadata; otherwise retain UNKNOWN and advance. ₹0; cohort immutable; production unchanged.


## Continuation 247 — CHN China SAFE Q2 official A/L and sign-crosswalk audit (2026-11-25)
- SAFE official Q2 table (29-Sep) shows portfolio assets -488 and liabilities +433 in USD100m rounded units. Archived IMF rows (19-Nov, no new query): asset +48.794459bn; liability +43.286601bn.
- Rounded display precision cannot test ±USD0.5m; asset sign crosswalk remains REVIEW. Liability PASS is prior accepted status only, not re-proven by rounded abridged display. SAFE 13-Nov Q3 release lacks standalone portfolio legs; no 9M subtraction/back-solving. Detailed XLSX bytes/schema/hash/revision bridge unavailable.
- CHN status: asset REVIEW; liability PASS retained; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. Report docs/GCR_CHN_C247_STATUS_20261125.md; matrix updated. Next distinct supported official XLSX transfer route only; no IMF re-query.


## C246 authoritative correction note (carried forward in C247)
The earlier C246 prose saying both MEX legs PASS is superseded by direct comparison: 25-Aug Banxico Q2 asset USD8,937m vs 25-Nov Q3-release Q2 asset USD9,480m (+USD543m); liabilities USD10,561m unchanged. Archived IMF asset USD8,937.255098m now differs by USD542.744902m; liability USD10,561.285114m differs by -USD0.285114m. Correct MEX gate: asset REVIEW, liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED. Matrix row synchronized. Do not rely on earlier C246 both-leg PASS sentence.


## Continuation 248 — Colombia COL Q2-2026 official portfolio series scope / alternate-route audit (2026-11-26)
- Preflight re-read current Master Ledger, Priority Queue, Historical Registry, 63-country matrix, Library Mother File and COL C151/C152/C162 reports. Reused existing cohort/IMF panel; skipped C247 CHN, C246 MEX and all PASS work.
- Confirmed official catalogue metadata for two quarterly BOP portfolio legs through Q2-2026 in current USDm. Also identified a separate monthly local-market foreign portfolio flow series; it is not the national BOP A/L dual-leg dataset and is NOT_ADMITTED as a substitute.
- Q2 IIP portfolio positions are stocks, and the Q2 financial-account net total includes derivatives/reserves/other components; both are excluded as substitutes.
- Same SUAMECA 502/dashboard and documented desktop-export paths were not retried. No raw Q2 A/L observations, exact series IDs, export bytes, SHA-256, sign bridge or vintage evidence obtained.
- COL remains BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED. Matrix row updated only with C248 evidence pointer and explanatory note; all gate states unchanged.
- Report: docs/GCR_COLOMBIA_COL_Q2_2026_OFFICIAL_PORTFOLIO_SERIES_SCOPE_AND_ALTERNATE_ROUTE_AUDIT_CONTINUATION248_20261126.md (commit a1206349a0ae0285e97b5e406fdbfc05651296b2).
- Next eligible country task: POL (Poland), after fresh preflight; no unsupported PLN→USD conversion. ₹0; no IMF re-query/cohort rebuild; no production changes; UNKNOWN never PASS.


## Continuation 249 — POL Poland NBP version-2.1 publication / latest vintage boundary (2026-11-26)
- Re-read current Ledger, Queue, Registry, matrix, Library Mother File 1–53 and POL C163/C164/C165/C181. Prior PLN dual legs and transaction-date FX rule reused; no repeat extraction, NBP byte retry, IMF re-query or cohort rebuild.
- NBP public reporting list shows explanatory-notes v2.1 dated 13-Jul-2026, but its attachment URL/bytes/text are not exposed in the inspected page. Retrievable v2.0 notes specify actual transaction-date/prior-day rate for other data and four-decimal reporting FX precision; this does not supply underlying Q2 currency/date weights.
- NBP latest indexed 13-Nov monthly BOP is September and preliminary/revisable; no matched Q2 USD portfolio dual-leg or NBP–IMF same-vintage bridge found. POL remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_POLAND_POL_Q2_2026_NBP_VERSION21_PUBLICATION_AND_LATEST_VINTAGE_BOUNDARY_RECHECK_CONTINUATION249_20261126.md (commit 37573606aa47bb1fa65a14ddbf66032088e98e42). Matrix note/evidence_ref updated without gate promotion.
- Next candidate MNE; reopen only via supported CBCG table annotation extraction or distinct official export route. Do not repeat C241 failed routes. ₹0; production unchanged; UNKNOWN never PASS.

## Continuation 250 — MNE Montenegro CBCG official BPM6 download route fingerprint (2026-11-26)
- Re-read current Ledger, Queue, Registry, fixed 63-country matrix, Library Mother File 1–53 and C241. Skip PASS work; do not repeat CBCG Bulletin PDF reader/byte route, old CBCG ZIP, MONSTAT NSDP SDMX/XML/Browse, IMF re-query or cohort rebuild.
- New official CBCG BOP statistics page: https://www.cbcg.me/me/statistika/statisticki-podaci/ekonomski-odnosi-sa-inostranstvom/platni-bilans; BPM6 quarterly EUR data, page updated 19-Nov-2026. BPM6 (2010–2026) official download link resolves to https://www.cbcg.me/slike_i_fajlovi/fajlovi/fajlovi_publikacije/statistika/bop_sep_2026.zip.
- Web reader rejects application/zip; direct byte-download failed. No ZIP bytes/hash or Q2 portfolio asset/liability legs captured. Filename is not proof of coverage. MNE remains BLOCKED / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_OFFICIAL_BPM6_DOWNLOAD_ROUTE_FINGERPRINT_CONTINUATION250_20261126.md (commit 0026acf7352ff6711b31b292fe2ab41963aad04c). Matrix note/evidence_ref updated, no gate promotion. Reopen only with supported official byte retrieval or distinct CBCG endpoint.

## Continuation 251 — ALB Albania official legacy USD archive Q2 eligibility adjudication (2026-11-26)
- Re-read current Ledger, Queue, Registry, matrix, Library Mother File 1–53, C250 and ALB C139/C237/C238. Skipped PASS work, repeated EUR extraction, legacy Main-data route, C238 methodology PDF, IMF query and cohort rebuild.
- New BoA official archive navigation lists USD quarterly BOP and Financial Account series. The legacy USD BOP selector ends Q4-2013; its 11-Sep-2017 note is a historical 2013 revision, not Q2-2026. New-format USD Financial Account page shows portfolio A/L taxonomy but no Q2-2026 values and same 2017 revision note. Not an eligible Q2 bridge.
- Reuse C237 EURm legs +156.25 / +124.70. General flow average-rate convention PASS only; Q2-specific USD aggregation and same-vintage unresolved. ALB remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_LEGACY_USD_ARCHIVE_Q2_ELIGIBILITY_AND_VINTAGE_BOUNDARY_CONTINUATION251_20261126.md (commit 9835344450ed796d63bbaedbf633fb3bcc531296). Matrix note/evidence_ref updated without gate promotion.

## Continuation 252 — HUN Hungary MNB post-C138 release-calendar / monthly-BOP vintage trigger check (2026-11-26)
- Re-read current Ledger, Queue, Registry, matrix, Library Mother File 1–53, C251 and HUN C138/C139. Skipped repeat PDF, IMF extraction and closed monthly-data route.
- Official MNB calendar lists 13-Nov monthly BOP for Sep-2026; MNB homepage still reports BOP/IIP latest Q2-2026, updated 25-Sep. No monthly portfolio A/L transaction rows or Q2 revision/vintage identifier exposed. Do not infer portfolio rows from generic monthly BOP calendar label.
- Reuse C138 legs EUR +2,104m assets/+8,380m liabilities; net -6,277m (EUR1m displayed rounding difference retained). HUN DATA_CAPTURED / PARTIAL / NOT PASS; numeric cross-currency comparison NOT_DONE; vintage NOT_ESTABLISHED; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_HUNGARY_HUN_Q2_2026_MNB_POST_C138_RELEASE_CALENDAR_AND_MONTHLY_BOP_VINTAGE_TRIGGER_RECHECK_CONTINUATION252_20261126.md (commit 8af5f5c0e9197078651f219b6aa14c058f60b89b). Matrix updated to reflect existing capture without promotion.

## Continuation 253 — CHL Chile BCCh Q3-release Q2 portfolio net revision / vintage boundary (2026-11-26)
- Preflight re-read current Ledger, Queue, Registry, 63-country matrix, Library Mother File 1–53 and CHL C160/C161. Skipped prior BDE monthly extraction and closed credential-gated API route.
- New BCCh Q3-2026 report (18-Nov) states Q2 BOP was revised. Q2 portfolio net now USD +154m vs +299m in prior Q2 release (-USD145m). Revision Table 3 gives total financial-account assets/liabilities only, not portfolio A/L legs.
- Prior BDE Q2 monthly legs +5,098.91 / +5,397.51 USDm remain earlier-vintage source-page observations; no current-vintage gross A/L pair or raw export/hash captured. Do not back-solve from net or total financial-account legs.
- CHL remains DATA_CAPTURED / PARTIAL / NOT PASS; vintage PENDING; aggregate NOT_AUTHORIZED. Report docs/GCR_CHILE_CHL_Q2_2026_BCCH_Q3_RELEASE_PORTFOLIO_NET_REVISION_AND_VINTAGE_BOUNDARY_CONTINUATION253_20261126.md; commit 02c7ff97ea91d09423ec1a30c9e589aa016a3ec2.
- Reopen only on an authorized public BDE export or distinct official export with both Q2 portfolio legs, series IDs, vintage metadata and raw bytes/hash. ₹0; no IMF re-query/cohort rebuild; production unchanged; UNKNOWN never PASS.


## Continuation 254 — MEX Mexico later IMF archive inventory / vintage bridge boundary (2026-11-26)
- Preflight re-read current Ledger, Queue, Registry, 63-country matrix, Library Mother File 1–53, MEX C137/C208/C246 and archived IMF panel/receipt files. Skipped accepted numeric checks and Banxico Q3 extraction; no IMF query/cohort rebuild.
- C246's open action was to check for an already archived later IMF vintage. The only MEX exact-key raw receipt located is 19-Nov-2026 06:45:19 UTC in `docs/evidence/imf_bop_emde_20261119/`; bounded GitHub and Library searches found no later MEX IMF snapshot/artifact. Absence is limited to the searched repository/Library records.
- Existing IMF rows/hashes and C246 comparison reused. Banxico Q2 assets revised +543m (8,937→9,480 USDm), liabilities unchanged at 10,561m; no later IMF receipt or observation-specific Banxico revision ID available to prove same vintage. MEX asset REVIEW, liability PASS, vintage PENDING, PARTIAL / NOT PASS, aggregate NOT_AUTHORIZED.
- Report docs/GCR_MEXICO_MEX_Q2_2026_IMF_LATER_ARCHIVE_INVENTORY_AND_VINTAGE_BRIDGE_BOUNDARY_CONTINUATION254_20261126.md; commit ab937972f13098af06f4a25e35e47f0f7d3f35a0. Matrix note/evidence_ref updated only. No IMF re-query/cohort rebuild; ₹0; production unchanged; UNKNOWN never PASS.


## Continuation 255 — ZAF South Africa SARB EXCX135D daily FX Q2 coverage / access boundary (2026-11-26)
- Re-read current Ledger, Queue, Registry, matrix, Library Mother File 1–53, and C127/C215. Skipped all prior IMF/SARB PDF/OECD arithmetic.
- Official OpenAPI confirms EXCX135D = Rand per US Dollar and documents daily historical and date-bounded observations endpoints. Description: weighted average of banks' daily rates at approximately 10:30 am.
- No-date endpoint exposes 24 visible observations; only three Q2 dates (1, 2, 7-Apr) in that response; no May/June. Date-bounded Q2 route inaccessible through current retrieval channel; daily snapshot shows 7-Aug-2026 but is not Q2 history. No raw Q2 payload/hash captured.
- No Q2 mean/conversion performed; BOP conversion convention NOT_ESTABLISHED. ZAF asset REVIEW; liability PASS retained; vintage PENDING; PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Report docs/GCR_SOUTH_AFRICA_ZAF_Q2_2026_SARB_EXCX135D_DAILY_SERIES_Q2_COVERAGE_AND_HISTORICAL_ENDPOINT_ACCESS_BOUNDARY_CONTINUATION255_20261126.md; commit 81d155fe62f823d317c6d678f2f3bead446efd8e.
- Reopen only on complete official Q2 daily export with provenance and SARB-specific BOP conversion method. ₹0; no IMF re-query/cohort rebuild; production unchanged; UNKNOWN never PASS.


## Continuation 256 — CPV Cabo Verde BCV updated BOP statistical-table locator / XLS access boundary (2026-11-26)
- Re-read current Ledger, Queue, Registry, fixed cohort matrix, Library Mother File and C213/C214. Skipped PASS methodology/sign work, IMF query/cohort rebuild and old failed XLS/XLSX retrieval.
- New official BCV BOP page indexed 17-Nov-2026 lists an XLS document covering Q1-2012–Q2-2026. The actual attachment href/filename/MIME/bytes are not exposed; page retrieval returned cache miss/timeout. This is locator discovery only, not raw capture or proof of separate portfolio legs.
- CPV remains SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. Report docs/GCR_CABO_VERDE_CPV_Q2_2026_BCV_UPDATED_BOP_STATISTICAL_TABLE_LOCATOR_AND_XLS_ACCESS_BOUNDARY_CONTINUATION256_20261126.md (commit 47c8575c83f201653b7da3be67288547fa1d3e27). Next: resolve/capture the actual XLS through a supported byte route; if it maps to the old C153 fingerprint, do not retry. ₹0; no IMF re-query/cohort rebuild; production unchanged; UNKNOWN never PASS.


## Continuation 257 — UKR Ukraine NBU IIP transaction ↔ BOP financial-account semantic bridge (2026-11-26)
- Re-read current Ledger, Queue, Registry, matrix, Library Mother File and UKR C120/C134/C135. Skipped C134's accepted Q2 transaction extraction and exact IMF numeric comparison.
- Official NBU BPM6 methodology says IIP uses the same data sources as BOP financial-account compilation; IIP component rows correspond to BOP financial-account structure; the transaction column is financial-account transaction results, separated from valuation/FX/other changes. This closes the formal transaction-column semantic mapping.
- C134 +159m asset / +34m liability transaction legs and archived IMF comparisons reused; both numerical gates PASS. NBU Q2 IIP document last updated 23-Sep-2026; current changes notice covers revisions through Q1-2026 and does not establish Q2 same-vintage identity. UKR asset/liability PASS; vintage PENDING; full NO; aggregate NOT_AUTHORIZED.
- Report docs/GCR_UKRAINE_UKR_Q2_2026_NBU_IIP_TRANSACTION_TO_BOP_FINANCIAL_ACCOUNT_METHOD_BRIDGE_CONTINUATION257_20261126.md (commit 36b77c6e189a53d1616a236a8aef49e5c2a467b3). Next: only new Q2-specific official revision/version bridge; no stale BOP PDF, IIP re-extraction, IMF re-query or cohort rebuild. ₹0; production unchanged; UNKNOWN never PASS.


## Continuation 258 — UKR Ukraine NBU Q2-2026 official revision / vintage recheck (2026-11-26)
- Reused C134 separate Q2 portfolio transaction legs (+USD159m assets / +USD34m liabilities), exact archived IMF numeric comparisons and C257 official IIP-to-BOP methodology bridge; no repeat extraction or IMF query.
- Current official NBU Q2 IIP PDF still states last update 23-Sep-2026. Its displayed revision note does not identify Q2-2026 portfolio transaction revisions. The Changes_ES.pdf and external-sector page returned 403 in this retrieval channel; bounded official-domain searches surfaced no new observation-specific Q2 revision/version ID. Do not interpret this as proof of no revision.
- UKR numeric/semantic gates remain PASS; vintage PENDING / NOT_ESTABLISHED; full_pass NO; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_UKRAINE_UKR_Q2_2026_NBU_OFFICIAL_REVISION_VINTAGE_RECHECK_CONTINUATION258_20261126.md; report commit 77eeab7e188bbda9e110c7f8ae18b7c308805b6a. Reopen only on a new official Q2-specific revision/version artifact or later official release with observation-level vintage bridge. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 259 — MNE Montenegro CBCG Bulletin 10/2026 table-annotation boundary (2026-11-26)
- New official issue-level route inspected: CBCG Bulletin 10/2026 PDF, printed page 55, shows Tables 5.1–5.4 "download tables" anchor. Its attachment/annotation target is not exposed by the current PDF retrieval surface. Bulletin states data are preliminary and may be corrected; methodology confirms BPM6 quarterly EUR reporting and transaction-day/monthly-average/period-end FX conventions.
- The current official BOP page updated 19-Nov resolves BPM6 download to the exact same `bop_sep_2026.zip` URL already fingerprinted/closed in C250; no retry. No new Q2 portfolio A/L bytes, values, raw hash or vintage evidence.
- MNE remains BLOCKED / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_10_2026_TABLE_ANNOTATION_AND_PRELIMINARY_VINTAGE_BOUNDARY_CONTINUATION259_20261126.md; report commit 63dc9b93dccc553e8e0f77cfe0ee72fafef1f88c. Reopen only on a supported annotation extraction or genuinely distinct official export/API. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.

- C259 matrix evidence-link reconciliation: MNE latest-evidence/evidence_ref now points to C259; 30-column row verified; all gates remain BLOCKED / NOT_CAPTURED / UNKNOWN as before; no admission promotion. Matrix commit 627add7c79f92effc7f5a21b4d9e64cdab53564d; blob 7ba199d908e441b0e3bc39cd8a35822d23576e4d.


## Continuation 260 — CPV exact XLS route identity / duplicate closure (2026-11-26)
- Current BCV BOP page's Q1-2012–Q2-2026 XLS link was followed; exact href matches C153 official XLS URL byte-for-byte. Reader returned HTTP 400 unsupported application/vnd.ms-excel. C153 also records a failed direct-byte route; no retry made.
- This closes C256's unresolved attachment identity, not the workbook-data gate. No bytes, schema, Q2 portfolio A/L, hash or vintage captured. CPV remains SOURCE_FOUND / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_CABO_VERDE_CPV_Q2_2026_BCV_EXACT_XLS_ATTACHMENT_DUPLICATE_ROUTE_CLOSURE_CONTINUATION260_20261126.md; report commit 44c6004361efc7a7fd28e2f28ff7c6eab5cc9603. Matrix evidence_ref linked to C260; all gates unchanged. Reopen only on genuinely distinct official BCV API/export/file version or supported byte route not used in C153. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## Continuation 261 — GEO scheduled Q3 publication trigger (2026-11-26)
- The NBG official Advance Release Calendar places the Q3-2026 Balance of Payments release on 30-Nov-2026 (November column); as of 26-Nov this is not yet due. NBG's official Data Revision Policy says preliminary data are regularly revised upon the next-period release and extraordinary revisions may be notified publicly.
- This is a dated external trigger, not Q2 data capture or a resolved vintage/methodology bridge. GEO remains SOURCE_FOUND / PARTIAL / NOT PASS; separate Q2 portfolio A/L NOT_CAPTURED; BPM5/BPM6 conflict unresolved; vintage UNKNOWN; aggregate NOT_AUTHORIZED.
- Reopen only after 30-Nov if the Q3 release is actually published and includes Q2 separate portfolio A/L revisions plus methodology and vintage details. Do not repeat C154/C223 pages or stale NSDP values.
- Detail: `docs/GCR_GEORGIA_GEO_Q2_2026_NBG_Q3_RELEASE_CALENDAR_AND_REVISION_TRIGGER_RECHECK_CONTINUATION261_20261126.md`; report commit `5f37661b9378a46518356dff8a14d3da2f28b9ac`. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 262 — WSM Samoa official Q2-2026 dual-leg capture (2026-11-26)
- The official CBS Quarterly Bulletin index now directly lists September 2026 as latest (updated 19-Nov); this supersedes C243's then-current direct-page state that only June 2026 was listed. The exact official September PDF is `https://cbs.gov.ws/media/Quarterly-Bulletin---September-2026.pdf`.
- Table B-1, printed p.35 / PDF p.38, 2026-II (Q2-2026), Tala million, BPM6: portfolio assets +9.5, liabilities +0.2, net +9.3; internal arithmetic reconciles. Q1 June-bulletin work was not repeated.
- Existing IMF raw Q2 rows reused (asset 3499391.164998622, liability 72224.22595641938; USD, SCALE=6); no IMF query, no FX conversion, no numeric residual and no same-vintage claim.
- PDF raw bytes/local SHA-256 could not be downloaded in current retrieval path. WSM matrix now DATA_CAPTURED; asset/liability REVIEW; vintage UNKNOWN; full_pass NO; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_SAMOA_WSM_Q2_2026_CBS_SEPTEMBER_2026_BULLETIN_TABLE_B1_DUAL_LEG_CAPTURE_CONTINUATION262_20261126.md`; report commit `9844972ddad36175a2c392bf87d1f165e97759e4`; matrix commit `cc12d52820b6ca2a4f6cf117b78375c564ccde58`.
- Next: official byte/hash capture and defensible Tala/USD transaction conversion plus same-vintage bridge. No unsupported FX or production change; ₹0; UNKNOWN never PASS.


## Continuation 263 — SRB Serbia September 2026 bulletin monthly dual-leg capture (2026-11-26)
- A distinct official NBS September 2026 Statistical Bulletin PDF supersedes the closed July-PDF route as a new issue. Table 2.3 is BPM6, EUR million, preliminary; data available until 17-Sep-2026.
- Monthly Apr/May/Jun 2026 portfolio assets +149/−25/+124 EURm; liabilities −19/+3,932/+199 EURm; net +168/−3,957/−75 EURm. Quarterly sums assets +248, liabilities +4,112, net −3,864 EURm; arithmetic reconciles.
- Existing IMF Q2 rows reused; no re-query. EUR/USD conversion and same-vintage bridge unresolved. SRB remains DATA_CAPTURED / PARTIAL / NOT PASS; asset/liability REVIEW; vintage PENDING; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_SERBIA_SRB_Q2_2026_NBS_SEPTEMBER_2026_BULLETIN_TABLE_2_3_MONTHLY_DUAL_LEG_CAPTURE_CONTINUATION263_20261126.md`; report commit 49f163b8b8a8477240060fc2b16f255314eda935; matrix commit 3dcc6132e83dbd8986796212bea09c3350f6fb81.
- Next: establish official NBS transaction-period EUR/USD conversion and same-vintage/revision metadata. Do not repeat C233 July route, query IMF, rebuild cohort or change production.


## Continuation 264 — CHN China SAFE post-publication Q3 revision / sign-vintage recheck (2026-11-26)
- SAFE's 13-Nov Q3 preliminary BOP release was checked against the C247 Q2 capture. It exposes Q3 and first-three-quarters aggregates, not a distinct revised Q2 portfolio A/L pair; cumulative subtraction/back-solving is rejected.
- SAFE's 29-Sep Q2 table remains rounded USD100m: portfolio assets -488, liabilities +433, net -55; BPM6; credit positive/debit negative; balances are credit plus debit. Archived IMF rows remain +48,794.459m assets and +43,286.601m liabilities. Asset sign crosswalk is still REVIEW; liability numeric PASS retained; same-vintage PENDING; detailed XLSX/raw hash absent.
- CHN remains DATA_CAPTURED / PARTIAL / NOT PASS; FULL_PASS=NO; aggregate NOT_AUTHORIZED. Report: docs/GCR_CHINA_CHN_Q2_2026_SAFE_POSTPUBLICATION_Q3_REVISION_AND_SIGN_VINTAGE_RECHECK_CONTINUATION264_20261126.md (commit 264e9044d0e9328056feda3fd98c8f1e91b8c754).
- Next: only a distinct supported SAFE Q2 detailed machine-readable export with unrounded portfolio A/L, sign definitions and vintage metadata. No IMF re-query/cohort rebuild, repeated failed route or production change.


## Continuation 265 — SRB Serbia NBS transaction-date FX / sign methodology and vintage boundary (2026-11-26)
- Official NBS Explanatory Notes confirm BPM6 EURm/USDm dissemination; conversion at official NBS middle rate on each transaction date; assets/liabilities increase positive, decrease negative; net = assets − liabilities. Methodology/sign semantics PASS only; quarterly EUR aggregate cannot be converted using an unsupported quarter-average rate.
- Official current monthly and detailed XLS routes are exposed on the NBS BOP page but return HTTP 400 unsupported Excel MIME in this retrieval channel; no workbook bytes, schema, USD Q2 A/L or hash captured. NBS 18-Nov September report gives Jan–Sep portfolio net EUR4.4bn, not Q2 separate A/L or revision metadata.
- SRB asset/liability remain REVIEW; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. Report `docs/GCR_SERBIA_SRB_Q2_2026_NBS_TRANSACTION_DATE_FX_AND_SIGN_METHODOLOGY_VINTAGE_BOUNDARY_CONTINUATION265_20261126.md` commit `9bc2128c3a56cecf749d8a18b02f4e22197a3ed5`.
- Next: supported official USD Q2 workbook or transaction-level conversion evidence and Q2-specific revision/vintage bridge. No IMF re-query/cohort rebuild or production change.


## Continuation 266 — TZA Tanzania Bank of Tanzania Q2-2026 portfolio net-only boundary (2026-11-26)
- New official September-2026 Statistical Bulletin, Table 6.1, USDm: Q2-2026 portfolio investment net = -14.0. No separate portfolio A/L; adjacent Assets/Liabilities rows belong to Other Investment and cannot be substituted.
- TZA remains SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. Reopen only on distinct official detailed portfolio A/L export with Q2 period and vintage metadata. Do not repeat this net-only table extraction.
- Detail: docs/GCR_TANZANIA_TZA_Q2_2026_BOT_SEPTEMBER_2026_STATISTICAL_BULLETIN_PORTFOLIO_NET_ONLY_BOUNDARY_CONTINUATION266_20261126.md; report commit e7ee982ada8a6b2624028e2aef466ed51f310765. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## Continuation 267 — GCR progress denominator reconciliation (2026-11-26)
- Historical Overlay V1 62.5% was 5/8 equal-weight milestone count, not whole-project weighted completion; M6 was documented 20%, M7 0%, M8 0% at that historical checkpoint.
- Current 63-country national-source capture is 29/63 = 46.03% only; SOURCE_FOUND 14, BLOCKED 20, FULL_PASS 0. Not an overall GCR score.
- Latest Mother File Macro-Geo P0 remains 6/8, strict hard gate BLOCKED. Overall GCR completion must be labelled NOT_COMPUTABLE/NOT_CERTIFIED until all milestone gates are re-audited.
- C267 report: docs/GCR_PROGRESS_BASELINE_RECONCILIATION_8_MILESTONE_VS_63_COUNTRY_CAPTURE_CONTINUATION267_20261126.md; commit bfcaef37166002e34614d0bc8caaea4119136368. Next focus: Milestone 6 permitted official source acquisition; no closed-route repeats, no terms bypass, no production change.


## GCR Continuation 268 — FBIL USD/INR public archive/export access boundary (26-Nov-2026)
- Re-read current Ledger, Priority Queue, Historical Registry, fixed 63-country matrix, C267 progress-baseline report and Library Mother File addenda 55–57. Selected unfinished Milestone 6 (Global Macro Data Ingestion); no repeat of prior RBI form/NSDL terms route attempts, IMF query or cohort rebuild.
- Fresh official FBIL homepage inspection confirms publicly rendered INR/1 USD reference-rate rows, but no documented complete historical daily export/API, schema, full date coverage, raw bytes or SHA-256 was exposed. Homepage displays a Terms of Use and Subscription Disclaimer notice; actual reuse/archival permission was not established.
- FBIL official 11-Jun-2018 methodology: actual spot USD/INR transactions during 11:30–12:30 Mumbai window; random 15-minute sample, >=10 transactions and USD25m threshold, +/-3SD filter, volume-weighted average; fallback polled quotes; published around 13:30 on Mumbai business days. This is benchmark data, not OHLC/DXY/carry.
- NSE/SEBI data-sharing list identifies FII/FPI & DII exchange trading activity as first-basket research data; separate NSE research page states research access is restricted to accredited academic institutions/recognized research organizations/think tanks and non-commercial research. No project eligibility assumed; do not substitute provisional exchange activity for final depository FPI.
- USD/INR remains BLOCKED/UNKNOWN; no raw daily archive or terms clearance; no collector code, workflow, or source-coverage change. Detail: docs/GCR_FBIL_USDINR_PUBLIC_REFERENCE_RATE_ARCHIVE_EXPORT_ACCESS_BOUNDARY_CONTINUATION268_20261126.md; report commit 6ebf881cd6bf72b503406c92e31612d8b566a989. ₹0; UNKNOWN never PASS; production unchanged.


## GCR Continuation 269 — Milestone 6 next-action precondition (26-Nov-2026)
- Current C268 FBIL route remains BLOCKED/UNKNOWN; H.10/FRED route and equivalence reports already exist and are not repeated; NSDL/CDSL FPI/DII archive terms/export/schema/coverage are not established and no terms bypass is permitted. UKR C258 vintage is still pending with no new Q2-specific revision evidence. GEO C261 next external trigger is 30-Nov-2026 and is not yet due.
- No new raw source payload, schema, hash, vintage or permission captured; no source promotion. Macro-Geo P0 remains 6/8, USD/INR disconnected, FPI/DII insufficient, strict hard gate BLOCKED, candidate_release_allowed=false. Overall GCR NOT_COMPUTABLE/NOT_CERTIFIED.
- Detail: docs/GCR_CONTINUATION269_MILESTONE6_NEXT_ACTION_PRECONDITION_AND_NO_DUPLICATE_ROUTE_DECISION_20261126.md; commit adeee1a2a8ab820cbe94ffcf9c768b4fdd2d91f8. Resume only on distinct permitted export/permission evidence or the GEO publication trigger. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS; production unchanged.


## GCR Continuation 270 — Mexico Q2-2026 Banxico Q3-release revision / vintage recheck (26-Nov-2026)
- New official Banxico Q3-2026 BOP release published 25-Nov-2026 (Cuadro 3) reports Q2 portfolio assets +USD9,480m and liabilities +USD10,561m; portfolio balance -USD1,082m. Prior 25-Aug Q2 release reported assets +USD8,937m and liabilities +USD10,561m. Q2 asset changed +USD543m; liability unchanged. Published balance differs from A-B by USD1m, consistent with whole-million rounding note.
- Reused IMF receipt 44474458684 / artifact 14505009889 (19-Nov): A_NFA_T +8,937.255098 USDm; L_NIL_T +10,561.285114 USDm. New Banxico Q3-release Q2 asset residual -542.744902 USDm (REVIEW / NOT MATCHED); liability residual +0.285114 USDm (PASS at ±0.5). IMF receipt predates new Banxico release; same-vintage not established. Revision cause/observation-level revision ID not established.
- MEX remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_Q3_RELEASE_REVISION_VINTAGE_RECHECK_CONTINUATION270_20261126.md; report commit d65bcb9cd08485ab4271f6a9dfef65ef8bc24609. Next: official observation-level revision/version bridge only; no repeat August extraction, IMF GET, cohort rebuild or IIP substitution. ₹0; UNKNOWN never PASS; production unchanged.


## Continuation 271 — MEX official SIE version-route follow-up (2026-11-27)
- Rank 1 (63-country national-source validation) remains active. MEX C271 adds an official SIE CA737 Q2 transaction cross-check: portfolio assets +USD9,480m and liabilities +USD10,561m, same as C270 Q3 BOP values. This is corroboration only; no new gate promotion.
- New distinct route fingerprint: Banxico SIE API per-series versions metadata, GET /v1/series/{idSeries}/versiones and version data route. Exact series IDs and observation-level payload NOT_CAPTURED; no API call or raw capture.
- MEX remains PARTIAL / NOT PASS; asset REVIEW / NOT MATCHED vs archived IMF; liability numeric PASS; vintage PENDING; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_SIE_CA737_IIP_TRANSACTION_CROSSCHECK_AND_SERIES_VERSION_API_ROUTE_CONTINUATION271_20261127.md; commit 920e98a09fa43f4c0dda093b4845977a1c0ef01d.
- Next exact action: ground parent series IDs from official SIE metadata and test the versions route; do not guess IDs, repeat PDF extraction, query IMF, or rebuild cohort.


## Continuation 272 — MEX Banxico SIE exact-series / revision-vintage gate (2026-11-27)
- CA737 and CE174 current Q2-2026 portfolio A/L both display +9,480 / +10,561 USDm; net -1,082. This corroborates the current pair, not its historical vintage transition.
- SIE metadata endpoint GET /v1/series/{idSeries} requires a token. Versioned-series route is documented, but exact asset/liability IDs and observation-level version history NOT_CAPTURED. No token accessed/stored.
- MEX remains asset REVIEW, liability PASS (carried), same-vintage PENDING, PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Reopen only with authorized exact series IDs plus official /versiones response and Q2 observation-level historical versions. Do not re-query IMF, rebuild cohort, guess IDs or treat +543m as proven revision.
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_SIE_SERIES_ID_AND_REVISION_VINTAGE_ACCESS_GATE_CONTINUATION272_20261127.md; report commit f0b33ea547bf90771c6c39753a17ce7081aec8ab. ₹0; no production/workflow change; UNKNOWN never PASS.


## Continuation 273 — MEX evidence-ref correction / next GEO release trigger (2026-11-27)
- C272 MEX report is now the matrix's latest evidence_ref; no gate promoted. MEX remains DATA_CAPTURED, asset REVIEW, liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED.
- NGA current official CBN Q2 revised PDF surface repeats the exact source URL and values already used in NGA report; assets USD0.70bn, liabilities USD7.09bn; prior PDF SHA-256 b77c0066385cac4bb3bcbe150321c8da28da7d76c91b78423808a31deaea4cf9. No new vintage bridge; do not repeat comparison.
- Next rank-1 external trigger is GEO NBG Q3-2026 BOP release scheduled 30-Nov-2026 per C261. Wait until publication; inspect only for Q2 separate A/L revision, BPM5/BPM6 bridge and observation-specific vintage. Do not repeat current calendar/Q2 checks.
- Detail: docs/GCR_CONTINUATION273_MEX_MATRIX_EVIDENCE_REF_RECONCILIATION_AND_GEO_RELEASE_TRIGGER_HANDOVER_20261127.md; report commit 5797fcd1d2dc58f3f8305ad4588725ed9274051d. No IMF re-query/cohort rebuild, workflow or production change; ₹0; UNKNOWN never PASS.

- C273 matrix serialization QA addendum: corrected CPV's pre-existing unquoted comma by quoting only its descriptive note; MEX evidence_ref points to C272. Final CSV read-back confirms 63 rows, 63 unique codes, 30 columns per row; no country gates changed. Matrix commit 6bbb2eb094a72343dea6307fcaf4db9e069bb4b0.


## Continuation 274 — Macro-Geo archive report contract regression (2026-11-27)
| Priority | Work | Status | Next action / duplicate prevention |
|---|---|---|---|
| P0 | Run #45038111510 Step 9 producer/consumer schema defect | Root cause VERIFIED; code fix and AST test already committed; dedicated 5-minute regression workflow added on audit branch (commit 12cce4a15fdf9defa099fc17fa1675e2972505ee); execution NOT_VERIFIED. | Verify run + JSON artifact. Do not repeat code patch. After regression PASS, separately authorize bounded recovery using Run #398 artifact; do not re-acquire NSE raw history. |
| GEO | NBG Q3-2026 BOP trigger | Scheduled 30-Nov-2026; not yet due on 27-Nov. | Inspect only after publication for Q2 separate A/L revision, BPM5/BPM6 bridge and observation-specific vintage. |
- Detail: docs/GCR_CONTINUATION274_MACRO_GEO_ARCHIVE_REPORT_CONTRACT_REGRESSION_ISOLATED_VERIFICATION_20261127.md; commit 7579afc4cde9ca4482aa997d5912501949701d42. P0 collection/hard gate remains BLOCKED; candidate_release_allowed=false. ₹0; no IMF re-query/cohort rebuild/production changes; UNKNOWN never PASS.


## Continuation 275 — regression dispatch access boundary (2026-11-27)
- C274's dedicated isolated regression workflow was read back on existing branch `audit/prospective-selector-tracking`; `workflow_dispatch` is configured, timeout is 5 minutes, pytest-only scope.
- No general workflow-run list or workflow-dispatch action is exposed by the connected GitHub tool surface. The PR-only commit-run lookup returned empty and cannot establish absence of a push run; empty commit status is not PASS.
- Regression execution and JSON artifact remain NOT_VERIFIED / PENDING. No duplicate code patch, data collection or full recovery.
- Next: user/authorized operator manually dispatches from GitHub Actions and supplies run URL/ID. Require successful test step + JSON artifact read-back, then separately consider Run #398 bounded recovery. Macro-Geo remains BLOCKED; candidate release false.
- Detail: `docs/GCR_CONTINUATION275_ISOLATED_REGRESSION_DISPATCH_ACCESS_BOUNDARY_20261127.md`. ₹0; UNKNOWN never PASS; production unchanged.


## Continuation 277 — P0 regression gate status (27-Nov-2026)
| Priority | Work | Status | Next action / duplicate prevention |
|---|---|---|---|
| P0 | C274 isolated archive-contract regression | Workflow config verified (5-minute pytest-only); actual run, job, artifact and JSON NOT_VERIFIED / PENDING. | User/authorized operator manually dispatches on `audit/prospective-selector-tracking` and supplies Run URL/ID. Do not repeat code patch/workflow creation. |
| P0 | Macro-Geo recovery | BLOCKED pending regression PASS. | Only then separately consider bounded recovery from retained Run #398 artifact #14757294944; no NSE raw re-acquisition. |
- Library export: newer Phase-4 non-image 51/2 and Phase-5 image 106/216 are filename+size presence only; Phase-6 216-row checklist generation PASS, payload recovery NOT_DONE. Manifest/.dat identity UNKNOWN. Do not repeat these audits or duplicate Library files.
- Detail: `docs/GCR_CONTINUATION277_PART7_REGRESSION_GATE_AND_EXPORT_SCOPE_RECHECK_20261127.md`; ₹0; UNKNOWN never PASS.


## Continuation 278 — P0 regression gate closed; next dependency handoff (27-Nov-2026)
| Priority | Work | Status | Next action / duplicate prevention |
|---|---|---|---|
| P0 | C274 isolated archive-contract regression | PASS: Run `45946811444`, job `140333274465`, pytest 1 passed; artifact `15174937795`, ZIP SHA-256 `0175914054f725206d0862771277f04c300da085f509a50a1900ba34d0e8b732`; JSON read-back `status=PASS`. | Closed. Do not rerun absent code change. |
| P0 | Macro-Geo audit-only recovery | BLOCKED / NOT_YET_EXECUTED; regression prerequisite now met. | Next dependency: separately authorized <=10-minute recovery using retained Run #398 artifact `14757294944`; no NSE raw re-acquisition. Stop if required inputs are missing. |
| GCR | Strict hard gate | BLOCKED / NOT_AUTHORIZED; candidate release false. | No downstream event study/weights/production integration until P0 sources and all gates pass. |
- C278 detail: `docs/GCR_CONTINUATION278_PART8_ARCHIVE_CONTRACT_REGRESSION_EXECUTION_AND_ARTIFACT_VERIFICATION_20261127.md`; report commit `81a1399de9c70248fffbe32309de4d6651c8e471`. ₹0; UNKNOWN never PASS.

## Continuation 279 — source-ingestion blockers narrowed (27-Nov-2026)
| Priority | Work | Status | Next action / duplicate prevention |
|---|---|---|---|
| P0 | USD/INR | Official RBI date-range Excel UI confirmed; export request/raw bytes/schema not captured; BLOCKED / UNKNOWN. | Capture official RBI workbook through auditable browser session; no third-party compiled data. |
| P0 | FPI/DII | NSDL FPI and DII archive routes confirmed, but displayed terms prohibit reproduction/redistribution/transmission; reuse permission not established. | Do not automate/archive absent compatible permission. Find a distinct official source with compatible reuse terms; keep FPI and DII separate. |
| P0 | Archive-contract regression | C278 PASS; closed. | Do not rerun absent code change. |
| GCR | Strict hard gate | BLOCKED; candidate release false. | Do not promote until source coverage and downstream gates genuinely pass. |
- C279: `docs/GCR_CONTINUATION279_PART9_OFFICIAL_SOURCE_INGESTION_FEASIBILITY_GATE_20261127.md`; commit `1e5ee240805bef6dd03a6f7e346c85600e6526bd`. ₹0; UNKNOWN never PASS.

## Continuation 280 — updated dependency queue (27-Nov-2026)
| Rank | Work package | Current state | Next action / duplicate prevention |
|---:|---|---|---|
| P0 | USD/INR official daily benchmark | FBIL source family and historical-availability statement confirmed by IMF metadata; exact official export request/workbook bytes/schema/hash not captured; BLOCKED / UNKNOWN. | Obtain original official RBI/FBIL USD historical workbook from user/authorized operator; then validate >=60 distinct dates over >=90 days and hash. Do not use third-party compiled datasets. |
| P0 | FPI/DII | NSDL archive reuse terms unresolved/prohibit reproduction, redistribution and transmission on inspected page; BLOCKED / NOT_ADMISSIBLE for automated archival absent permission. | Find a distinct official source with compatible terms; preserve FPI and DII as separate series. |
| P0 | C278 archive-contract regression | PASS and closed. | Do not rerun absent code change. |
| GCR | Strict hard gate | BLOCKED; candidate_release_allowed=false; overall NOT_COMPUTABLE / NOT_CERTIFIED. | No downstream formula/backtest/production integration until upstream P0 gates pass. |
- C280 report: `docs/GCR_CONTINUATION280_PART10_OFFICIAL_USDINR_HISTORICAL_SOURCE_VERIFICATION_20261127.md`; commit `203b45f333ddc9da1a9147de5d0d14983d0b74b1`. ₹0; UNKNOWN never PASS.


## Continuation 283 — USD/INR coverage adjudication (27-Nov-2026)
| Priority | Work package | Current state | Next action / duplicate prevention |
|---|---|---|---|
| P0 | RBI/FBIL USD-INR reference-rate history | BankWise raw payload integrity/table QA PASS, but 1,119 observations have a 1,358-day hole (24-Jul-2018 to 12-Apr-2022; 969 intervening weekdays); no 2019–2021 rows. Full continuity FAIL; full-history ingestion BLOCKED / UNKNOWN. | Obtain complete original daily FBIL series from an official, executable route. Preserve current BankWise as partial raw extract; do not overwrite/re-upload or repeat the same RBI form extraction. Then apply authoritative Mumbai holiday calendar and classify missing sessions. |
| P0 | FPI/DII | Separate C279/C280 permission/source blocker remains unresolved. | Find a distinct official compatible source; preserve FPI and DII separately; no NSDL terms circumvention or NSE/CDSL substitution. |
| P0 | C278 archive-contract regression | PASS and closed. | Do not rerun absent code change. |
| GCR | Strict hard gate | BLOCKED; candidate_release_allowed=false; overall NOT_COMPUTABLE / NOT_CERTIFIED. | No downstream event study, weight tuning, or production integration until upstream P0 gates pass. |
- Detail: `docs/GCR_CONTINUATION283_PART3_RBI_USDINR_CALENDAR_GAP_AUDIT_20261127.md`. ₹0; UNKNOWN never PASS.

- Official route discovery addendum: FBIL production homepage still provides recent rows only in inspected page representation; UAT details-gated Excel/CSV interface is candidate-only and NOT_ACCEPTED. No form submission or personal details; fee-liable use-license boundary must be reviewed. Full daily historical payload remains NOT_CAPTURED / BLOCKED. See C283 report.


## Continuation 284 — RBI daily reference-rate table scope adjudication (27-Nov-2026)
| Priority | Work package | Current state | Next action / duplicate prevention |
|---|---|---|---|
| P0 | USD/INR official daily reference fixing | RBI Tables 218/222/223 are official reference-rate observations, but inspected visible windows are only 24-Dec-2019–31-Jul-2020; 02-Jan-2023–28-Jul-2023; 01-Jan-2024–31-Jul-2024; 01-Jan-2025–31-Jul-2025; 01-Jan-2026–30-Jun-2026. Not a continuous 2018–2026 archive. | Keep as displayed-period cross-check only. Seek a genuinely documented official FBIL historical export or exact official RBI DBIE table/export. Do not re-run same RBI archive form attempt or claim full coverage. |
| P0 | BankWise historical series | 1,119 unique rows; raw integrity PASS; C283 gap 1,358 calendar days; full continuity FAIL; full ingestion BLOCKED/UNKNOWN. | Preserve partial original bytes; no merge until full raw source and calendar QA. |
| P0 | FPI/DII | Separate NSDL reuse/permission and CDSL historical-archive blockers remain. | Find a distinct official source with compatible terms; keep FPI and DII separate; no NSE/CDSL substitution. |
| GCR | Strict hard gate | BLOCKED; candidate_release_allowed=false; overall NOT_COMPUTABLE / NOT_CERTIFIED. | No downstream event study, weight tuning or production integration until upstream P0 gates pass. |
- Detail: `docs/GCR_CONTINUATION284_PART4_RBI_REFERENCE_RATE_PUBLICATION_SCOPE_AUDIT_20261127.md`; commit `79f44c684a40c0e0c79ea515e217493cbcb7dbac`. ₹0; UNKNOWN never PASS.


## Continuation 285 — RBI DBIE daily interbank USD/INR source identity (27-Nov-2026)
| Priority | Work package | Current state | Next action / duplicate prevention |
|---|---|---|---|
| P0 | RBI DBIE daily interbank USD-vis-a-vis-INR | Official series existence PASS (RBI DBIE Brochure 2022); official DBIE portal/general reusable time-series capability PASS; exact table key/schema/export/raw bytes UNKNOWN / NOT_CAPTURED. | User/authorized operator inspect official DBIE Financial Market > Forex Market catalogue and export exact series from data.rbi.org.in; preserve original bytes/metadata/hash. Do not use prototype r691. |
| P0 | RBI/FBIL reference fixing | C283 full continuity FAIL; partial BankWise raw QA PASS; C284 displayed-period source scope only. | Preserve partial file; seek official complete historical export and holiday-calendar evidence; do not substitute interbank series. |
| P0 | FPI/DII | Separate permission/source blocker unresolved. | Find compatible official source; keep FPI and DII separate. |
| GCR | Strict hard gate | BLOCKED; candidate_release_allowed=false; overall NOT_COMPUTABLE / NOT_CERTIFIED. | No downstream event study, weight tuning or production integration until upstream P0 gates pass. |
- Detail: docs/GCR_CONTINUATION285_PART5_RBI_DBIE_INTERBANK_USDINR_IDENTITY_EXPORT_AUDIT_20261127.md. ₹0; UNKNOWN never PASS.


## Continuation 286 — official DBIE report-export fallback (28-Nov-2026)
| Priority | Work package | Current state | Next action / gate |
|---|---|---|---|
| P0 | RBI DBIE daily interbank USD/INR | Official report title/schema screenshot-confirmed (six fields; stated from Aug-2000). RBI export guide confirms report exports to Excel/PDF/Text/CSV. Original file not yet supplied; coverage/QA/hash not captured. | Export official report via Download > Excel > Reports > Forex Rates (Current Report) > Export; TXT Reports fallback if needed. QA original file before acceptance. |
| P0 | FBIL reference rate | Fetch repeatedly fails per user; this is not proof of server outage. Official page is reachable; reference-rate series remains distinct from interbank OHLC. | Avoid repeated large Fetch; keep separate and blocked until official historical payload is available. |
| GCR | Strict hard gate | BLOCKED; candidate_release_allowed=false; overall NOT_COMPUTABLE / NOT_CERTIFIED. | FPI/DII and FX source gates remain unresolved; no downstream release. |
- Third-party Dataful/RSI index references are discovery-only, not primary or merged. Detail: docs/GCR_CONTINUATION286_PART5B_OFFICIAL_DBIE_REPORT_EXPORT_FALLBACK_20261128.md.


## Continuation 287 — USD/INR alternative-source survey (28-Nov-2026)
| Work package | Evidence / state | Decision |
|---|---|---|
| Official RBI DBIE interbank OHLC | User screenshot confirms report schema; Library XLSX is 5,302 bytes and contains no observations. | Primary source still BLOCKED pending original full export. |
| RBI Reference Rate Archive | Official RBI page has USD selector, date range and Excel download. | Collect separately as reference-rate only; never substitute for interbank OHLC. |
| FBIL reference rate | Official public page, user Fetch stalls reported. | Reference-rate only; outage not proven. |
| Dataful | RBI-attributed secondary dataset; 6,331 rows/17-Nov indexed vs 6,308 rows/30-Oct page snapshot. | Discovery/cross-check only; metadata discrepancy. |
| Measure of India | RBI DBIE report 691 compilation, 2000-Aug to 2026-Jun; vintage 09-Oct; counts by series disclosed. | Secondary cross-check only; no original RBI bytes/hash. |
| RSI/DeepInsights | Indicator IB_FOREX_RT_RN, 31,191 indexed rows; dates unavailable. | Discovery only. |
| Zenodo/GitHub reference archive | RBI/FBIL reference rates, not OHLC. | Separate reference-rate cross-check only. |
- Detail: docs/GCR_CONTINUATION287_ALTERNATIVE_USDINR_SOURCE_SURVEY_20261128.md. No secondary data ingested.


## Continuation 288 — Library FX Clear Spot CSV intake audit (28-Nov-2026)
| Dataset | Observed evidence | Decision |
|---|---|---|
| Five Fx_Clear_Spot_Individual CSVs | 660,562 rows; 331 unique dates, 2025-01-01–2026-11-27; 4 transaction columns; SHA-256s in C288. | Raw readability/integrity PASS only. No publisher, pair, instrument ID, units or price semantics. |
| Duplicate integrity | 213,519 exact duplicate tuples combined; 1,048 common tuples across 2025-10-01 overlap; individual duplicate ratios 2.93%–94.01%. | BLOCKED pending documented duplicate policy/source export definition. |
| Price quality | 1,123 non-positive Trade Price rows in two 2025 files. | BLOCKED; do not calculate OHLC. |
| 2026 coverage | Monthly distinct dates fall to 5 in May, 3 in June, 7 in July, 1 in Aug, 1 in Sep, 0 in Oct and 1 in Nov. | Coverage NOT_ESTABLISHED. |
| RBI-named XLSX | 5,302 bytes; no observation rows. | Empty/incomplete report template; not accepted. |
- No new rows admitted to GCR. Detail: docs/GCR_CONTINUATION288_LIBRARY_FX_CLEAR_SPOT_CSV_INTAKE_AUDIT_20261128.md.


## C288 source provenance correction — CCIL FX-Clear (28-Nov-2026)
- Source identity is now SOURCE_CONFIRMED from user screenshot + official CCIL page: https://www.ccilindia.com/en/fx-clear. Exact scope: Forex Market > USD/INR > SPOT > Individual Trade Details > Download CSV; CCIL says FX Clear hosted at Clearcorp, spot rates in Rupees; max date range 182 days / 6 months.
- Do not confuse with RBI DBIE OHLC/reference-rate series or FBIL fixing series.
- Keep ingestion BLOCKED pending field semantics, duplicate policy, non-positive price reconciliation and coverage audit. 213,519 combined exact duplicates and 1,123 non-positive prices remain unresolved; late-2026 dates sparse.
- Next: reconcile all files to 182-day export windows and official transaction-field definitions; preserve raw files.


## Continuation 289 — RBI DBIE interbank forex TXT intake
| Work package | Evidence | Status / action |
|---|---|---|
| Raw RBI DBIE TXT | 348,819 bytes; SHA-256 in C289; six-column report header says RBI source. | Raw acquisition/readability PASS. |
| Historical rows | 6,330 unique dates, 08-Aug-2000–31-Jul-2026; no duplicate dates/records, malformed rows 0. | Historical capture PARTIAL; current through 28-Nov-2026 not achieved (latest 120 days old). |
| Missing rates | 206 affected rows; per-field missing counts Open199/High193/Low192/Close194/Reference49. | Calendar/publication status adjudication pending. |
| High/Low semantics | In 6,017/6,124 complete rows, labelled High < Low; possible systematic inversion unconfirmed. | BLOCKED; no silent swap. |
| Outlier | 21-Mar-2016 Open = 3,355.7300. | BLOCKED pending official correction evidence; no auto-drop. |
| Current tail | No Aug–Nov 2026 rows. | Obtain official current segment; no forward-fill. |
- Do not merge with CCIL transaction tape or FBIL fixing. Detailed QA: docs/GCR_CONTINUATION289_RBI_DBIE_DAILY_INTERBANK_FOREX_TXT_EXPORT_QA_20261128.md.


## Continuation 291 — Nigeria official cross-publication corroboration
| Work package | Evidence | Status / next action |
|---|---|---|
| Nigeria Q2-2026 portfolio A/L flows | CBN BOP Highlights and separate CBN Economic Report both show assets USD 0.70bn and liabilities USD 7.09bn; Q1 comparators also match. | Cross-publication corroboration PASS; no gate promotion. |
| Financial-account consistency | USD 12.58bn net acquisition of assets - USD 10.84bn net incurrence of liabilities = USD 1.74bn net lending. | Displayed-value arithmetic PASS. |
| Flow vs IIP stock | End-June IIP portfolio assets USD 6.51bn and liabilities USD 65.23bn are separately reported. | Concept separation PASS; never use IIP stocks as BOP flows. |
| IMF/CBN same-vintage bridge | Observation-level release/revision identifier not established. | VINTAGE_PENDING; Nigeria FULL_PASS=NO. |
- Detail: docs/GCR_CONTINUATION291_NIGERIA_CBN_CROSS_PUBLICATION_FLOW_STOCK_CORROBORATION_20261128.md. ₹0; no IMF re-query, no cohort rebuild, no production admission.


## C291 post-commit latest 63-country matrix read-back (28-Nov-2026)
- Re-fetched the current main-branch matrix CSV: `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`, blob SHA-1 `6daf8f9ea11d60fe94409b00fa777f39ebb5cbc6`.
- Recomputed across exactly 63 rows: current_stage DATA_CAPTURED 29; SOURCE_FOUND 14; BLOCKED 20; ASSET_PASS 17; LIABILITY_PASS 20; VINTAGE_PASS 0; FULL_PASS 0.
- Therefore 34 remain below DATA_CAPTURED (14 SOURCE_FOUND + 20 BLOCKED); all 63 remain short of FULL_PASS and aggregate remains NOT_AUTHORIZED.
- These counts supersede the earlier C201 snapshot (23 DATA_CAPTURED, 15 asset PASS, 15 liability PASS) for current status reporting. No matrix values or gates were changed in this read-back.
- Next priority remains evidence-backed vintage closure for already captured countries, alongside separately unblocking official-source capture; do not repeat accepted asset/liability comparisons.


## Continuation 292 — Nigeria IMF/CBN vintage semantics audit (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| Nigeria Q2-2026 vintage | Existing IMF raw A/L CSVs re-inspected; ACTION=R is SDMX message Replace instruction, not a statistical vintage flag; captured STATUS blank; no observation-level release/revision ID. CBN Q2 release explicitly provisional; C291 CBN cross-publication corroboration retained. | Semantics audit PASS; same-vintage NOT_ESTABLISHED; Nigeria remains VINTAGE_PENDING / FULL_PASS=NO. |
| Duplicate prevention | No IMF re-query, CBN re-download, cohort rebuild or repeated A/L arithmetic. | Closed; do not repeat. |
| Next evidence | Public official observation-level CBN release/revision ID and corresponding IMF first-release/last-update/receipt-vintage metadata. | If unavailable, retain PENDING; no inference from ACTION=R or retrieval timestamp. |
- Detail: docs/GCR_CONTINUATION292_NIGERIA_IMF_CBN_VINTAGE_ATTRIBUTE_SEMANTICS_AUDIT_20261128.md; commit 15b8cfb90d615793458b04a044ec818fff82c11e. ₹0; no production change; UNKNOWN never PASS.


## Continuation 293 — Kazakhstan NBK release-catalogue correction (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| 30-Oct NBK catalogue item | Official title is “Preliminary Estimate … for the 9 months of 2026”, distinct from 30-Sep “Balance of Payments … first half of 2026”. Corrects C145 misclassification; 9M file bytes/content/hash not captured. | Catalogue classification PASS; do not infer Q2 portfolio A/L from title or file size. |
| Revision policy | Official NBK BOP metadata: preliminary initial quarterly data, final at T+90; earlier quarters may be updated; revisions in October and April for two years prior. | Q2-2026 is revision-eligible; observation-specific Q2 portfolio revision and synchronized IMF vintage NOT_ESTABLISHED. |
| KAZ gates | C144/C145 dual-leg numeric PASS retained. | KAZ remains VINTAGE_PENDING / FULL_PASS=NO; no matrix change. |
| Next trigger | Official NBK catalogue lists next BOP publication 31-Dec-2026. | Inspect only new Q3/final release for separate Q2 A/L revisions and vintage metadata; no repeated arithmetic or IMF query. |
- Detail: docs/GCR_CONTINUATION293_KAZAKHSTAN_NBK_RELEASE_CATALOGUE_AND_VINTAGE_BOUNDARY_CORRECTION_20261128.md; commit d0ad87ded45a7adf4519ecbf6df17ffea3632a56. ₹0; UNKNOWN never PASS.


## Continuation 294 — GEO NBG Q3-2026 release-trigger pre-publication gate (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| Official NBG release date | Advance Release Calendar November BOP cell: “30 Q3/2026” | Trigger confirmed for 30-Nov-2026; future as of 28-Nov |
| Q2 portfolio asset/liability revision pair | No Q3 payload yet | NOT_CAPTURED; inspect separate legs only after publication |
| BPM5/BPM6 conflict and vintage | C261 conflict remains unresolved; no Q2-specific revision ID | PENDING / UNKNOWN; do not promote |
| Duplicate prevention | C261 Q2 page/NSDP/IMF checks not repeated | Closed until a new official release payload exists |
- Detail: docs/GCR_CONTINUATION294_GEORGIA_NBG_Q3_2026_RELEASE_TRIGGER_PREPUBLICATION_GATE_20261128.md; report commit 986bb67e86622e0bb99e91975aae5dcfdc301716. GEO FULL_PASS=NO; aggregate NOT_AUTHORIZED.


## Continuation 295 — WSM Samoa official Q2 BOP PDF and Table B-1 source audit (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| Official CBS source | September 2026 Quarterly Bulletin index and direct PDF verified | PASS; preserve direct URL |
| Table B-1 Q2-2026 | Tala million; portfolio assets +9.5, liabilities +0.2, net +9.3; arithmetic 9.5−0.2=9.3; BPM6 footnote | Source/table semantics PASS; reuses C262 values |
| Document-control | First graphic page says June 2026; interior cover/body says September 2026 Vol XLV No.3 | WARNING; disclose, do not normalize silently |
| Raw bytes/hash | Browser surface did not expose PDF bytes | NOT_CAPTURED; obtain supported raw-file capture |
| FX and vintage | No verified Q2 conversion convention or observation-specific vintage bridge | PENDING / UNKNOWN; WSM FULL_PASS=NO |
- Detail: docs/GCR_CONTINUATION295_SAMOA_CBS_Q2_2026_BOP_PRIMARY_PDF_SOURCE_AND_TABLE_AUDIT_20261128.md; report commit faf4d2b4822554afd030526e734fac98f9765b1d. No matrix gate changed; aggregate NOT_AUTHORIZED.


## Continuation 296 — Samoa WSM Q2-2026 FX bridge feasibility (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| CBS monthly USD/TALA averages | Apr 2.7244; May 2.7069; Jun 2.7394 Tala/USD | Official monthly averages located |
| Quarter conversion | Calendar-day weighted proxy 2.7233835165; illustrative USDm A/L/net ≈3.4883/0.07344/3.4149 | NOT_ACCEPTED; no official BOP transaction conversion rule |
| IMF comparison | Proxy not admissible; no new IMF request | PENDING valid conversion basis and existing archived values |
| Vintage | Observation-specific CBS revision ID and synchronized IMF vintage absent | UNKNOWN / PENDING |
| Raw bulletin PDF | Browser rendered content only; bytes/hash absent | NOT_CAPTURED; supported raw-file capture needed |
| WSM gate | REVIEW/REVIEW/UNKNOWN; FULL_PASS=NO | No matrix promotion; aggregate NOT_AUTHORIZED |
- Detail: docs/GCR_CONTINUATION296_SAMOA_Q2_2026_OFFICIAL_FX_RATE_BRIDGE_FEASIBILITY_AUDIT_20261128.md; report commit 08471c59bfbd95fb197058bd185b4eaad9ed8fc3. ₹0; UNKNOWN never PASS.


## Continuation 297 — Samoa WSM official BOP/FX machine-readable route audit (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| SBS BOP SDMX | First-party XML locator confirmed via NSDP Download in SDMX; raw retrieval rejected XML MIME | SOURCE_ROUTE_CONFIRMED / RAW_NOT_CAPTURED |
| CBS B1 BOP workbook | First-party XLSX locator confirmed from External Trade & Payments page; raw retrieval rejected Excel MIME | SOURCE_LOCATOR_PASS / RAW_NOT_CAPTURED |
| CBS B11 FX workbook | First-party XLSX locator confirmed; rate direction/period semantics not inspected | SOURCE_LOCATOR_PASS / RAW_NOT_CAPTURED |
| IMF DSBB BOP metadata | Samoa BOP category locator confirmed; body not rendered | LOCATOR_PASS / CONVERSION_METHOD_NOT_ESTABLISHED |
| Q2 FX convention and vintage | No official transaction conversion rule or observation-specific revision/vintage bridge captured | UNKNOWN / PENDING |
| WSM gate | REVIEW/REVIEW/UNKNOWN; FULL_PASS=NO | No matrix promotion; aggregate NOT_AUTHORIZED |
- Detail: docs/GCR_CONTINUATION297_SAMOA_Q2_2026_BOP_SDMX_AND_CBS_FX_WORKBOOK_ROUTE_AUDIT_20261128.md; report commit f3f239a3cd5eeff6422f71207ce8308b7868797d. Next: obtain original official XML/XLSX bytes and inspect BOP conversion/revision metadata; no IMF re-query. ₹0; UNKNOWN never PASS.


## Continuation 298 — ZAF BOP transaction timing / FX admissibility update (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| WSM raw official source capture | C297 exact SBS XML and CBS B1/B11 XLSX locators reattempted; MIME unsupported and direct download failed | NOT_CAPTURED; keep WSM pending; no promotion |
| ZAF SARB B03 guide | Official accrual/economic-ownership timing, gross A/L, thousand-ZAR, quarter-flow vs quarter-end stock, separate revaluation and signs | METHODOLOGY PASS |
| ZAF Q2 portfolio-flow FX rule | B03 does not state exact conversion source/fixing/frequency; IMF BPM6 general guide is not country implementation evidence | NOT_ESTABLISHED |
| EXCX135D | Official ZAR/USD ~10:30 weighted bank rate known from C255; no link proving its use in BOP conversion | CANDIDATE ONLY |
| ZAF numeric gates | Asset REVIEW, liability PASS carried forward; no FX arithmetic repeated | PARTIAL / NOT PASS |
- Detail: docs/GCR_CONTINUATION298_SOUTH_AFRICA_ZAF_Q2_2026_SARB_BOP_TRANSACTION_FX_METHODOLOGY_BOUNDARY_20261128.md; commit 49ae67793a08ba083f98a13470db8484961db70c. Next: require explicit SARB BOP FX rule and supported complete Q2 series before calculation; otherwise advance to next unfinished country. Aggregate NOT_AUTHORIZED.

## C299 — Malaysia MYS Q2-2026 publication-vintage gate update (28-Nov-2026)
| Work package | New evidence / result | Status / next action |
|---|---|---|
| DOSM Q3-2026 BOP revision practice | Official Technical Notes p.90: preliminary release seven weeks after quarter; previous-year revisions in Q1; final one year after revised data | METHODOLOGY PASS; not an observation-specific BNM/IMF vintage bridge |
| DOSM Q2 portfolio net | Q3-2026 release (18-Nov) reports Q2 portfolio net outflow RM35.2bn | NET-ONLY CORROBORATION; no gross A/L inference |
| BNM Q2 A/L | Q3 Annex Table 3 values remain preliminary; prior A/L numeric checks unchanged | ASSET PASS / LIABILITY PASS carried forward |
| IMF receipt | Existing panel receipt 19-Nov-2026 06:43–06:45 UTC, after BNM Q3 publication 18-Nov | TRANSPORT CHRONOLOGY ONLY; same-vintage NOT_ESTABLISHED |
| MYS full validation | Vintage pending; full pass no | PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED |
- Detail: docs/GCR_MALAYSIA_MYS_Q2_2026_BNM_IMF_PUBLICATION_VINTAGE_REVISION_CUTOFF_AUDIT_CONTINUATION299_20261128.md; commit 6167dbafb46c270c720d663c88eeab66c8ae0658. Next: require observation-specific BNM/DOSM revision record or IMF source-vintage metadata; otherwise proceed to next eligible cohort country. No IMF re-query, FX re-download or arithmetic repeat.

## Continuation 300 — Thailand THA Q2-2026 BOT September annual revision / vintage boundary (28-Nov-2026)
| Evidence / test | Result | Status / next action |
|---|---|---|
| NESDC Q3-2026 revision policy | BOT annual BOP revision conducted Sep-2026 after July preliminary release; H1-2026 current-account deficit revised USD16.3bn → USD4.3bn | METHODOLOGY PASS; not portfolio-specific |
| BPM7 note | NESDC identifies September BPM7 conformity for international trade data | Narrow-scope PASS; no portfolio-wide BPM7 inference |
| BOT Q2 portfolio A/L | Existing +4,679.07 / -238.36 USDm pair and 2/2 numeric checks reused; BOT page remains Q2 p, last updated 30-Sep | PASS carried forward; no recapture/recalculation |
| IMF vintage bridge | IMF panel receipt 19-Nov is after BOT page update; no observation-level IMF revision ID or matched BOT release key | TRANSPORT CHRONOLOGY ONLY; same-vintage NOT_ESTABLISHED |
| THA full validation | Asset/liability PASS; vintage pending | PARTIAL / NOT PASS; FULL_PASS=NO; aggregate NOT_AUTHORIZED |
- Detail: docs/GCR_THAILAND_THA_Q2_2026_BOT_SEPTEMBER_ANNUAL_REVISION_AND_IMF_VINTAGE_BOUNDARY_AUDIT_CONTINUATION300_20261128.md; commit 7aa7c75a93545a3221ef42fd9d42ab118f367cff. Next: require portfolio-specific BOT revision metadata or matched IMF observation-vintage key; otherwise advance. No IMF query, BOT raw recapture or arithmetic repeat.

## Continuation 301 — Türkiye TUR Q2-2026 CBRT September release / revision boundary (28-Nov-2026)
| Evidence / test | Result | Status / next action |
|---|---|---|
| CBRT September-2026 BOP PDF Table 2 | Separate portfolio A/L for Sep month, Jan–Sep cumulative and 12-month: +1,972/-5,761; +19,397/+15,353; +24,082/+19,491 USDm | Official release PASS; not Q2-only |
| September data ZIP and revision-policy PDF | Official first-party links resolved; both timed out in current reader | Locator PASS; bytes/schema/Q2 rows/hash NOT_CAPTURED |
| Portfolio methodology index | 13-Aug financial-account revision; 13-May investment-fund shares on portfolio liabilities | Methodology leads only; no Q2 observation-specific revision ID |
| Existing Q2 comparison | Asset PASS and liability USD87m residual REVIEW reused; no arithmetic repeated | Preserve prior gates; vintage PENDING |
| TUR full validation | No Q2-only revised pair or matched IMF vintage | PARTIAL / NOT PASS; FULL_PASS=NO; aggregate NOT_AUTHORIZED |
- Detail: docs/GCR_TURKIYE_TUR_Q2_2026_CBRT_SEPTEMBER_RELEASE_Q2_REVISION_AND_PORTFOLIO_LEG_BOUNDARY_AUDIT_CONTINUATION301_20261128.md; commit 755643fe7b306d6547fb68624966ac703bd2bed8. Next: distinct supported official data ZIP/EVDS export with Q2 A/L and revision metadata; no same-route retry, no cumulative back-solving, no IMF query.

## Continuation 302 — Burundi BDI Q2-2026 publication-catalogue boundary (28-Nov-2026)
| Work package | Evidence / result | Status / next action |
|---|---|---|
| BRB BOP publication index | “Autres Documents” exposes Q4-2025 report (26-Feb-2026) and Q3-2025; no Q2-2026 BOP report visible in captured listing | BOUNDED CATALOGUE AUDIT PASS; not proof of non-existence |
| BRB monthly bulletins | Visible 2026 index lists Jan–Mar only | No Apr–Jun bulletin exposed in this index snapshot |
| INSBU Q2-2026 bulletin | Provisional Q2 macro/conjoncture bulletin listed Aug-2026; page describes quarterly foreign-trade bulletins | NOT a portfolio BOP source; do not substitute |
| BDI Q2 portfolio A/L | No new separate legs, raw bytes, schema, unit/sign map or vintage captured | SOURCE_FOUND / NOT_CAPTURED; no promotion |
| Next action | Reopen only on a new official BRB Q2 BOP report or distinct machine-readable Q2 A/L export/revision record | Otherwise advance to next eligible fixed-cohort country |
- Detail: docs/GCR_BURUNDI_BDI_Q2_2026_BRB_PUBLICATION_CATALOGUE_AND_INSBU_QUARTERLY_SCOPE_AUDIT_CONTINUATION302_20261128.md; commit 647fe7f41653e404d7e2dad6528d528d54d93bb0. No IMF re-query, cohort rebuild, arithmetic, net-to-leg back-solving or production admission. Aggregate NOT_AUTHORIZED.


## Continuation 303 — CCIL FX-Clear USD/INR SPOT export-window and data-quality boundary (28-Nov-2026)
| Work package | New evidence / result | Status / next action |
|---|---|---|
| Official product/window | CCIL FX-Clear page identifies SPOT/C-SPOT/R-SPOT separately, rupee spot rates, Individual Trade Details CSV and 182-day/6-month maximum | SOURCE_CONFIRMED; all five file calendar spans 92–169 days (within cap), not coverage proof |
| Field semantics | July-2024 Forex Settlement Regulations define Spot value date as T+2 business days; Oct-2022 notification is specifically R-Spot price-spread mechanics | Settlement/mode distinction PASS; CSV Quantity unit and ordinary SPOT Trade Price/status semantics NOT_ESTABLISHED |
| Duplicate QA | 660,562 rows; 213,519 exact-tuple duplicate extras; 58,415 duplicate groups; max multiplicity 240; 1,048 exact tuples overlap on 2025-10-01 | BLOCKED pending trade ID/export duplicate definition; no silent dedup |
| Invalid prices / coverage | 1,123 non-positive prices (404 negative, 719 zero); late-2026 coverage sparse; no holiday-calendar adjudication | BLOCKED / NOT_ESTABLISHED; no OHLC |
| Acceptance | Raw hashes reproduce C288; files preserved unchanged; no raw row admitted | RAW INTEGRITY PASS ONLY; daily OHLC/GCR ingestion NOT_ADMITTED |
- Detail: docs/GCR_CONTINUATION303_CCIL_FX_CLEAR_SPOT_182_DAY_WINDOW_DUPLICATE_AND_FIELD_SEMANTICS_AUDIT_20261128.md; commit 66e183d1a98c475d11a05903c6fc5f2e7cee57bc. Do not merge RBI DBIE or FBIL; no Library duplication, paid access, terms bypass or production changes.


## Continuation 304 — CCIL FX-Clear FAQ cancellation / public CSV schema boundary (28-Nov-2026)
| Work package | New evidence / result | Status / next action |
|---|---|---|
| IFN300 identity / lifecycle | CCIL FAQ documents Field 20 transaction reference, Field 21 related reference, NEWT/AMND/CANC and duplicate-message/original-deal validation | SETTLEMENT-FAQ SCOPE PASS; no CSV field mapping |
| Accepted/matched cancellation | Both counterparties must request cancellation before Spot cut-off; unmatched deal may be unilaterally cancelled with CANC | WORKFLOW DOCUMENTED; CSV representation NOT_ESTABLISHED |
| Public Individual Trade Details CSV | No Quantity unit, Trade Price semantics, stable trade ID, cancellation/status inclusion or duplicate export rule in FAQ | NOT_ESTABLISHED / BLOCKED |
| Data admission | C303 five raw files and all anomaly/duplicate results unchanged | NO DEDUP; NO OHLC; GCR NOT_ADMITTED |
- Detail: docs/GCR_CONTINUATION304_CCIL_FX_CLEAR_OFFICIAL_FAQ_CANCELLATION_AND_FIELD_SEMANTICS_BOUNDARY_20261128.md; official FAQ https://dr.ccilindia.com/web/ccil/faqmoduleforex-settlement. Next: obtain current official public CSV field dictionary/report specification or export metadata; no contact or access bypass without approval. No IMF re-query/cohort rebuild/country matrix edit; ₹0; UNKNOWN never PASS.


## Continuation 305 — CCIL data-sharing / website automated-collection permission gate (28-Nov-2026)
| Work package | Official evidence / result | Status / next action |
|---|---|---|
| CCIL non-commercial use | Oct-2025 policy permits website data use for non-commercial purposes; bespoke non-commercial requests require formal request, approval and Undertaking; no redistribution; cite data | POLICY LOCATED; user's exact classification/undertaking NOT_ESTABLISHED |
| Commercial / index use | Commercial use requires express written consent; financial index/instrument creation restricted unless agreement permits | NOT_AUTHORIZED |
| Automated acquisition | Website Terms explicitly prohibit systematic/automated collection incl. scraping, data mining, extraction and harvesting | CLOSED / NOT_ADMISSIBLE absent different written authorization |
| Existing five user-uploaded CSVs | Preserved as evidence; no new download or row processing; prior acquisition route/end-use classification not certified | RAW FILES UNCHANGED; no dedup/OHLC/GCR admission |
- Detail: docs/GCR_CONTINUATION305_CCIL_DATA_SHARING_POLICY_AND_AUTOMATED_COLLECTION_TERMS_GATE_20261128.md; sources: CCIL Data Sharing Policy Oct-2025 and Website Terms of Use. Next: do not automate CCIL; independently assess terms for alternative official USD/INR source. No external contact absent explicit approval; ₹0; no production changes; UNKNOWN never PASS.


## Continuation 306 — RBI DBIE USD/INR research-use and automation boundary (28-Nov-2026)
| Work package | Official evidence / result | Status / next action |
|---|---|---|
| RBI copyright | Accurate, unmodified reproduction allowed with RBI acknowledgement, subject to third-party rights | RESEARCH REPRODUCTION GUIDANCE PASS |
| DBIE access / research | FAQ: no login required; data downloadable; research use allowed with courtesy. 2022 brochure: reusable time series and daily interbank USD/INR series | MANUAL RESEARCH SOURCE PASS |
| Automated/scheduled collection | No explicit DBIE API/scraping/automation permission found | NOT_ESTABLISHED; no scraper/scheduled collector |
| Existing RBI TXT | C289 raw hash and QA reused; latest date 31-Jul-2026; High/Low anomaly unresolved | RAW INTEGRITY PASS; DATA QUALITY BLOCKED |
- Detail: docs/GCR_CONTINUATION306_RBI_DBIE_USDINR_RESEARCH_REUSE_AND_AUTOMATION_TERMS_AUDIT_20261128.md; next: prefer official manual DBIE downloads, keep data citation and source attribution, seek explicit policy before automation; no CCIL/RBI scraping, no column repair/OHLC. ₹0; no IMF query/cohort rebuild/country matrix edit; production unchanged.


## Continuation 307 — RBI DBIE Library XLSX empty-export classification (28-Nov-2026)
| Work package | Result | Status / next action |
|---|---|---|
| Exact Library XLSX | 5,302 bytes; 1 sheet, 11×5; title/source/date heading only; no observations; SHA-256 7d730c669776fdabb6ca63a1b6ce299a9da80bd0ef7599649e9445bb658741ad | EMPTY EXPORT / NOT_DATASET |
| Existing RBI TXT | C289 substantive 6,330-date series through 31-Jul-2026; prior hash/quality findings unchanged | REUSE PRIOR AUDIT; no re-scan |
| Intake action | No re-upload, merge, synthetic rows or coverage promotion | KEEP XLSX AS FAILED-EXPORT PROVENANCE ONLY |
- Detail: docs/GCR_CONTINUATION307_RBI_DBIE_EMPTY_XLSX_INTAKE_AND_DUPLICATE_SOURCE_CLASSIFICATION_20261128.md; next: only a new manual official DBIE export with actual observations and later date tail; no automated downloader without official permission. No matrix edit; ₹0; production unchanged.


## Continuation 308 — RBI Reference Rate Archive manual export route / non-equivalence gate (28-Nov-2026)
| Work package | Result | Status / next action |
|---|---|---|
| RBI archive locator | USD filter, From/To date fields and Excel download affordance on official RBI Reference Rate Archive | LOCATOR PASS; no payload captured |
| Publisher handoff | FBIL assumed computation/dissemination from 10-Jul-2018; RBI daily reference-rate press releases stopped after 09-Jul-2018 | SOURCE OWNERSHIP BOUNDARY PASS |
| Series equivalence | Reference Rate is not DBIE interbank OHLC and not CCIL transaction SPOT | NOT_EQUIVALENT; keep separate |
| Data admission | No actual export bytes/schema/date coverage/hash | NOT_CAPTURED; NOT_ADMITTED |
- Detail: docs/GCR_CONTINUATION308_RBI_REFERENCE_RATE_ARCHIVE_OFFICIAL_MANUAL_EXPORT_AND_SERIES_BOUNDARY_20261128.md; next: manual official USD archive export by user/authorized operator, then raw-byte/schema/vintage audit; no automation. No matrix change; ₹0; no production change.


## Continuation 309 — RBI DBIE timeliness / collection lineage (28-Nov-2026)
| Work package | Official metadata / result | Status / next action |
|---|---|---|
| Collection lineage | MoSPI metadata: AD Category-I banks and authorised standalone Primary Dealers report via CIMS; RBI FMRD final validation | LINEAGE DOCUMENTED |
| Frequency / timeliness | Daily collection; one-month timeliness stated in compendium | METADATA BENCHMARK PASS; not an SLA guarantee |
| Current Library TXT | Last observation 31-Jul-2026; 120 days old on 28-Nov-2026 | STALE / REVIEW relative to one-month benchmark |
| Quality / ingestion | C289 High<Low and outlier findings unresolved; C307 XLSX empty; C308 FBIL reference fixing is non-equivalent | BLOCKED / NOT_ADMITTED |
- Detail: docs/GCR_CONTINUATION309_RBI_DBIE_OFFICIAL_METADATA_TIMELINESS_AND_DATA_LINEAGE_AUDIT_20261128.md; next: fresh manual official DBIE export with exact bytes/hash and date tail later than 31-Jul-2026; no automation absent explicit permission. No CCIL/FBIL substitution, no matrix edit, ₹0, production unchanged.



## C310 handoff — RBI DBIE USD/INR field semantics (28-Nov-2026)
- Completed bounded official regulatory-document review. FTD/GPB daily reporting through CIMS is documented, but not the public DBIE OHLC field semantics.
- DBIE Open/High/Low/Close definitions and observation window remain NOT_ESTABLISHED; C289 OHLC remains BLOCKED/REVIEW; no GCR admission.
- Next actionable evidence: official DBIE series-specific data dictionary/methodology. Do not repeat C289 raw scan, C307 empty XLSX intake, C308 FBIL archive locator or C309 timeliness audit. Do not infer OHLC from FTD/GPB, CCIL SPOT or FBIL.


## C311 handoff — RBI DBIE USD/INR OHLC documentation gap (28-Nov-2026)
- Generic public-document search completed: RBI Data Definitions page contains no located daily DBIE USD/INR OHLC field definition; MoSPI 2025 Annex-II reference is FTD/GPB turnover reporting; RBI generic spot/reference-rate definitions are non-equivalent.
- Status: OHLC field semantics / observation window NOT_ESTABLISHED; C289 High<Low anomaly BLOCKED/REVIEW; GCR NOT_ADMITTED. Do not repeat generic Data Definitions, FTD/GPB Annex-II or old spot-rate definition searches.
- Next admissible evidence: only an official DBIE report-specific metadata page/export footnote or RBI-published dictionary explicitly defining each OHLC field and its observation window. If official export exposes labels only, remain UNKNOWN. No scraper, scheduled downloader, guessed API, paid service or external contact; ₹0; production unchanged.

 
## C312 handoff — RBI DBIE Forex Market navigation / report metadata access (28-Nov-2026)
- RBI April-2026 Comprehensive Guide confirms the official DBIE path Statistics > Financial Market > Forex Market for Table 4 (monthly RBI USD purchase/sale operations). This is not the daily interbank USD/INR OHLC series.
- RBI DBIE Brochure 2022 confirms daily interbank USD-vis-a-vis-INR series existence, but not its current table ID, metadata, OHLC semantics or payload.
- Current portal catalogue was not readable in this retrieval surface (root 418; /DBIE/ JS shell with zero readable lines). Do not claim outage or report absence.
- C289 remains BLOCKED/REVIEW; OHLC semantics NOT_ESTABLISHED; GCR NOT_ADMITTED. Do not repeat generic RBI guide search or substitute Table 4, FBIL, CCIL or mirror.
- Next: C313 normal public-browser manual navigation on official Statistics > Financial Market > Forex Market route to find exact daily interbank report metadata/footnotes and actual export. No guessed endpoint, scraping, bypass or automation; if browser access unavailable, preserve blocker. ₹0; no production changes.

 
## C313 handoff — RBI DBIE manual-access attempt / secondary catalogue cross-check (28-Nov-2026)
- Official DBIE route yielded a JS shell with zero readable lines; no interactive browser session was available for report search/export. No guessed API, scraping or bypass.
- MoSPI 2024 / RBI daily FX turnover press releases are turnover (USD million), not daily USD/INR OHLC rates.
- Third-party RSI catalogue exposes discovery-only indicator code `IB_FOREX_RT_RN`; not RBI-verified. Dataful secondary snapshots conflict (6,308 rows / 30-Jun-2026 vs indexed 6,331 rows / 31-Jul-2026); no raw payload accepted.
- Official report-specific metadata/export NOT_CAPTURED; OHLC semantics NOT_ESTABLISHED; C289 BLOCKED/REVIEW; GCR NOT_ADMITTED. Do not repeat secondary catalogue or turnover lookups as official proof.
- Next C314: only RBI-owned report-specific publication/export reference or authorized browser capture of exact daily interbank report and original export bytes. ₹0; no external contact, guessed endpoint, automation or production change.

 
## C314 handoff — RBI-owned publication reference / interbank OHLC export gate (28-Nov-2026)
- RBI DBIE Brochure 2022 officially names “daily interbank forex rates (USD vis-a-vis INR)” but does not provide current report ID, OHLC semantics, observation window or raw export.
- RBI URL-change release confirms data.rbi.org.in is official DBIE domain. RBI Report 722 reference-rate polling window (11:45–12:15 IST) is a separate benchmark, not OHLC methodology. RBI turnover releases and MoSPI FTD/GPB Annex-II are turnover/reporting objects, not rate bars.
- Exact RBI-owned live report ID/metadata/export and OHLC definitions remain NOT_CAPTURED / NOT_ESTABLISHED; C289 BLOCKED/REVIEW; GCR NOT_ADMITTED. No substitutions or raw repairs.
- Do not repeat generic RBI/MoSPI public-document searches. Next C315 only if public interactive browser session or user-provided official DBIE report capture is available; capture exact metadata and original export bytes/hash/QA. Otherwise preserve blocker. ₹0; no guessed endpoints, scraping, external contact, automation or production change.

 
## C315 handoff — Library interbank FX candidate forensic QA (29-Nov-2026)
- Existing Library TXT candidate found (348,819 bytes; SHA-256 `ac8cbec57bc8c87b2c4cacd5a02f68620e44672f488bd711fd0f81565ca6bf1c`), source header says RBI but no official URL/report ID/retrieval receipt. 6,330 rows 08-Aug-2000–31-Jul-2026; no parse errors/duplicates/order breaks. Local structural PASS only, NOT_VERIFIED as original RBI export.
- 6,017/6,124 complete rows have printed High<Low; printed labels pass OHLC bounds on 14 rows only. Hypothetical swap passes 5,971, with 153 remaining failures; do not swap. 21-Mar-2016 Open=3,355.73 outlier matches a secondary compilation's stated misprint. Companion XLSX is only 11×4 shell, no observations.
- Dataful later snapshot 6,331 rows vs TXT 6,330; Measure of India counts are one per series higher after date-range and misprint handling. Exact one-row reconciliation unresolved. Secondary sources discovery/cross-check only.
- C289 / candidate OHLC remains BLOCKED; original RBI provenance NOT_VERIFIED; GCR NOT_ADMITTED. No raw repair, no matrix/production change.
- Next C316: obtain official RBI DBIE report 691 report-page capture and untouched original export with report ID, field order, units, coverage, retrieval timestamp; reconcile one-row gap and 153 residual bound failures against RBI primary only. Do not repeat generic searches or use secondary/mirror as primary. ₹0.


## Continuation 316 — RBI DBIE report identity disambiguation / official export access gate (29-Nov-2026)
- Mandatory preflight re-fetched current Ledger, Queue, Registry and C315 report; reused Library Mother File and FX evidence pages; skipped C289–C315 completed/bounded work and did not rescan or rehash the existing TXT/XLSX.
- Narrow official RBI Publications lookup of numeric `ID=691` resolves to a 2015 Primary Dealers prudential-guidelines Master Circular, not the daily USD/INR interbank series. This distinguishes RBI Publications ID namespace from a possible internal DBIE table/report identifier; it does not disprove a separate DBIE identifier 691.
- No RBI-owned report-specific DBIE metadata/export, OHLC definitions, observation window, field order, units, coverage or original bytes were captured. The available DBIE rendering is a JS shell and no interactive form-submission browser is available in this session.
- C316 completed only as report-ID disambiguation/access-gate audit. Underlying export acquisition remains NOT_CAPTURED; C289 candidate provenance NOT_VERIFIED, OHLC NOT_ESTABLISHED/BLOCKED, 6,330 vs 6,331 UNRECONCILED, GCR NOT_ADMITTED. No API guessing, scraping, mirror substitution, reference-rate/turnover substitution, raw edits, matrix/workflow/production changes.
- Detail: `docs/GCR_CONTINUATION316_RBI_DBIE_REPORT_IDENTITY_DISAMBIGUATION_AND_EXPORT_ACCESS_GATE_20261129.md`; commit `4afcea5617c66d93e1539730644bd3148305846c`. Next: authorized normal browser capture or user-provided official DBIE report/export with report metadata, fields, units, coverage, retrieval time and untouched bytes/hash. ₹0; no external contact/automation; UNKNOWN never PASS.


## Continuation 317 — Federal Reserve H.10 USD/INR alternative-source eligibility audit (29-Nov-2026)
- Preflight re-fetched current Ledger, Queue, Registry and C305 terms gate; reused Library Mother File and existing FX records. C305's handoff asks for a distinct official USD/INR source with explicit reusable terms and machine-readable historical coverage. Existing Library `FRB_H10 (3)(1).csv` is monthly; it was reused as metadata only, not re-downloaded or rescanned. CCIL C303–C305 and RBI C289–C316 were not repeated.
- Official Federal Reserve H.10 country page confirms daily INR per USD noon buying rates in New York, based on a sample of market participants; weekly release cadence is Monday 4:15 p.m. ET through prior Friday. Current India page visibly spans 03-Jan-2000–20-Nov-2026; DDP package metadata lists `H10/H10/RXI_N.B.IN`, 1973-01-02–2026-11-20, 14,059 observations. The 1973 metadata vs page-visible 2000 start requires raw-export reconciliation.
- Federal Reserve Board Disclaimer says, unless otherwise indicated, Board-site information is public domain and may be copied/distributed without permission with source citation. This is a Board-originated reference benchmark, not RBI DBIE interbank OHLC, CCIL transaction tape or FBIL fixing.
- Official Board XML route identified (`https://www.federalreserve.gov/releases/h10/data/FRB_h10_xml.zip`), but one-time retrieval failed in this environment; no raw bytes/hash or row-level QA. Machine-readable route IDENTIFIED; payload NOT_CAPTURED; GCR NOT_ADMITTED. Potential future factor name `FED_H10_USDINR_NOON_BUYING_RATE`, pending raw QA and PIT/factor suitability.
- Detail: `docs/GCR_CONTINUATION317_FEDERAL_RESERVE_H10_USDINR_ALTERNATIVE_SOURCE_ELIGIBILITY_AUDIT_20261129.md`; commit `72185b5da3be57c8d578113af69ee2824fe66552`. Next: supported official XML/CSV download or user-provided original file; preserve bytes/hash; reconcile 1973/2000 coverage; validate schema, ND, duplicates, missingness, revisions and latest date. No FRED API key/account assumed; ₹0; no external contact/CCIL automation; no matrix or production changes.


## Continuation 318 — Federal Reserve H.10 official India daily history / DDP CSV access audit (29-Nov-2026)
- Preflight re-fetched current Ledger, Queue, Registry and C317 report; reused existing Library `FRB_H10 (3)(1).csv` metadata. That Library file is monthly (`RXI_N.M.IN`), not daily; it was not re-downloaded, re-uploaded or rehashed. Skipped C289–C317 completed work except C317's open raw payload gate.
- Official Federal Reserve H.10 Country Data > India page opened successfully. It is titled Historical Rates for the Indian Rupee, states INR per USD and displays daily history 03-Jan-2000–20-Nov-2026 in release vintage 23-Nov-2026. Page includes `ND` states; do not forward-fill or convert to zero. Last five rows: 16-Nov 93.9200; 17-Nov 93.4700; 18-Nov 93.4700; 19-Nov 93.2900; 20-Nov 92.6700 INR/USD.
- Official methodology: New York noon buying rate for cable transfers payable in foreign currencies, based on a sample of market participants collected by FRBNY. Not RBI interbank OHLC, CCIL transaction SPOT or FBIL fixing.
- Official DDP Choose page still lists H.10 Statistical Release — Daily rates CSV, last 10 observations, 3.5 KB, 23 series; Format page lists CSV/Excel/SDMX and date-range controls, but legacy Build Your Package is retired. Do not assume arbitrary historical date-range construction works. Preformatted packages scheduled for removal 31-Mar-2027; DDP page 01-Jul-2027. XML link exists but retrieval surface rejected ZIP content type; no raw bytes/hash captured.
- C317's 1973-01-02 / 14,059 metadata claim against `H10/H10/RXI_N.B.IN` remains UNRECONCILED: C318 cannot prove that this is India-only daily observation count or that India page history begins in 1973. Only page-level coverage 03-Jan-2000–20-Nov-2026 is accepted. Monthly Library `RXI_N.M.IN` is not daily substitute.
- Decision: official page-level daily history PASS; DDP recent 10-observation CSV package identified PASS; full daily raw payload NOT_CAPTURED; row-level QA/ND count/revision/PIT NOT_DONE; 1973 metadata UNRECONCILED; GCR NOT_ADMITTED. No synthetic CSV made from page snippets, no scraper/automation, no API key or paid service.
- Detail: `docs/GCR_CONTINUATION318_FEDERAL_RESERVE_H10_INDIA_DAILY_HISTORY_AND_DDP_CSV_ACCESS_AUDIT_20261129.md`; commit `5e441ddd702c7ff16c77bc5cd228c40ee08d92b8`. Next: ordinary official DDP last-10 CSV download by user/authorized operator or supported official long-history XML/CSV payload; preserve original bytes/hash then validate schema, coverage, unique dates, ND, gaps and revisions. ₹0; no matrix or production change; UNKNOWN never PASS.


## C319 — H.10 existing daily CSV QA / C320 dependency
- C319 recovered and byte-hashed an existing Library daily sample: `FRB_H10 (1)(1).csv`, 3,672 bytes, SHA-256 `cafe63d09de50d3e051f0733f5c6ded7382ebf2194447d128b9f5d28fd5012d9`; INR series `H10/H10/RXI_N.B.IN`; ten unique business dates 26-Oct–06-Nov-2026; all ten INR values match the official H.10 India page (23-Nov release) exactly.
- This is only a prior daily sample; not the current DDP last-10 package through 20-Nov. Original download provenance NOT_ESTABLISHED; latest payload NOT_CAPTURED; full history QA NOT_DONE; factor NOT_ADMITTED. Do not repeat C319, do not re-upload this file, and do not substitute the monthly `RXI_N.M.IN` series.
- **Next executable handoff C320:** ordinary official DDP download of current H.10 Daily rates CSV (last 10 observations); preserve raw bytes/hash; validate INR series ID, dates, values and ND against official India page. If the user/authorized operator cannot supply the original payload, record that access blocker and proceed only to the next queue-ranked executable task. ₹0; no scraping/automation/API key/paid service.


## C320 — H.10 current DDP payload access boundary / next task handoff
- Current official DDP Download page (23-Nov-2026 release) identifies H.10 Daily rates CSV, last 10 observations, 3.5 KB, 23 series. Official direct Output.aspx link resolved with package key `60f32914ab61dfab590e0e470153e3ae`; retrieval surface returned `400 Unsupported content-type: text/csv` and normal direct download failed. No payload/hash/row QA; no claim of endpoint outage.
- C319's old daily 26-Oct–06-Nov sample and monthly `RXI_N.M.IN` series are not substitutes. Current payload remains NOT_CAPTURED; INR field not verified; H.10 factor NOT_ADMITTED.
- Detail: `docs/GCR_CONTINUATION320_FEDERAL_RESERVE_H10_CURRENT_DDP_DOWNLOAD_ACCESS_BLOCKER_20261129.md`; commit `8b0788bf1aa9395c1a97314edae19743948b6b09`. Next: use user/authorized ordinary-browser original CSV for hash-first QA; otherwise do not retry the same closed Output.aspx route and select the next queue-ranked executable item after route-history preflight. ₹0; no synthetic rows or paid API.



## Continuation 321 — H.10 23-currency sample closeout and queue handoff (29-Nov-2026)
- Re-read current Master Continuity Ledger after C321: blob `f813d960d7f2c7619ff981668c48df92edf22d2f`; C321 final report commit `eb947b60c7f1dba5e263da75dc989f2539e0efe7`, report blob `4a35503a058d257d9a4b614ad0fc9873536bfdfc`.
- New Library `FRB_H10 (4)(1).csv`: 3,573 bytes; SHA-256 `957d09c0ec77c6cf6d134830783a92cbfd70fe24b1c933e28504d91d993f82a5`. Local structure: 23 series × 10 date labels; 207 numeric cells, 23 ND cells on 11-Nov, no blanks/duplicate dates/duplicate IDs/malformed rows.
- Official DDP metadata confirms 23-Nov-2026 release, 23 series and last 10 observations through 20-Nov. Official H.10 weekly release values for 16–20-Nov independently match all 23 series exactly: 115/115, zero mismatches. The earlier four numeric dates and common ND date are not yet independently compared. File-level original HTTP/DDP download receipt remains NOT_ESTABLISHED.
- VEB metadata vs VES identifier suffix preserved as an unresolved alias; no canonicalization. H.10 remains a sample-only benchmark and NOT_ADMITTED to GCR; it is not RBI interbank OHLC, CCIL spot transactions, FBIL fixing or portfolio flow.
- C320's failed Output.aspx retrieval route remains closed in the same retrieval surface. Reopen only on supported official full-history XML/CSV transfer or original user/authorized-browser payload.
- **Queue handoff:** the next major executable workstream remains Rank 1 — fixed 63-country Q2-2026 national-source scale/sign/vintage validation. Before selecting the next country, re-read the current matrix and country-specific report/route history; reuse the immutable 63-country cohort and archived IMF raw rows; skip PASS and duplicate routes. Do not rebuild the cohort. Rank 2 Brazil PA/Dataflow remains external-owner blocked; Rank 3 India FPI/DII retains archival/terms boundaries; neither should be used to bypass Rank 1.
- The fixed 63-country matrix/cohort and all country statuses remain unchanged. No source promotion, aggregate admission, production change or workflow dispatch.



## Continuation 322 — H.10 23-series DDP coverage metadata / queue handoff (29-Nov-2026)
- C322 report: `docs/GCR_CONTINUATION322_FEDERAL_RESERVE_H10_23_SERIES_COVERAGE_METADATA_RECONCILIATION_20261129.md`; commit `5a4dbe4a5f32bd16354aaf433b899ae69ca0b50b`.
- Official DDP Review metadata reconciles the 16-Nov and 23-Nov release packages: same 23 series, Available To 13-Nov → 20-Nov, each of 23 series adds exactly five observations. India daily series `H10/H10/RXI_N.B.IN` explicitly Available From 1973-01-02; prior 1973/2000 issue closed at metadata level only. Full raw history, revisions/PIT and GCR factor remain NOT_ADMITTED.
- C321's 115/115 16–20-Nov raw-value check is reused, not repeated. Four earlier dates/ND row still NOT_DONE; no matrix or cohort change.
- **Next external trigger:** GEO NBG Q3-2026 BOP release scheduled 30-Nov-2026. Inspect only after publication for a Q2 separate portfolio asset/liability revision, BPM5/BPM6 resolution and observation-specific vintage. C261/C294 pre-release checks are closed; do not repeat them. If no usable Q2 revision payload appears, re-read the fixed cohort matrix and all candidate country route histories before selecting the next Rank-1 country. No cohort rebuild, IMF re-query or production change.


## User-directed India trade-exposure priority overlay (29-Nov-2026)
- User directive: give highest research priority to countries with large India export/import exposure and material Indian-equity transmission; Georgia must not receive disproportionate priority solely because its Q3 release date is near.
- New research-only policy/evidence: `docs/GCR_INDIA_TRADE_EXPOSURE_AND_INDIAN_EQUITY_MARKET_COUNTRY_PRIORITY_OVERLAY_20261129.md`; commit `501c721262f33ac17c244851412c752651abbe23`.
- Tier 0: China, United States, UAE, Russia, Saudi Arabia, Iraq. Tier 1: Singapore, Hong Kong, Germany, Japan, South Korea, Switzerland, Indonesia, Netherlands, UK, Qatar, Kuwait, Taiwan. Tier 2 targeted sector/region: Bangladesh, Nepal, Australia, Vietnam, Malaysia, Thailand, Oman, South Africa, Brazil, and others where evidenced.
- Basis: official Department of Commerce/DGCIS FY2025-26 partner snapshot plus RBI Annual Report 2025-26 commodity/trade transmission context. Values are vintage-sensitive; refresh official trade data before dated signal calculations.
- Apply priority within the immutable 63-country cohort only after current matrix/report/route-history preflight; countries outside cohort go to a separate India Trade & Equity Transmission watchlist, never inserted into the 63-country denominator. Preserve country statuses and all accepted PASS work.
- Proposed 40/25/20/10/5 country research-priority score is queue-only, not production weighting. Trade data does not substitute for BOP portfolio A/L or capital-flow data and does not create stock buy/sell signals.
- GEO 30-Nov-2026 trigger remains pending but no longer automatically outranks high-impact trade-linked work solely due to calendar proximity; inspect only after actual official release, do not repeat C261/C294.
- ₹0, official/free sources only; no production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0, cohort, denominator or workflow changes.


## Continuation 323 — Tier-0 China trade-to-equity transmission audit (29-Nov-2026)
- Applied the user-directed India trade-exposure overlay after re-reading the ledger, queue, registry, fixed 63-country matrix and overlay. CHN is the highest-ranked Tier-0 country in the fixed cohort with an active unfinished validation gate.
- Reused C247/C264; no repeat SAFE release/XLSX route or IMF query. China remains asset sign REVIEW, liability PASS, vintage PENDING, FULL_PASS=NO, aggregate NOT_AUTHORIZED.
- New official evidence map uses the DGCIS FY2025-26 YTD portal snapshot and FY2024-25 Parliamentary/DGCIS commodity shares; Department of Pharmaceuticals API concentration; RBI Annual Report trade/commodity context.
- Report: `docs/GCR_CONTINUATION323_CHINA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md`; commit `a2ace19c3639ccb40864fb4147a703cd176ee3db`.
- Result: strategic input exposure and sector hypotheses mapped; company-level exposure, dated catalysts, market confirmation and 1–5 session predictive edge remain NOT_VALIDATED/UNKNOWN. No live stock shortlist is asserted without synchronized evidence.
- Next: apply same bounded official-source map to next Tier-0 country in the fixed cohort/eligible watchlist; reopen CHN BOP only on a genuinely new supported SAFE raw/unrounded Q2 A/L plus sign/vintage bridge. No cohort/denominator or production change.


## Continuation 324 — Tier-0 Saudi Arabia trade-to-equity transmission audit (29-Nov-2026)
- After C323, applied the user-directed overlay to SAU, an in-cohort Tier-0 country. Re-read ledger, queue, registry, fixed matrix, overlay and existing SAMA↔IMF report.
- Reused existing Q2 national BOP work: asset PASS, liability PASS, SAMA estimate (e), same-vintage REVIEW/PENDING, FULL_PASS=NO, aggregate NOT_AUTHORIZED. No IMF re-query or duplicate Q2 extraction.
- Official Embassy of India/Riyadh DGFT-DGCIS brief confirms FY2025-26 bilateral trade USD41.071bn; crude imports 35.88 MMT (13.81% of India's total) and LPG 2.94 MMT (13.08%). Mapped conditional links to OMC/refining/upstream, aviation, city gas/LPG, fertilizers, chemicals/polymers, logistics and engineering/pharma/textile exporters.
- SAMA calendar lists 29-Nov for October bulletin data, but inspected English Monthly Statistics page still displayed September bulletin; actual October payload not observed. Treat as due trigger only; inspect once actually accessible.
- Report: `docs/GCR_CONTINUATION324_SAUDI_ARABIA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_AUDIT_20261129.md`; commit `1309423a697b47975583c953e9dbab293793e87d`.
- Company-specific exposure, synchronized market confirmation and 1–5 session predictive edge remain NOT_VALIDATED/UNKNOWN; no stock call. Fixed cohort/denominator and production invariants unchanged.


## Continuation 325 — Tier-1 Indonesia trade-to-equity transmission audit (29-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, fixed 63-country matrix, Library Mother File 1–53 and India Trade Exposure overlay. CHN/SAU prior overlay work reused; IDN selected as next eligible Tier-1 in-cohort country. Out-of-cohort Tier-0/Tier-1 countries remain separate watchlist; no denominator change.
- Reused IDN C185 sign crosswalk, C186 BI Q3/Q2 revision report and C193 closed archive inventory. No IMF re-query, repeat BI numeric extraction or duplicate route. IDN national BOP remains asset REVIEW / liability REVIEW / vintage PENDING / FULL_PASS=NO / aggregate NOT_AUTHORIZED because the 20-Nov BI revision does not align within rounding to the archived 19-Nov IMF snapshot and no later IMF vintage is archived.
- New official trade evidence: PIB 19-Nov-2026 confirms FY2025-26 bilateral trade USD24.78bn (19.30% of India's ASEAN trade); Embassy Jakarta/DGCIS figures exports USD4.491bn, imports USD20.292bn. Key imports include coal USD6.59bn, vegetable oils USD3.87bn, iron/steel USD1.71bn, chemicals USD1.26bn and ores/minerals USD0.847bn. Indian exports led by engineering goods USD1.61bn.
- Conditional sector map: power/metals/cement/logistics; edible oils/FMCG/food processing; steel/mining; chemicals/fertilizers/paints; EMS/electronics; engineering/pharma/food exporters. Company-level exposure and market direction not validated; no 1–5 session stock pick or trade call.
- Report: docs/GCR_CONTINUATION325_INDONESIA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md; commit ce471c366bedb61f1a648e6034212a76c1cb18ec.
- No cohort/matrix, production, workflow or invariant changes. Next: Malaysia only after fresh PASS/vintage/route-history review; keep non-cohort priority countries outside denominator.


## Continuation 326 — Tier-1 Malaysia trade-to-equity transmission audit (29-Nov-2026)
- Preflight re-read current Master Ledger, GCR queue, Historical Task Registry, fixed 63-country matrix, India Trade Exposure overlay, Library Mother File 1–53, MYS BNM/IMF reconciliation and C299 vintage report. MYS is in the fixed cohort; existing asset/liability numeric PASS preserved, vintage PENDING, FULL_PASS=NO, aggregate NOT_AUTHORIZED.
- Skipped completed PASS work: BNM 1200-middle daily/monthly raw capture, 60-row Q2 FX mean and monthly cross-check, sign mapping, separate IMF asset/liability numeric comparisons. Reused C299 DOSM revision-policy/net corroboration and vintage chronology. No IMF GET, BNM recapture, FX re-download, numeric repeat or matrix update.
- Distinct India trade overlay: Indian FY2025-26 series (IBEF/Department of Commerce) exports USD6.82bn, imports USD14.17bn, total USD20.99bn. Main imports: vegetable oil USD3.18bn, electronic goods USD2.70bn, non-ferrous metals USD1.45bn, machinery USD1.40bn, chemicals USD0.764bn, petroleum USD0.735bn. Exports led by engineering USD1.69bn and petroleum products USD1.68bn.
- Malaysia MFA separately reports CY2025 bilateral trade USD18.59bn; not blended with Indian FY series. Product/sector map includes palm oil, E&E, metals, machinery, chemicals, petroleum, engineering and food exports. Issuer-specific exposure and current market catalyst not validated; no 1–5 session stock pick or trade call.
- Report: docs/GCR_CONTINUATION326_MALAYSIA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md; commit 24340a87cbbc40467d221059ca4400d5f9ea80b0.
- No matrix/cohort/production/workflow change. Next country selection must re-check fixed cohort and duplicate-route registry; MYS BOP/FX work remains closed absent a new observation-level vintage source.


## Continuation 327 — Tier-2 Thailand India trade-to-equity transmission audit (29-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, fixed 63-country matrix, India Trade Exposure overlay, Library Mother File 1–53, and THA C209/C300 history. Reused C323–C326 overlays; THA is in the fixed cohort.
- Reused THA BOP numeric PASS evidence (assets +4,679.07 USDm; liabilities -238.36 USDm; both comparisons PASS) and C300 annual revision boundary. Vintage remains PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED. No BOT/IMF numeric recalculation, IMF GET, or matrix update.
- New FY2025-26 trade overlay: PIB 16-Nov-2026 reports bilateral trade USD21.49bn, +12.6% y/y, 16.7% of India's ASEAN trade. IBEF Oct-2026 profile reports USD21.47bn (exports 5.05bn, imports 16.42bn); USD0.02bn discrepancy retained, not reconciled.
- Commodity map: imports led by gems/precious stones/precious-metal articles USD4.37bn, machinery USD2.00bn, electrical machinery USD1.85bn, plastics USD1.49bn, fats/oils USD1.48bn; exports led by machinery USD811.96m, gems USD684.47m, marine products USD356.95m, vehicles USD306.77m. IBEF secondary profile, not raw DGCIS extract.
- Mapped conditional sectors: capital goods/engineering, electrical/electronics/EMS, gems/jewellery, plastics/chemicals/rubber/tyres, auto/metal/cables, seafood/pharma/food oils, tourism/logistics/fintech. JTC discussions on AITIGA, market access, UPI–PromptPay and local-currency settlement are policy context, not implemented catalysts.
- Company-specific exposure, dated issuer catalyst and synchronized NSE confirmation NOT_ESTABLISHED; no 1–5 session stock call. Trade overlay does not alter BOP A/L evidence or production.
- Report: `docs/GCR_CONTINUATION327_THAILAND_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md`; source: PIB 16-Nov-2026, Department of Commerce TIA/DGCIS portal, IBEF Oct-2026 country profile.
- Next: continue with next eligible in-cohort country only after fresh matrix/route-history preflight. THA BOP reopens only on portfolio-specific revision metadata or matched IMF observation-vintage evidence.
- Fixed cohort/denominator, ₹0 and all production invariants unchanged.


## Continuation 328 — Tier-2 South Africa India trade-to-equity transmission audit (29-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, fixed 63-country matrix, priority overlay, Library Mother File 1–53 and ZAF C215/C215A/C217–C219/C255/C298 route history. ZAF is in-cohort; existing BOP asset REVIEW/liability PASS/vintage PENDING/FULL_PASS NO retained.
- Reused all SARB/IMF numeric and FX boundary work; no IMF query, date-format/API retry, PDF re-extraction or FX arithmetic repeat. New task was separate trade-to-sector overlay.
- High Commission of India Pretoria (MoCI source) FY2025-26 Apr-Jan: exports USD5,838.84m; imports USD7,184.63m; total USD13,023.40m. FY2024-25 full year total USD18,010.42m. IBEF Apr-2026 profile separately says approximate FY26 USD15.56bn (exports 7.00bn/imports 8.56bn); kept separate, not reconciled with 10-month official table.
- IBEF profile commodities: exports led engineering USD2.90bn, petroleum products USD1.91bn, pharma USD751.17m; imports led gold USD3.09bn, coal/coke USD2.86bn, metalliferous ores USD815.27m. Page's FY26/till-Nov-2025 scope ambiguity retained; not raw DGCIS HS8 capture.
- Sector map: bullion/gems, power/cement/steel/logistics, mining/metals/copper/cables, capital goods/auto, refiners/OMCs, pharma/chemicals/plastics, paper/packaging and food. Critical-minerals symposium 17-Mar-2026 is cooperation context, not issuer catalyst.
- No issuer-specific South Africa exposure + dated catalyst + synchronized NSE evidence; no 1–5 session stock call or factor admission. BOP/matrix unchanged; ₹0; production invariants unchanged.
- Report: `docs/GCR_CONTINUATION328_SOUTH_AFRICA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md`; official sources: HCI Pretoria; Department of Commerce TIA/DGCIS; RBI Table 116; IBEF secondary commodity profile.
- Next: select next unfinished in-cohort country only after current preflight; ZAF BOP reopens only on full official Q2 FX payload plus SARB-specific BOP conversion rule.


## Continuation 329 — BGD Bangladesh India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| BGD Bangladesh | Assistant High Commission of India Rajshahi; Department of Commerce TIA/DGCIS; IBEF FY26 profile; RBI Tables 117/118; DGFT Notifications 07/2025-26 and 24/2025-26; BSS Aug/Oct-2026 trade discussions | C329: docs/GCR_CONTINUATION329_BANGLADESH_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY26 bilateral trade: AHC through Feb USD11.35bn; IBEF FY26 profile USD12.36bn; periods retained. Cotton/textiles and engineering lead IBEF export profile; selected RBI commodity corroboration; policy barriers mapped; no issuer/market signal | Do not repeat C239 Bangladesh Bank net-only PDF extraction or back-solve BOP legs; no IMF re-query/cohort rebuild; do not treat policy discussions as implemented or IBEF as raw DGCIS HS8 payload | New official raw HS8/monthly DGCIS extract with filters/vintage/hash or issuer filing plus synchronized NSE evidence; BOP only distinct official Q2 portfolio A/L dataset with revision metadata |


## Continuation 330 — BGD DGCIS HS8 raw trade-data acquisition gate (2026-11-29)
| Work item | Official route / evidence | Status | Duplicate / safety boundary | Next exact action |
|---|---|---|---|---|
| Bangladesh HS8 monthly exports/imports | TIA Data Extraction dashboard; TradeStat MEIDB Country-wise Principal Commodity wise all HSCode; C330 report | Route FOUND; interactive filters OBSERVED; raw payload NOT_CAPTURED; CAPTCHA/download NOT_EXECUTED | Do not claim C329 IBEF/RBI selected summaries are raw DGCIS. No scraping, guessed endpoints or CAPTCHA bypass. | Normal public CSV/XLSX export: FY25-26 Apr-Mar and FY26-27 Apr-Sep; Bangladesh; separate export/import; HS8; Value USDm and Volume separately; monthly split if >10k rows; hash untouched files |
| DGCIS mapping continuity | TIA page says active mapping 2026-27; visible mapping list ends at 2025-26; MEIDB warns HS codes/units may change from Apr-2026 | 2025-26 XLSX locator FOUND but bytes NOT_CAPTURED; 2026-27 mapping NOT_LOCATED; cross-Apr-2026 bridge NOT_ESTABLISHED | Do not merge HS8 codes across Apr-2026 based on descriptions or assume unit continuity. | Capture official 2025-26 workbook and 2026-27 mapping/change notice; validate splits/merges/units before longitudinal joins |


## Continuation 331 — VNM Vietnam India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| VNM Vietnam | Embassy of India Hanoi Trade & Economic Relations page (17-Jul-2026, updated 29-Oct); IBEF India–Vietnam FY26 profile (Oct-2026); India–Vietnam Joint Statement (06-May-2026) | C331: docs/GCR_CONTINUATION331_VIETNAM_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY26 bilateral trade USD18.28bn official Embassy baseline; Embassy import amount unit malformed and excluded; IBEF secondary total USD18.27bn; commodity/sector hypotheses mapped; no raw HS8 or issuer/market signal | Do not repeat VNM C59/C124 SBV Q2 dual-leg route; do not treat Embassy/IBEF commodity summaries as raw DGCIS HS8. Do not silently correct malformed Embassy unit. | Original official DGCIS HS8 monthly payload + mapping/vintage/hash; new dated bilateral commodity release; or issuer filing with synchronized NSE confirmation. BOP only on genuinely new official Q2 portfolio A/L publication/revision. |


## Continuation 332 — NPL Nepal India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| NPL Nepal | Embassy of India Kathmandu Commerce Wing Brief; DGCI&S ITJ India–Nepal Country Profile; PIB IGSC release 18-Sep-2026; Nepal Rastra Bank FY26 figures cited in DGCI&S profile | C332: docs/GCR_CONTINUATION332_NEPAL_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY2025-26 Indian-FY trade USD9,388.99m; Embassy USD9,388.98m (0.01m discrepancy retained); FY26 commodity map is separate CY2024 UN COMTRADE HS-2; Nepal domestic FY26 oil-export concentration and IGSC/power channels mapped; no issuer/market signal | Do not repeat NPL C94 NRB BPM6 XLSX route, IMF query or cohort rebuild. Do not treat CY2024 HS-2 values as FY26 HS8. Policy discussions are not implementation proof. | New official item-wise FY26 DGCIS/TRADESTAT HS8 payload + mapping/vintage/hash; a dated implemented trade-remedy/market-access/power change; or issuer filing plus synchronized NSE confirmation. BOP only on a new accessible official Q2 portfolio A/L payload and revision/vintage metadata. |

Execution decision: NPL selected as the next Tier-2 in-cohort trade-exposure overlay after C331 VNM, because the trade overlay was unfinished and NPL was explicitly named in the user-approved Tier-2 list. NPL national BOP remains BLOCKED; trade-overlay completion does not change BOP gates or aggregate admission.


## Continuation 333 — BRA Brazil India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| BRA Brazil | Embassy of India Brasília India–Brazil Relations; Consulate General of India São Paulo Trade Overview; PIB TMM release 07-Oct-2025; Embassy Brazil New Delhi recent developments | C333: docs/GCR_CONTINUATION333_BRAZIL_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | CY2025 bilateral USD15.21bn; H1 CY2026 USD8.774bn; CY2024 ComexStat commodity top-10; sector/policy channels mapped; issuer/market signal absent | Distinct trade overlay only. Do not reopen BRA Q2 BOP/BCB/IMF/Brazil Reconstruction route. Do not treat CY2024 ComexStat commodity data as FY26 HS8 or Embassy corporate presence as listed-issuer exposure. | New official period-matched HS8 commodity data/mapping; implemented trade-policy or contract change; issuer disclosure plus synchronized NSE confirmation. BOP only if new accessible official Q2 portfolio A/L payload and vintage evidence appears. |

Execution decision: BRA selected as unfinished Tier-2 in-cohort trade-to-equity overlay after C332 NPL; no prior BRA-specific overlay acceptance/fingerprint found in checked registry/search. BOP remains blocked and unchanged.


## Continuation 334 — PHL trade-to-equity overlay completed (29-Nov-2026)
- C334 Philippines selected after fresh preflight and duplicate check; fixed 63-country cohort membership confirmed. PHL trade overlay was absent in scoped repo history. C325–C333 completed overlays skipped.
- Official FY26 DGCIS TIA YTD snapshot USD2.33bn exports / USD1.57bn imports; PIB confirms USD3.9bn total. DGCI&S FY25 comparator USD2,162.05m exports / USD1,210.04m imports / USD3,372.09m total; FY24-25 commodity profile documented. Do not merge periods or call FY26 snapshot final audited full-year split.
- Conditional pharma, petroleum, tyres/auto/engineering, gold and electronics channels mapped. No issuer-specific exposure or synchronized NSE/FPI/DII confirmation; no stock signal; predictive edge UNKNOWN.
- PHL national BOP status remains DATA_CAPTURED / asset REVIEW / liability REVIEW / vintage PENDING / FULL_PASS NO / aggregate NOT_AUTHORIZED. No matrix row edited, no closed BOP route repeated.
- Report: docs/GCR_CONTINUATION334_PHILIPPINES_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md (commit a0a7affdcbcddf007b86751550974d271831ad32).
- Next: fresh matrix/queue/route-history preflight before selecting next unfinished in-cohort country. ₹0; fixed cohort denominator unchanged; no production changes.


## Continuation 335 — CHL Chile trade overlay completed (29-Nov-2026)
- CHL is fixed-cohort Tier-3 strategic commodities priority; no previous CHL trade-to-equity overlay found. C325–C334 completed overlays skipped.
- C335 report: docs/GCR_CONTINUATION335_CHILE_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md (commit eb61964ee3d7d2f9ef70e1643c39744ea25b2f0e).
- FY25 India DGCIS and calendar-2025 Chile Customs/SUBREI series retained separately; source valuation/coverage differences not reconciled. FY26 DGCIS portal tile is YTD only. Chile-source 2025 SACH commodity table shows copper concentrates USD2,222m, gold USD1,026m, iodine USD229m, molybdenum USD178m, copper anodes USD107m.
- Sector hypotheses: Indian copper/metals/cables, bullion, specialty chemicals/materials, food/pulp, pharma/autos/machinery/textiles. No issuer materiality or synchronized NSE/FPI/DII evidence; no stock call; predictive edge UNKNOWN.
- CHL national BOP remains DATA_CAPTURED, historical A/L PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED. C253 revised portfolio net is not A/L; no BDE route repeated.
- Next: fresh preflight and next unfinished in-cohort country. No cohort/production changes; ₹0; UNKNOWN never PASS.


## Continuation 336 — MEX Mexico India trade overlay completed (29-Nov-2026)
- MEX fixed-cohort member; targeted "other fixed-cohort" overlay selected due official trade/sector relevance and PTA negotiation trigger. No prior MEX trade overlay found; C325–C335 completed overlays skipped.
- C336 report: docs/GCR_CONTINUATION336_MEXICO_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md (commit ae91e9354dd4765ad5d759127b2b654d3468e49a).
- FY24-25 DGCI&S trade USD8.62bn (exports USD5.75bn/imports USD2.87bn); CY2025 Embassy brief USD11.090bn (exports USD9.13bn/imports USD1.969bn); periods not merged. RBI FY24-25 engineering USD3.5bn, auto group USD1.8bn; NITI HS30 2025 pharma exports USD0.29bn, 24.2% CAGR 2015–25.
- PTA negotiations formally launched 28-Oct-2026; not implemented. No issuer materiality / synchronized NSE evidence; predictive edge UNKNOWN; no stock call.
- MEX BOP C272 remains asset REVIEW/liability PASS, exact series/version metadata absent, same-vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED; no token/API/IMF re-query.
- Next: fresh preflight and next unfinished in-cohort country. Fixed cohort and production invariants unchanged; ₹0; UNKNOWN never PASS.


## Continuation 337 — PER Peru India trade overlay completed (29-Nov-2026)
- PER confirmed in fixed cohort; matrix BOP DATA_CAPTURED, liability numeric PASS, asset NOT_STARTED/not PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED. No prior PER trade overlay found; C325–C336 completed overlays skipped.
- C337 report: docs/GCR_CONTINUATION337_PERU_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md (commit f6eb9f38c92ad987dc0615c1902bcc163b11e379).
- FY24-25 DGCI&S trade USD5,985.07m (exports USD1,002.26m/imports USD4,982.81m); gold USD4,438.73m/89.08% of imports; bulk minerals USD428.21m. FY25-26 Embassy total USD10.02bn (exports USD1.15bn/imports USD8.87bn), item split NOT_CAPTURED; vintages not merged.
- India–Peru FTA negotiations remain ongoing; critical minerals included in negotiation chapters; no implementation. No issuer/NSE signal; predictive edge UNKNOWN; no stock call.
- Next: fresh preflight before selecting next unfinished fixed-cohort task. No matrix/cohort/production changes; ₹0; UNKNOWN never PASS.


## Continuation 338 — PER Peru DGCIS FY2025-26 HS8 acquisition/mapping gate (2026-11-29)
| Country | Source / evidence fingerprint | Status | Duplicate-prevention decision | Reopen only if |
|---|---|---|---|---|
| PER Peru | MEIDB country-wise principal commodity-wise all HSCode; TIA HS8 filters; DGCIS FY2025-26 mapping workbook locator | C338 report: docs/GCR_CONTINUATION338_PERU_DGCIS_HS8_ACQUISITION_AND_MAPPING_GATE_20261129.md | Source route and PERU/HS8/Value/Volume selectors verified; FY25-26 mapping locator found; raw mapping bytes/hash and monthly HS8 export/import payload NOT_CAPTURED. Portal says current data uses 2026-27 mapping; FY25-26 applicability UNKNOWN. | Capture original 2025-26 mapping bytes/hash and execute monthly PERU FY25-26 HS8 export/import with exact filters/vintage. Do not infer FY26 commodity split from FY25 profile; do not repeat C337 aggregate baseline or BOP liability PASS. |

Execution decision: continue the distinct Peru raw HS8 acquisition gate only. PER BOP remains asset NOT_STARTED, liability PASS, vintage PENDING, FULL_PASS=NO, aggregate NOT_AUTHORIZED. Fixed 63-country cohort unchanged. No production/selector/workflow changes.


## Continuation 339 — SAU Tier-0 SAMA October-2026 release-day / Q2 vintage gate (2026-11-29)
- SAU is Tier-0 and in the immutable 63-country cohort. SAMA calendar schedules October-2026 bulletin for 29-Nov-2026; latest surfaced official file remains September-2026 bulletin published 29-Oct. October file/new Q2 revision NOT_LOCATED/NOT_CAPTURED in this check; do not infer definitive non-publication.
- Reuse September Q2 portfolio A/L numeric PASS: assets USD9,664m; liabilities USD6,381m; both prior IMF residuals within ±USD0.5m. Q2 status estimated; same-vintage PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_CONTINUATION339_SAUDI_ARABIA_SAMA_OCT2026_RELEASE_DAY_VINTAGE_GATE_20261129.md; commit 18f9c09911628925093d405977f249e9637b9877. Do not repeat September extraction, arithmetic or IMF GET. Next: inspect October bulletin only when exposed for Q2 portfolio A/L revision and observation-vintage metadata; otherwise retain PENDING and re-rank unfinished cohort tasks by the research-only 40/25/20/10/5 score.

## Continuation 339 — LKA Sri Lanka India trade-to-equity overlay (2026-11-29)
| Country | Priority / evidence fingerprint | Status | Duplicate-prevention decision | Reopen only if |
|---|---|---|---|---|
| LKA Sri Lanka | Tier-4 regional/remittance/connectivity priority; Lok Sabha Committee Sixteenth Report (Sep-2026); HCI Colombo; Sri Lanka MFA/EDB; DoC ISFTA; MAZDOCK, APSEZ and CEAT exchange/company disclosures | C339: docs/GCR_CONTINUATION339_SRI_LANKA_INDIA_TRADE_TO_EQUITY_PRIORITY_AUDIT_20261129.md | FY26 India DoC total USD7.176bn and HS chapter leaders; calendar-2025 Sri Lankan series kept separate; ISFTA implemented with exceptions, ETCA not implemented; MAZDOCK 51% Colombo Dockyard, APSEZ 51% CWIT, CEAT Sri Lanka operations documented. No synchronized equity catalyst. | New period-matched HS8 data, implemented ETCA/tariff/policy, executed project contract, or issuer filing with synchronized NSE confirmation. Do not repeat C188 CBSL BOP routes. |

Execution decision: LKA trade overlay completed (bounded). LKA national BOP remains asset/liability PASS with vintage PENDING, FULL_PASS=NO, aggregate NOT_AUTHORIZED. Fixed 63-country cohort unchanged; no production/workflow/selector changes.


## C338 Part-2 — PER Peru HS8 acquisition remains the active explicit blocker (2026-11-29)
- C338 report updated with official TIA manual/FAQ evidence. The official Data Extraction dashboard supports FY2025-26, PERU, monthly, separate Import/Export, HS8, Value/Volume and CSV/Excel export.
- The linked FY2025-26 DGCIS mapping workbook could not be fetched from the official host; raw bytes/hash NOT_CAPTURED. TIA form submit/export did not return post-filter Peru rows in this retrieval session; raw monthly HS8 data NOT_CAPTURED.
- Do not treat method/source discovery as data acquisition PASS. Continue C338 before any Peru issuer join; do not advance the same Peru chain to signal mapping until raw data and mapping are verified. No BOP retry/cohort rebuild.
- Evidence: docs/GCR_CONTINUATION338_PERU_DGCIS_HS8_ACQUISITION_AND_MAPPING_GATE_20261129.md. Next: obtain official mapping XLSX + SHA-256 and execute the 12-month Peru FY25-26 HS8 Export and Import CSV/XLSX downloads with exact filter metadata.


## C338 Part-3 — Peru HS8 interactive CAPTCHA blocker (2026-11-29)
- Official TIA FAQ requires CAPTCHA after Submit and a second CAPTCHA at CSV/Excel download. Assistant can inspect official pages but has no interactive control of user's Chrome session in this chat. No bypass attempted.
- C338 raw Peru FY25-26 HS8 Export/Import files and mapping workbook remain NOT_CAPTURED. Do not promote extraction-method PASS to acquisition PASS.
- Continue C338 after one-time authorized CAPTCHA/download handoff; assistant performs all subsequent bytes/hash/coverage/unit/mapping/issuer QA. Paid DGCIS route remains excluded.
- Report: docs/GCR_CONTINUATION338_PERU_DGCIS_HS8_ACQUISITION_AND_MAPPING_GATE_20261129.md. ₹0, official/free source only; no production changes.


## C338 Part-4 — Peru annual HS8 data capture state (2026-11-29)
- Library contains DGCIS_DATA (1)–(5). Raw-byte SHA-256 and file sizes recorded in C338 report. Annual FY25-26 India exports to Peru: 2,646 HS8 value and quantity rows; exact HS8+description match. Annual FY25-26 India imports from Peru: 154 HS8 value and quantity rows; exact match. Annual source totals USD1,149.132m export / USD8,870.465m import. Structural QA pass; mixed quantity units must remain disaggregated.
- Monthly India-export-to-Peru file has only Apr-Feb (11 months), 2,586 HS8 codes; 60 annual HS8 codes absent. March and 12-month reconciliation pending. Do not claim complete monthly series.
- Peru-to-India import value concentration: unwrought gold 89.296%, copper ores 8.124%; no listed-issuer identity implied.
- Mapping XLSX absent from Library; source/vintage metadata absent from CSV; mapping/vintage remains UNKNOWN; issuer mapping not started.
- C338 report: docs/GCR_CONTINUATION338_PERU_DGCIS_HS8_ACQUISITION_AND_MAPPING_GATE_20261129.md. Annual value+quantity capture PASS; monthly partial; mapping/vintage pending. Continue missing March/mapping before issuer/NSE overlay.


## Cross-country DGCIS Library batch — mapping and row-grain gate (29-Nov-2026)
- DGCIS_DATA (6)–(25) are 20 additional CSVs / ten annual value-quantity pairs; 152,697 data rows; all pair sequences align. HS8 width is eight characters.
- Do not classify as ten countries yet: partner-country and import/export direction fields are missing. Repeated HS8 codes exist in all files, so unique-HS8 key/aggregation is HOLD pending identification of hidden report grain.
- Obtain country/direction/vintage/filter manifest for each pair, then resolve repeated HS8 rows before issuer overlay. Report: docs/GCR_CROSS_COUNTRY_DGCIS_HS8_LIBRARY_INVENTORY_20261129.md.


## Continuation 340 — MDA Moldova Q2-2026 source gate (29-Nov-2026)
| Country | Priority / evidence fingerprint | Status | Duplicate-prevention decision | Reopen only if |
|---|---|---|---|---|
| MDA Moldova | NBM Q2-2026 BOP release 30-Sep-2026; standard/detailed/analytic BPM6 XLSX links; IMF SDDS NSDP; prior archived IMF Q2 observations | C340 report: docs/GCR_CONTINUATION340_MOLDOVA_Q2_2026_NATIONAL_PORTFOLIO_FLOW_SOURCE_GATE_20261129.md | Official source routes and net aggregate discovered; direct XLSX retrieval failed; A/L raw transactions and same-vintage NOT_CAPTURED. Do not use IIP stocks or net totals as A/L proxies; no IMF re-query. | Auditable capture of NBM Q2 XLSX bytes/hash and exact separate portfolio A/L flow lines with vintage metadata. |

Execution decision: MDA national-source gate remains open / NOT_DONE for dual-leg numeric validation; source discovery PASS only. Fixed 63-country cohort unchanged.


## Continuation 340 Addendum — Official alternate NBM route and financial-account boundary (29-Nov-2026)
- Found the Romanian-language official NBM international-accounts release dated 30-Sep-2026. Its downloadable attachments are: Dashboard `02_Dashboard_q2_2026.xlsx`, Statistical Bulletin `03_Buletin_statistic_3_2026.xlsx`, Tables & Charts `04_Tabele_Diagrame_2026_q2.xlsx`, Annexes `05_Anexe_CI_2026_q2.xlsx`; the release also links full analytical PDF `01_NA_CI_q2_2026_CI.pdf`. These are an alternate official naming set, not the older 02_Tables_Charts / 01_Statistical bulletin filenames. Official source page: https://bnm.md/ro/printpdf/content/conturile-internationale-ale-republicii-moldova-trimestrul-ii-2026-date-provizorii
- The NBM release text states Q2-2026 financial-account net inflows EUR 896.2m, composed of net transactions reducing residents' external financial assets by EUR 769.8m and net transactions increasing residents' liabilities to nonresidents by EUR 126.4m. This is the whole financial account, not portfolio investment; do not allocate these totals to portfolio A/L.
- NBM Interactive Database report generator search-index evidence identifies report DBP22 as Balance of Payments BPM6 analytical presentation, supports Quarterly and EUR/USD, and contains distinct Portfolio investment rows: 3.2 Portfolio investment; 3.a.2 Net acquisition of financial assets; 3.p.2 Net incurrence of liabilities. This confirms the required table schema and route, but the selected-period Q2-2026 numeric output was not retrieved in this session.
- Direct open of the analytical PDF, XLSX and interactive DBP17 route still failed (cache miss/internal error). The indexed DBP22 generator page is visible but selected-period values are not exposed. Therefore no Q2 portfolio A/L number, raw file bytes, SHA-256 or vintage is claimed.
- IMF SDDS NSDP page states last update 27-Nov-2026 and reports Q2/26 portfolio investment net USD -29.00m. This is a net-only national summary statistic; it does not close the separate A/L gate.
- Status remains source discovery PASS; national dual-leg capture NOT_CAPTURED; dual-leg comparison NOT_DONE; same-vintage PENDING; MDA full acceptance NO; aggregate NOT_AUTHORIZED.


## Continuation 340 Part-4 — MDA DBP22 official series-tree boundary (29-Nov-2026)
- DBP22 officially exposes quarterly EUR/USD 2026 report configuration and distinct portfolio investment asset 3.a.2 / liability 3.p.2 series. Selected Q2 output could not be retrieved because direct open returned cache miss; no guessed API route.
- MDA remains dual-leg NOT_CAPTURED / NOT_DONE; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. NBM/IMF net-only values and IIP stocks are not proxies.
- Duplicate prevention: do not repeat DBP22 tree search or IMF retrieval. Resume only with selected-period official export/raw attachment bytes plus metadata and SHA-256. Fixed cohort unchanged.


## Continuation 69 Part-5 — Priority policy re-ranking and Peru C338 continuation (29-Nov-2026)
- Applied the research-only 40/25/20/10/5 score: bilateral scale 40%, strategic commodity/input criticality 25%, listed-sector transmission 20%, volatility/geopolitical/tariff/logistics shock 10%, data timeliness/source quality/vintage 5%. No production weights changed.
- Fixed roster check: PER is in 63-country Q2 cohort; ARE/UAE, USA, RUS, IRQ absent and therefore remain separate watchlist, not cohort candidates.
- PER evidence: FY26 bilateral trade USD10.02bn (Embassy series; not cohort-normalized), annual HS8 Peru-to-India gold+copper concentration 97.419%, listed-sector issuer materiality UNKNOWN, FTA negotiations ongoing/no implemented tariff catalyst, annual files captured but monthly/mapping incomplete. Composite score intentionally NOT_CALCULATED because comparable 63-country scale normalization and some components are unavailable.
- Continue existing C338 monthly HS8/mapping blocker before selecting another country. Official MEIDB reports Revised Final data through Mar-2026; TIA HS8 Value/Volume export route is documented but interactive CAPTCHA required on Submit and download. No bypass/paid route.
- Do not repeat C337 overlay, C338 annual-file arithmetic, IMF query or BOP asset route. No BOP/cohort/matrix/production/workflow change. C338 remains open with annual PASS, monthly partial, mapping/vintage pending.


## C339 Part-6 — SAU October-2026 publication evidence / Q2 vintage boundary (30-Nov-2026)
- Official SAMA monthly statistics page displays October-2026 bulletin published 29-Nov-2026; official release calendar corroborates due date. New publication-card evidence confirmed.
- October PDF/table not retrieved; Q2 portfolio A/L revision values and observation-specific vintage remain NOT_CAPTURED/UNKNOWN. Do not repeat September extraction or IMF GET.
- Reuse September accepted Q2 assets USD9,664m / liabilities USD6,381m and prior ±USD0.5m residual PASS; estimated Q2 vintage still PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED.
- Next: acquire official October PDF, inspect Q2 A/L and revision/vintage only; compare archived IMF snapshot only if same-vintage. Report: docs/GCR_CONTINUATION339_SAUDI_ARABIA_SAMA_OCT2026_RELEASE_DAY_VINTAGE_GATE_20261129.md.


## GCR Continuation 341 — Morocco MAR Q2-2026 FX conversion method gate (30-Nov-2026)
- Preflight re-fetched Master Continuity Ledger, GCR Master Priority Queue and Historical Task Registry; reviewed C87 MAR report and fixed 63-country matrix. Reused C87 accepted national Q2 portfolio legs, component arithmetic, archived IMF rows and hashes; no duplicate extraction or IMF query.
- Official Bank Al-Maghrib 2024 reference-rate methodology and 25-Dec-2023 press release verified. From 02-Jan-2024, daily reference USD/MAD is based on qualifying interbank market-maker transactions between 08:30–15:30, otherwise five-minute firm bid/ask observations; daily reference is published 16:15. BAM explicitly says reference rates are mainly for revaluation of foreign-currency assets/liabilities and are not intended as reference for FX transactions.
- Office des Changes 2024 annual BOP/PEF methodology confirms financial-account net acquisition/net incurrence presentation and bank settlement reports as principal source, but reviewed text does not specify the portfolio transaction USD/MAD conversion rule or quarterly aggregation. Older settlements-statistic methodology cannot be transplanted to BOP transaction flows.
- Therefore BAM reference methodology PASS as methodology discovery only; Office des Changes transaction conversion rule NOT_ESTABLISHED; Q2 daily/quarterly transaction FX series NOT_CAPTURED; no numeric MAD/USD conversion, residual or same-vintage claim. MAR remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_CONTINUATION341_MOROCCO_MAR_Q2_2026_FX_CONVERSION_METHOD_GATE_20261130.md; commit 63e09dffd0b6aa89d7e235dc05ee9d07a4dea6ee.
- Exact next: obtain official Office des Changes/BAM documentation explicitly naming transaction-flow FX conversion source/rule or official Q2 transaction conversion export; if unavailable, retain PARTIAL and advance to next unfinished in-cohort task. No matrix/cohort/production/workflow/selector changes; ₹0; official/free only; UNKNOWN never PASS.


## GCR Continuation 333 Part-2 — Brazil FY2025-26 Library HS8 payload QA / India market transmission (2026-12-01)
- Re-fetched current Master Ledger, GCR Priority Queue, Historical Task Registry, India Market Transmission Country Priority Layer, fixed 63-country cohort and matrix; re-read C333 Brazil, C334 Philippines and related Library records. C333 was previously completed as a bounded trade overlay; its explicit reopen condition permits a new official/item-level commodity dataset. Reopened only the trade overlay, not BRA BOP.
- Library country folders contain four Brazil FY2025-26 HS8 files: IMPORT value+quantity (1,630 rows each) and EXPORT value+quantity (3,750 rows each). Exact HS8+description sequence alignment PASS in both pairs; all HS codes eight digits; no duplicate HS8 keys; one export quantity Unit Name is blank; quantities have mixed units and must not be summed across units. Raw SHA-256 values and byte counts are in the C333 Part-2 report.
- Library value totals: India imports from Brazil USD8,050,427,665; exports to Brazil USD7,022,096,144; two-way USD15,072,523,809; derived India trade balance -USD1,028,331,521. Official PIB Commerce release 31-Aug-2026 reports FY25-26 bilateral trade USD15.07bn; Library sum reconciles at two-decimal-billion headline precision. PIB validates aggregate only, not the Library split.
- Import top-10 HS8 concentration = 80.645% (crude oil, cane sugar, soybean oil, iron ore, cotton, copper ore, gold, mung beans, iron/steel scrap, sesame). Export top-10 concentration = 30.031% (insecticides, diesel, medicines, fungicides, ATF, auto/motorcycle parts, agrochemicals, aluminium billets). Mixed commodity exposure creates conditional channels to refining/OMCs, sugar/edible oils, metals/mining/copper, textiles, food/agri-processing, agrochemicals, pharma, auto components and aluminium/engineering.
- Official Embassy source names Indian corporate presence in Brazil across oil & gas, automotive, IT, pharma and aluminium. This is presence evidence only; Brazil-specific listed-issuer revenue/materiality, current catalyst and synchronized NSE/FPI/DII confirmation remain NOT_VALIDATED/NOT_CAPTURED. 1–5 session edge UNKNOWN; no stock signal.
- Library workbooks lack source URL, exact extraction timestamp, filter receipt and mapping vintage. Raw pair QA PASS; provenance/vintage PARTIAL. Do not overstate publisher attribution from filename alone.
- Brazil national Q2-2026 BOP remains BLOCKED / NOT PASS due the existing BCB PA/Dataflow identity/history issue; no BOP/BCB/IMF route was retried. Fixed 63-country cohort/matrix unchanged; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_CONTINUATION333_PART2_BRAZIL_INDIA_DGCIS_HS8_LIBRARY_QA_AND_NSE_SECTOR_TRANSMISSION_20261201.md; commit c11a1422ca517d81015a3a5e081852b68a85220b.
- Next: recover Library source/filter/vintage receipt; then test Brazil-linked issuer materiality from official filings and dated NSE evidence. If no material issuer exposure/market confirmation, keep edge UNKNOWN and select next unfinished country using the 40/25/20/10/5 research-only policy and actual Library folders. No production/workflow/selector changes; ₹0; UNKNOWN never PASS.


## GCR Continuation 333 Part-3 — Brazil issuer exposure / dated catalyst check (2026-12-01)
- Reused C333 original trade overlay and C333 Part-2 Library HS8 QA; no repeated HS8 arithmetic, raw-file downloads, BOP/BCB/IMF work or cohort rebuild. BRA remains in fixed 63-country cohort; national Q2-2026 BOP remains BLOCKED / NOT PASS.
- Official Bajaj Auto FY2025-26 MD&A confirms wholly owned Bajaj Do Brasil subsidiary, nearly 32,000 CY2025 unit sales (vs >13,000 CY2024), Manaus local production, 50,000 annual capacity, >60 dealerships in 24 states and >54,000 riders. Brazil subsidiary revenue/profit share is not separately established in the reviewed MD&A. The India→Brazil HS8 motorcycle-parts line cannot be assigned to Bajaj without exporter/importer identifiers.
- Official Sun Pharma SEBI Regulation 30 disclosure dated 29-Jul-2026 confirms ANVISA approval to manufacture/market semaglutide injection in Brazil and planned launch with Hypera Pharma; Brazil semaglutide market estimate USD413m is total market, not Sun Pharma sales. Sun Pharma Brazil page confirms sales/distribution operations; actual post-approval launch status and Brazil-specific realized revenue not captured. HS8 pharma rows cannot be assigned to Sun Pharma.
- Issuer operational exposure is now CONFIRMED for Bajaj Auto and Sun Pharma, but issuer materiality and HS8 company-level attribution remain PARTIAL/NOT_ESTABLISHED. No synchronized NSE price-volume/sector RS, FX, commodity or FPI/DII response captured; Brazil 1–5 session edge UNKNOWN; no stock call.
- Report: docs/GCR_CONTINUATION333_PART3_BRAZIL_ISSUER_EXPOSURE_AND_DATED_CATALYST_VERIFICATION_20261201.md; commit 057d6329cdc5c2d3ff43b3b83c4833ddcb5ffa65.
- Next: obtain subsidiary financials / post-approval launch update and issuer-specific shipment/order evidence; then synchronize NSE and FPI/DII. If materiality remains unproven, keep UNKNOWN and advance to next unfinished Library country. No BOP/matrix/cohort/production/workflow/selector change; ₹0; UNKNOWN never PASS.



## GCR Continuation 342 — Morocco Library HS8 trade-to-equity overlay (2026-12-01)
- Completed a bounded, separate trade overlay using actual Library Morocco IMPORT and EXPORT HS8 Value/Quantity workbooks. IMPORT 320 rows (308 strict HS8); EXPORT 2,566 rows (2,513 strict HS8); exact pair sequence and duplicate checks PASS. Strict-HS8 import top-10 concentration 98.792%; export top-10 27.069%.
- FY2025-26 Library two-way trade USD3.964391bn; India import USD2.896861bn; export USD1.067530bn; derived deficit USD1.829330bn. Source extraction receipt/filter/mapping vintage PARTIAL.
- Direct official issuer links: PPL–OCP phosphate rock and phosphoric-acid supply; FACT–OCP Nutricrops DAP/TSP PO; Tata Chemicals one-third IMACID stake/capacity. HS8 rows cannot be assigned to named issuers without shipment IDs. No synchronized NSE/sector/FX/commodity/final FPI-DII event window; 1–5 session edge UNKNOWN.
- MAR Q2 national validation remains PARTIAL / NOT PASS under C341; aggregate remains NOT_AUTHORIZED. C341 conversion rule should be reopened only with new official transaction-flow FX methodology evidence.
- Next in rank order: recover source/filter/vintage receipts and build matched market/commodity panel; then advance to the next unfinished fixed-cohort country, inspecting that country's Library IMPORT and EXPORT files before sector mapping. ₹0; research-only; no production/workflow changes.



## GCR Continuation 343 — Nepal FY2025-26 Library HS8 trade-to-equity addendum (2026-12-01)
- Reopened C332 only because new Nepal country-specific FY2025-26 item-wise IMPORT/EXPORT HS8 workbooks arrived in Library; no repeat of old CY2024 UN COMTRADE HS-2 detail or C332 aggregate baseline.
- IMPORT 537 rows (516 strict HS8); EXPORT 7,891 rows (7,599 strict HS8); exact Value/Quantity pair status both 100%, no duplicate HS codes. Non-8-digit rows 21/292; export blank description and several blank/mixed units retained.
- FY26 Library totals imports USD1.942103bn, exports USD7.447117bn, two-way USD9.389220bn. DGCI&S Table 5 reports USD1.94187bn imports, USD7.44712bn exports, total USD9.38899bn; total delta +USD0.229880m retained REVIEW pending source receipt/filter/mapping hash.
- Strict HS8 import top-10 concentration 76.442%; soybean oil 51.735%; three edible-oil codes ~57.17%. Export top-10 36.701%; diesel, gasoline, other petroleum gases, DRI, ATF, rice, motorcycles/scooters, bitumen and maize dominate.
- Official IndianOil B2B pipeline/terminal projects and existing transnational pipeline establish strategic petroleum-supply channel. NTPC/NVVN official cross-border power-trading role established; no HS8 shipment attribution to either issuer.
- GCR 40/25/20/10/5 qualitative only; no composite score. No synchronized NSE/sector/FX/commodity/FPI-DII response; 1–5 session edge UNKNOWN. NPL Q2 BOP remains BLOCKED / NOT PASS; no NRB/IMF retry, cohort or production changes.
- Next: recover source/filter/mapping receipts; verify shipment counterparties; then matched market/commodity event panel. Keep C332 baseline unchanged until reconciliation is resolved.


## Continuation 344 handoff — Israel FY2025-26 bilateral HS8 trade overlay (2026-12-01)
- Selected as a bounded India Market Transmission trade overlay because all four FY26 Library files exist: Israel IMPORT Value/Quantity and EXPORT Value/Quantity. Exact pair QA PASS (1,522 import rows; 3,609 export rows); HS8-only status PARTIAL due 17 import and 126 export non8 codes; quantity units mixed and preserved.
- Library totals USD1.666238bn imports, USD2.235176bn exports, two-way USD3.901414bn. PIB FY26 headline USD3.93bn; delta USD28.586m REVIEW pending source URL/filter/mapping receipt. No issuer attribution or synchronized market response; impact NOT_RANKED and 1–5 session edge UNKNOWN.
- Detailed report: docs/GCR_CONTINUATION344_PART1_ISRAEL_FY2025_26_LIBRARY_HS8_TRADE_TO_EQUITY_ADDENDUM_20261201.md. Next action: recover source/filter/mapping provenance and reconcile aggregate; then shipment-level issuer evidence. Do not repeat pair QA absent new files.


## C345 handoff — Kazakhstan FY2025-26 Library HS8 trade overlay gap (2026-12-01)
- Bounded KAZ India bilateral HS8 audit: export Value/Quantity pair QA PASS (1,509 rows, exact HS-key/description alignment); export USD185.234m, strict-HS8 USD173.402m. Import Quantity 112 rows found; matching Import Value workbook NOT_LOCATED. Bilateral total/balance cannot be calculated; no balanced GCR score.
- KAZ Q2 BOP C144/C145 numeric PASS remains closed; C293 vintage pending remains separate and unchanged. Do not repeat BOP extraction or IMF requests.
- Next action: locate KAZ IMPORT HS8 Value workbook plus source/filter/vintage receipt, then pair with retained quantity. Report docs/GCR_CONTINUATION345_PART1_KAZAKHSTAN_FY2025_26_LIBRARY_HS8_TRADE_PAIR_GAP_AUDIT_20261201.md. Do not repeat export pair QA absent new bytes.


## C346 handoff — continue Peru monthly HS8/mapping gate (2026-12-01)
- Preflight confirms PER in fixed 63-country cohort and queue policy still directs C338 blocker completion before a new country. NLD is Tier-1 in India-trade priority layer but not in immutable 63-country cohort; do not insert it into denominator.
- Existing Library annual Peru imports/exports Value+Quantity pair PASS retained (USD8,870.465m import / USD1,149.132m export). No duplicate annual arithmetic. Monthly export remains 11/12 with March absent and 60 annual HS8 keys missing; monthly import not captured; FY25-26 mapping workbook bytes/hash absent.
- New official TIA page confirms current classification uses DGCIS 2026-27 mapping and displays mapping years through 2025-26; mapping bytes/applicability bridge still not established. Next gate: normal user-side TIA export of March + all monthly imports and original mapping bytes/hash; then issuer/NSE join. Report C346. ₹0, no CAPTCHA bypass, no production/cohort change.


## C346 handoff — continue Peru monthly HS8/mapping gate (2026-12-01)
- PER remains the active trade-data task because it is in fixed 63-country cohort and queue policy directs C338 blocker completion before selecting another country. NLD is Tier-1 in India-trade priority overlay but outside immutable 63-country cohort; do not insert it into denominator.
- Existing Library annual Peru imports/exports Value+Quantity pair PASS retained (USD8,870.465m import / USD1,149.132m export). No duplicate annual arithmetic. Monthly export 11/12 with March absent and 60 annual HS8 keys missing; monthly import not captured; FY25-26 mapping workbook bytes/hash absent.
- Official TIA page confirms current classification uses DGCIS 2026-27 mapping. The 2025-26 mapping link resolves to https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx; direct download failed, so workbook bytes/hash and FY25-26 applicability bridge remain NOT_CAPTURED/UNKNOWN. Next gate: normal user-side TIA export of March + all monthly imports and original mapping bytes/hash; then issuer/NSE join. Report C346. ₹0, no CAPTCHA bypass, no production/cohort change.


## C347 handoff — Peru official DGCIS mapping route and extraction protocol (2026-12-01)
- Continue Peru C338/C346 monthly HS8/mapping gate before next country. Library search found no new Peru March export, monthly import or mapping bytes; do not repeat annual pair QA.
- Official legacy DGCI&S site lists FY25-26 QE/PC mapping; XLSX link resolves but file bytes could not be retrieved (unsupported MIME/download failure). TIA current mapping is 2026-27; applicability bridge remains UNKNOWN. Legacy site finalised data through Aug-2026 vs TIA Sep-2026; preserve vintage distinction.
- Official FAQ confirms country-specific monthly HS8 Value/Volume CSV/XLSX extraction after normal CAPTCHA. Next: user-side PERU FY25-26 monthly Export and Import separately, all months; download mapping workbook via official legacy site. Report C347. No bypass/production/cohort change.


## C348 handoff — Library delta scan and duplicate guard (2026-12-01)
- Peru remains active queue item. New Library search found no distinct March-2026 monthly export, monthly import or FY25-26 mapping bytes; no annual pair QA repeated.
- Kazakhstan import quantity workbook is the same 112-row KAZ quantity-side gap already in C345; a duplicate copy also surfaced. No KAZ Import Value found. Do not count duplicate quantity file as new bilateral evidence.
- Next: user-side official TIA PERU monthly HS8 Value/Volume Import+Export all 12 months and FY25-26 mapping workbook bytes/hash. Then issuer/NSE join. Report C348; no bypass or production/cohort change.


## C349 handoff — Peru remains active unfinished blocker (2026-12-01)
- Re-read ledger/queue/registry/transmission/C348 and re-searched Library. Peru remains queue's active in-cohort task; do not select another country yet.
- No new Peru March-2026 monthly export, FY26 monthly import HS8 Value/Quantity or mapping bytes/hash. Existing annual pairing PASS retained. Kazakhstan Import Value still absent; existing quantity file/duplicate remains C345, not new evidence.
- Next: official TIA FY26 PERU monthly HS8 Value/Volume Import and Export separately, all 12 months, plus FY25-26 mapping workbook. Preserve receipt, currency/unit, timestamp, raw bytes/hash. Report C349; no bypass/production/cohort change.


## C350 handoff — Peru official TRADESTAT source gate (2026-12-01)
- Official Department of Commerce TRADESTAT MEIDB Export/Import country-wise pages show Jan-2018–Sep-2026 coverage, Revised Final through Mar-2026, Final through Sep-2026 (updated 18-Nov-2026). March-2026 is in published coverage, but no Peru-specific FY25-26 monthly HS8 raw export/import payload has been captured in Library.
- Peru remains active in-cohort blocker; no annual PASS rerun. Monthly Export 11/12; 60 annual HS8 keys absent in known monthly extract; monthly Import and FY25-26 mapping workbook bytes/hash NOT_CAPTURED. DGCIS finalized data homepage through Aug-2026; preserve vintage distinction.
- Next: normal user-side TIA/TRADESTAT export for PERU FY25-26 monthly HS8 Value/Volume, Import and Export separately, all 12 months, plus original FY25-26 mapping workbook; retain filter receipt, Year Type, currency/unit, timestamp, bytes/hash. Then QA, issuer transmission, synchronized NSE market response. Report C350. ₹0; no CAPTCHA bypass, workflow dispatch, production or cohort change.

 
## C351 handoff — mandatory Library trade-detail gate and Peru continuation (2026-12-01)
- For every fixed-cohort country-to-India-equity comparison, mandatory country-specific Library records are IMPORT_HS8 Value+Quantity and EXPORT_HS8 Value+Quantity. Preserve direction, HS8, period, currency/unit, vintage, source receipt and hash; QA pair alignment, coverage, keys and units. Missing direction/pair => PARTIAL/NOT_RANKED. Commodity-to-sector is hypothesis only; issuer evidence and synchronized NSE event confirmation are separate gates.
- Research-only policy weights retained: 40% bilateral trade scale, 25% strategic commodity/input, 20% Indian listed issuer earnings transmission, 10% shock/policy/logistics, 5% source timeliness/quality. No normalized composite without comparable cohort data; no production weight changes.
- Reuse Peru annual Library PASS: export 2,646 paired HS8 rows, USD1,149.132m; import 154 paired HS8 rows, USD8,870.465m; gold+copper import concentration 97.419%. Do not repeat pair QA. Monthly Export 11/12, 60 annual keys absent in known monthly extract; monthly Import and mapping bytes/hash NOT_CAPTURED.
- C344 Israel and C345 Kazakhstan evidence reused, not rerun. Peru remains active in-cohort blocker. Next user-side official TIA/TRADESTAT PERU FY25-26 monthly HS8 Value/Volume Import and Export separately, all 12 months, plus original FY25-26 mapping workbook; then QA and issuer/NSE join. Report C351. ₹0; no CAPTCHA bypass, workflow, production or cohort changes.

 
## C352 handoff — Peru Library delta unchanged; user-side official TIA export required (2026-12-01)
- Re-read C351/C350/C349 and searched Library for Peru March-2026 monthly Export HS8, FY25-26 monthly Import Value/Quantity and original mapping workbook. No new raw payload/mapping bytes found; repeated DGCIS_DATA (1).csv hits are the same existing file. Annual Import/Export pair PASS retained; no duplicate QA.
- Peru remains active unfinished item. Monthly Export 11/12; March raw file NOT_CAPTURED; 60 annual HS8 keys absent in known monthly export extract; monthly Import and FY25-26 mapping bytes/hash NOT_CAPTURED; mapping applicability UNKNOWN. Issuer/NSE NOT_STARTED; edge UNKNOWN.
- Next user-side official TIA/TRADESTAT CAPTCHA flow: PERU FY2025-26, monthly, HS8, Value+Volume, Import and Export separately, all 12 months; obtain original FY25-26 DGCIS mapping workbook. Preserve filters, Year Type, currency/unit, timestamp, original bytes/hash; upload for QA and issuer/NSE join. No bypass/automation/paid route.
- C351 mandatory Library rule remains across fixed 63 cohort: use each country's own IMPORT_HS8 Value+Quantity and EXPORT_HS8 Value+Quantity before India equity comparison. 40/25/20/10/5 research-only; no fabricated score.
- Report C352: docs/GCR_CONTINUATION352_PART1_PERU_LIBRARY_DELTA_AND_USER_EXPORT_BLOCKER_20261201.md. No cohort/production/workflow/selector change; ₹0; UNKNOWN never PASS.


## C353 handoff — Peru FY2026-27 Apr-Sep Library trade update (2026-12-01)
- Peru remains active in-cohort work item. Four new FY2026-27 Apr-Sep Library workbooks found and fully raw-QA'd: Import Value/Quantity 136 paired rows; Export Value/Quantity 2,240 paired rows; exact key/description/country/Sr.No. alignment PASS; duplicates 0. Strict HS8 126/136 import and 2,225/2,240 export; non8 codes require mapping review.
- Six-month India imports from Peru USD4.132991bn; exports to Peru USD0.739397bn; simple merchandise deficit USD3.393594bn. Import top-10 concentration 99.399% (gold 82.654%, copper ore 14.621%); export top-10 51.485%. Mixed quantity units not aggregated.
- New FY26-27 data does not close older FY25-26 monthly/mapping blocker. Current FY26-27 coverage Apr-Sep only (6/12); TIA extraction receipt and applicable 2026-27 DGCIS mapping bytes/hash not captured; issuer-specific HS8 attribution and synchronized NSE event panel NOT_STARTED; 1-5 session edge UNKNOWN/NOT_RANKED.
- Next: acquire remaining FY26-27 monthly pairs when published, mapping/receipt QA, then named issuer evidence and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII panel. Do not repeat C353 pair QA absent new bytes. Report docs/GCR_CONTINUATION353_PART4_PERU_FY2026_27_LIBRARY_HS8_TRADE_TO_INDIA_EQUITY_AUDIT_20261201.md. ₹0; no cohort/production/workflow/selector/ranking change.


## Cross-system handoff — Continuation 71 Daily Alert Research Backlog (2026-12-01)
- This is a V11.3/V11.4 research backlog handoff, not a GCR country-ranking task. GCR country queue and fixed 63-country cohort are unchanged; existing Peru work remains as previously recorded.
- Alert-derived cross-engine guardrail: V11.4 Historical Behavioural Selector NOT VALIDATED; V11.3 Cost-aware Trade Replay UNKNOWN / NOT_AUTHORIZED; GCR UNKNOWN / BLOCKED with Macro-Geo P0 6/8 and no synchronized vintage-aligned panel. No GCR boost or normalized score.
- Calendar/maturity issue is carried by existing immutable lesson `PW-LSN-20261125-001`, OPEN / UNRESOLVED; do not create a duplicate. Expected regression `calendar_aware_tracker_regression.json`; require official NSE session spine, exact H+1/H+3/H+5 valid sessions and populated matching `OUTCOME_LAST_DATE`.
- Full-NSE discovery backlog: point-in-time ledger, unique-symbol vs signal-row reconciliation, target-wise denominators, universe missed-winner and false-positive audit. Expected artifacts: `point_in_time_decision_ledger_audit.json`, `universe_missed_winner_reconciliation.json`, `missed_winner_root_cause_audit.json`. Without full inclusion/exclusion ledger and per-symbol trace, missed-winner attribution UNKNOWN.
- Mover chronology leads remain observation-only and do not alter GCR or production logic. No country-to-equity mapping or issuer transmission is inferred from these alert cases.
- Continuation report: `docs/RESEARCH_BACKLOG_CONTINUATION71_DAILY_ALERT_KNOWLEDGE_INTEGRATION_20261201.md`; detailed existing lesson addendum in `docs/FAILURE_LESSONS_LEARNED_20261125.md`.
- ₹0; free official sources; no synthetic data, look-ahead, paid services or workflow dispatch. No production selector/ranking/threshold/CORE-672/Engines/IPO-PLX change. GCR priority weights, cohort and country-specific Library gates unchanged.


## Continuation 355 — Peru mapping arrival / FY-vintage crosswalk gate (2026-12-02)
- User-uploaded `/Peru/HS8_MAPPING/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx` now confirmed; raw SHA-256 `0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8`; EXPORT and IMPORT tabs are explicitly FY2025-26.
- Compared with retained C353 FY26-27 Apr-Sep strict HS8 keys: IMPORT mapping coverage 124/126; EXPORT 2,216/2,225. Unmatched codes are recorded in C355. File presence/code coverage does NOT prove FY26-27 mapping applicability; that remains UNKNOWN until official vintage applicability or FY26-27 mapping bytes are evidenced.
- Reuse C353 pair QA PASS; do not repeat. Peru remains active. FY25-26 March Export and full-year monthly Import gaps remain; FY26-27 only Apr-Sep captured. Issuer-specific HS8 attribution and synchronized NSE/event panel remain NOT_CAPTURED; 1-5 session edge UNKNOWN/NOT_RANKED.
- C355: `docs/GCR_CONTINUATION355_RESEARCH_VERIFICATION72_PART4_PERU_MAPPING_ARRIVAL_CROSS_VINTAGE_HS8_AUDIT_20261202.md`. No BOP status, fixed cohort, priority weights, workflow, production or selector changes; ₹0; UNKNOWN never PASS.


## C356 — Research Verification 72 Part-6: 63-country trade overlay preflight (2026-12-02)
- Re-fetched current Ledger, queue, C355, 63-country baseline and trade-priority layers; inspected /Peru Library. Reused all existing accepted pair-QA and country overlay work. No duplicate QA.
- Peru remains the active unfinished in-cohort trade-data gate. C355 FY25-26 mapping file is present (raw SHA-256 0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8), but FY26-27 applicability UNKNOWN; code-presence 124/126 Import and 2,216/2,225 Export only. Resolve unmatched codes only with applicable official mapping. FY25-26 March Export and 12-month monthly Import gaps remain; FY26-27 only Apr-Sep captured. Next: official mapping-vintage evidence and official user-side monthly payload/filter receipt; then issuer filings/materiality and synchronized NSE event panel.
- Full fixed-63 country trade-overlay inventory and comparable product matrix remain NOT_COMPUTED / NOT_CERTIFIED. Do not use Library folder presence as four-file QA. Require each country's own Import Value+Quantity and Export Value+Quantity strict-HS8 files, period, source receipt, currency/unit, mapping vintage and hashes. Missing direction/pair => PARTIAL/NOT_RANKED.
- Keep research-only 40/25/20/10/5 lens; no normalized score until comparable cohort data. Commodity-sector links are hypotheses; issuer and synchronized market confirmation separate gates. No stock call.
- Detailed report: docs/GCR_CONTINUATION356_RESEARCH_VERIFICATION72_PART6_63_COUNTRY_TRADE_TO_EQUITY_COMPARISON_PREFLIGHT_AND_PERU_GATE_20261202.md. ₹0; no CAPTCHA bypass, cohort/BOP/production/workflow/selector/ranking changes; UNKNOWN neither PASS nor FAIL.


## C357 — Research Verification 72 Part-7 fixed-63 trade inventory gate (2026-12-02)
- Immutable cohort CSV reopened: exact 63 members, all A_NFA_T/L_NIL_T panel entries present; this is IMF membership only. No cohort modification.
- Recursive Library inventory timed out; roots contain aliases/duplicates/non-cohort folders. No four-file-complete country count or all-63 top-product matrix can be certified from folder presence. Existing overlay work reused; periods and gates differ.
- Peru remains current active queue blocker; mapping-vintage applicability UNKNOWN, Import 124/126 and Export 2216/2225 code-presence only; unmatched codes unresolved; FY25-26 March Export and full-year monthly Import missing; FY26-27 Apr-Sep only. Await official mapping vintage and user-supplied official monthly files/filter receipt; no CAPTCHA bypass.
- All-63 manifest and comparison NOT_COMPUTED / NOT_CERTIFIED. Require per-country IMPORT/EXPORT Value+Quantity strict-HS8 files, source receipt, period, currency/unit, mapping vintage, pair QA and SHA-256. Issuer evidence and synchronized market confirmation separate. Report: docs/GCR_CONTINUATION357_RESEARCH_VERIFICATION72_PART7_FIXED63_COHORT_LIBRARY_TRADE_INVENTORY_GATE_20261202.md. ₹0; no cohort/BOP/production/workflow/selector/ranking changes; UNKNOWN never PASS.


## Continuation 358 — GCR fixed-63 trade-to-equity comparison (2026-12-02)
- Current active dependency unchanged: Peru FY25-26 mapping-vintage applicability and missing monthly-source gate. Reuse C353 pair QA and C355 mapping/code-presence evidence; do not rerun PASS work.
- No new official evidence in Part-8. Keep Peru PARTIAL / NOT_RANKED; no switch to another country and no duplicate acquisition attempt.
- Fixed-63 four-file Library manifest, completeness count, comparable top-HS8 matrix and country ranking remain NOT_COMPUTED / NOT_CERTIFIED. Isolated country file snippets and root folders are not sufficient evidence.
- Next acceptance inputs: official FY26-27 effective mapping proof/bytes; official FY25-26 March Export and complete monthly Import Value+Quantity with filter receipt, if available through normal user-side access. Then continue HS8/pair QA, issuer attribution and synchronized market panel.
- Part-8 report: docs/GCR_CONTINUATION358_RESEARCH_VERIFICATION72_PART8_FIXED63_TRADE_TO_EQUITY_ACTIVE_BLOCKER_AND_LIBRARY_DELTA_20261202.md; commit 8f4973ac2aecdb0996ab30a809ce36d18ffcacab.
- Research-only 40/25/20/10/5 unchanged; ₹0; no workflow/production/selector/ranking/cohort changes. UNKNOWN neither PASS nor FAIL.


## C359 handoff — Research Verification 73 Part-1 Peru mapping-vintage notice / fixed-63 gate (2026-12-02)
- Fresh official MEIDB notice states ITC HS codes may be dropped/re-allocated and units may change from Apr-2026. This proves a transition boundary, not that FY25-26 DGCIS mapping is valid for FY26-27. Effective FY26-27 mapping proof/bytes remain NOT_CAPTURED; applicability UNKNOWN/NOT_ACCEPTED.
- Reopened /Peru Library: no new official monthly payload/filter receipt or mapping-vintage proof. Reuse C353 FY26-27 Apr-Sep pair QA PASS and C355 mapping raw hash/code-presence results (Import 124/126; Export 2,216/2,225); do not rerun. FY25-26 March Export and complete 12-month monthly Import Value+Quantity remain missing.
- Immutable cohort re-read: 63 rows / 63 unique codes; unchanged. Peru remains active blocker. Issuer-level attribution and synchronized market transmission UNKNOWN. All-63 four-file manifest and Top-HS8 matrix NOT_COMPUTED / NOT_CERTIFIED.
- Next: official FY26-27 effective mapping proof/bytes and ordinary user-side official FY25-26 March Export + full monthly Import Value/Quantity with filter receipt, if available. No CAPTCHA bypass. Report: `docs/GCR_CONTINUATION359_RESEARCH_VERIFICATION73_PART1_PERU_VINTAGE_NOTICE_AND_FIXED63_PREFLIGHT_20261202.md`. ₹0; no cohort/BOP/production/workflow/selector/ranking change; UNKNOWN never PASS.


## C360 — Uruguay Library HS8 trade-pair audit (2026-12-02)
- New four-file country-specific Library set inspected. IMPORT pair 81/81 rows, exact key/description sequence, zero duplicates, HS8 80/81 (one 7-digit retained): pair PASS / HS8 PARTIAL. EXPORT pair Value 802 vs Quantity 996; 194 quantity-only codes, zero duplicates, common-code descriptions align; pair FAIL / NOT_ACCEPTED. Do not use the export pair for ranking.
- FY25-26 Value-file totals (provisional, no portal receipt): imports from Uruguay USD289.547124m; exports USD143.641618m. Top import lines crude petroleum, saw logs, other logs. Top export Value-only leads 1000–1500cc cars, edible vegetable oils, <=1000cc cars; export pair failure prevents acceptance.
- Provenance/mapping vintage, issuer-specific shipment/materiality and synchronized market panel absent. Uruguay PARTIAL / NOT_RANKED. Report: docs/GCR_CONTINUATION360_URUGUAY_LIBRARY_HS8_TRADE_PAIR_AUDIT_AND_63_COUNTRY_INVENTORY_DELTA_20261202.md.
- Peru remains the active unresolved mapping/monthly-source blocker; C353/C355 accepted QA reused. Uruguay is recorded as a new Library evidence delta, not a replacement for the Peru blocker. All-63 manifest and comparable Top-HS8 matrix remain NOT_COMPUTED / NOT_CERTIFIED.


## GCR Continuation 361 — Serbia Library HS8 trade-pair audit (2026-12-02)
- SRB is in the immutable 63-country cohort. Reused C233 Serbia BOP source-boundary work; this is a distinct India bilateral trade overlay, with no BOP/IMF/cohort retry. Repository search found no prior Serbia trade-to-equity overlay acceptance.
- Library contains four FY2025-26 files. IMPORT Value/Quantity 217/217; all SERBIA; 217 common codes, zero duplicates, zero description mismatches; HS8 212/217 in both; five 7-digit source codes retained unchanged. Import pair alignment PASS; HS8 PARTIAL; provenance/vintage NOT_ACCEPTED.
- EXPORT Value/Quantity 990/997; 990 common codes, 7 quantity-only, zero value-only, zero duplicates, zero description mismatches among common codes; HS8 981/990 Value and 988/997 Quantity; nine 7-digit codes retained unchanged. Export pair PARTIAL / NOT_ACCEPTED.
- Provisional FY25-26 monthly USD Value-file totals (no portal receipt): India imports from Serbia USD47.067600m; exports USD103.293240m; combined USD150.360840m; derived surplus +USD56.225640m. Import top line rotating electric plant parts USD28.669m (60.91%); export leads include compressor parts USD12.872m, turbojet parts USD9.153m and HS93069000 USD9.071m. Export Value-only lines remain descriptive due to 7 quantity-only codes.
- Source/filter receipt, mapping vintage, issuer-specific counterparty/materiality and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII evidence absent. Serbia PARTIAL / NOT_RANKED; no 1–5 session edge or stock call. Report: docs/GCR_CONTINUATION361_SERBIA_LIBRARY_HS8_TRADE_PAIR_AUDIT_AND_63_COUNTRY_INVENTORY_DELTA_20261202.md; commit 68158437e6a225a0f4cd9dd434661d69fd7a5ba3.
- Peru remains a separate active blocker under C359; C353/C355 accepted QA reused. No fixed-cohort/BOP/production/workflow/selector/ranking/invariant change; ₹0; UNKNOWN never PASS.


## GCR Continuation 362 — Nigeria Library HS8 trade-pair audit (2026-12-02)
- NGA is in the immutable 63-country cohort. Reused C202 Nigeria national-BOP comparison; this is a distinct bilateral merchandise overlay. Repository search found no prior Nigeria trade-to-equity HS8 overlay acceptance.
- Library four-file FY25-26 set inspected. IMPORT Value/Quantity 373/373; all NIGERIA; 373 common codes, zero duplicates/description mismatches; HS8 357/373; 16 non8 retained unchanged. EXPORT Value/Quantity 996/996; 996 common codes, zero duplicates/description mismatches; HS8 954/996; 42 non8 retained unchanged. Both pair alignments PASS; HS8 PARTIAL; provenance/vintage NOT_ACCEPTED.
- Provisional FY25-26 USD Value-file totals (no portal receipt): India imports from Nigeria USD5,895.840m; exports USD541.144m; combined USD6,436.984m; derived deficit USD5,354.696m. Import leaders: crude petroleum USD4,089.135m (69.36%), LNG USD1,190.607m (20.19%), cashew nuts USD261.065m (4.43%), fertilizer-grade urea USD163.796m (2.78%). Export leads: three-wheelers USD128.947m (23.83%), specified antimalarial medicines USD32.749m (6.05%), synthetic-fibre dresses USD17.473m (3.23%), ferro-silico-manganese USD15.555m (2.87%).
- Energy imports dominate: crude + LNG approximately 89.55% of Nigeria import Value-file total. Product-to-sector channels documented, but no issuer-specific Nigeria shipment/counterparty/materiality, source/filter receipt, mapping-vintage or synchronized NSE/FX/commodity/VIX/final FPI-DII evidence. Nigeria PARTIAL / NOT_RANKED; no 1–5 session edge or stock call.
- Report: docs/GCR_CONTINUATION362_NIGERIA_LIBRARY_HS8_TRADE_PAIR_AUDIT_AND_63_COUNTRY_PRODUCT_PRIORITY_20261202.md; commit 2a8a76afead63e83f72a24e3c64243d9a0f203eb.
- Peru remains a separate active blocker under C359; C353/C355 PASS reused. No cohort/BOP/production/workflow/selector/ranking/invariant change; ₹0; UNKNOWN never PASS.


## GCR Continuation 363 — Peru FY2025-26 V3 mapping and Hindalco country-origin bridge (2026-12-02)
- Mandatory preflight re-read current Ledger, Priority Queue, Historical Task Registry, immutable fixed-63 cohort and C359/C356/C355/C353/C358. Peru remains the active in-cohort blocker; no country switch. Cohort remains 63 unique codes; no BOP or cohort change.
- New Library evidence after C359: V2 mapped Import/Export, V2 QA and Peru India Market Impact Matrix. Full raw FY25-26 annual pair QA: Import 154/154 and Export 2,646/2,646; exact row sequence and Sr.No/HSCode/description/country keys; all PERU; zero duplicate codes. USD totals Import 8,870,464,667; Export 1,149,132,060.
- V2 defect found: leading-zero restorations were recorded in QA but not propagated into the mapping join; 14 Import and 23 Export mapped rows had blank commodity groups. V2 outputs not accepted as final; originals left untouched.
- Corrected V3 joins on explicit Normalized HS8. Import mapping joins 154/154; 14 verified leading-zero restorations; 0 unresolved. Import exceptions: 17 description mismatches, 1 unit mismatch, 1 mapping unit missing. Export joins 2,645/2,646; 22 verified leading-zero restorations; one unresolved 7-digit 3049900. Export exceptions: 265 description mismatches, 28 unit mismatches, 3 mapping-unit-missing. Both remain PARTIAL_PASS; no silent correction or unit conversion.
- V3 workbook SHA-256 c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d; saved Library /Peru/QA/PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx; Library file id file_000000007b088211967ca21795cb59ac. Workbook contains normalized mapped rows, QA, exception tabs, Top50 import/export and issuer bridge.
- FY25-26 import basket: unwrought gold HS71081290 USD7,920.946m (89.30%); copper ores HS26030000 USD720.593m (8.12%); tin primary forms USD64.784m (0.73%). Gold+copper=97.42% of Peru-origin import value. Exports led by passenger cars 1000-1500cc USD125.396m (10.91%), motorcycles 75-250cc USD69.731m (6.07%), grey cotton yarn USD66.859m (5.82%), three-wheelers USD59.761m (5.20%), cotton yarn USD51.657m (4.50%), coir pith USD48.192m (4.19%), and other medicaments USD43.041m (3.75%).
- New official issuer-origin evidence: Hindalco Copper Business Supply Chain Due Diligence Report (1-Aug-2024 to 30-Sep-2025) explicitly lists Peru among copper sourcing countries; scope covers Dahej Copper Unit and upstream copper concentrate/cathode suppliers. This verifies country-origin link, but not Peru-specific tonnage, supplier, purchase value, share, HS8 customs match or earnings materiality. Hindalco = COUNTRY_ORIGIN_VERIFIED / MATERIALITY_UNKNOWN. Adani Kutch Copper 0.5 MTPA capacity verified but Peru sourcing not; HCL sector benchmark only. Gold-sector watch names remain unverified for Peru sourcing.
- WITS/UN Comtrade CY2025 HS260300 India imports from Peru USD668.599m / 230.612m kg; 12.70% value and 16.06% quantity share of India's HS260300 imports. Calendar-year HS6 benchmark not mixed with FY25-26 HS8 figures. DGCIS TIA says current data uses 2026-27 mapping; FY25-26 map is not assumed valid for FY26-27.
- FY25-26 extraction receipt/filter timestamp remains absent; FY26-27 effective mapping bytes/bridge absent; FY25-26 March Export and full 12-month monthly Import Value+Quantity absent. FY26-27 remains Apr-Sep only, C353 pair QA reused. Issuer materiality and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII remain UNKNOWN; no country score, stock signal or 1-5 session edge.
- Detailed report: docs/GCR_CONTINUATION363_PERU_FY2025_26_MAPPING_V3_NORMALIZATION_FIX_AND_HINDALCO_ISSUER_BRIDGE_20261202.md; commit f4c504e63cb813b2a082fdb14092a1c6e232d65c.
- Next queue remains Peru: FY26-27 official effective mapping proof/bytes; FY25-26 missing monthly payloads and official filter receipts; issuer materiality only from permitted official disclosures; synchronized market panel only after issuer link. ₹0; fixed 63 cohort and all production invariants unchanged; UNKNOWN never PASS.


## GCR Continuation 364 — Peru issuer evidence correction and India–Peru FTA catalyst status (2026-12-02)
- Mandatory preflight re-read current Ledger, Priority Queue, Historical Task Registry, fixed-63 cohort and C363; Peru remains active queue dependency. No PASS raw pair QA repeated; C353/C363 reused. Fixed cohort 63 unique; no membership change.
- Corrected C363 issuer bridge: Hindalco official Copper Business Due Diligence Report (Aug-2024–Sep-2025) covers Dahej and upstream concentrate/cathode suppliers and explicitly lists Peru as a sourcing country. Company-primary country-origin verified; supplier/tonnage/spend/share/customs HS8/earnings materiality remain undisclosed.
- Adani/Kutch Copper: Reuters 01-Mar-2024 reports planned concentrate sourcing agreements with miners/traders in Peru, Chile and Australia; Reuters 05-Dec-2025 reports Adani and Hindalco at early-stage Peru copper investment exploration. These are reported plans, not proof of actual Peru shipment or executed contract. Status revised from "sector-capacity watch only" to "REPORTED PROCUREMENT PLAN / INVESTMENT EXPLORATION; EXECUTION UNKNOWN".
- Hindalco additional lead: Reuters 11-May-2026 attributes to Peru's ambassador that Hindalco was looking to buy copper and trying to negotiate; company did not immediately respond. Status REPORTED NEGOTIATION, not executed/quantified.
- Hindustan Copper remains sector benchmark only; no Peru-origin sourcing link established.
- India–Peru FTA: official PIB confirms 9th negotiation round 03–05 Nov 2025 including critical minerals. Government answer 06-Feb-2026 still lists FTA under negotiation. Commerce Minister statement reported 04-Jul-2026 says unlikely soon due to market-access concerns. Latest located Reuters update 11-Sep-2026 says Peru awaited India's response to a counterproposal and hoped to sign in 2027. Status NEGOTIATION / COUNTERPROPOSAL PENDING; NOT SIGNED / NOT IMPLEMENTED; no tariff benefit booked.
- No 1–5 session signal or country ranking; actual company volumes and market transmission remain UNKNOWN. Peru mapping/monthly-source blockers unchanged. ₹0; fixed cohort and all production invariants unchanged.
- Detailed report: docs/GCR_CONTINUATION364_PERU_ISSUER_EVIDENCE_CORRECTION_AND_FTA_CATALYST_STATUS_20261202.md; commit 0eb8ad51bba47702cb5fb33ba0f54e3de7f2619e.

## Continuation 365–366 — Peru trade-to-equity blocker handoff (2026-12-02)
- C365 accepted only as national HS260300 CY2024/CY2025 origin-share evidence: Peru share rose 6.76%→12.70% by value and 8.87%→16.06% by quantity. Peru-reporter discrepancy retained. No issuer materiality or stock signal.
- C366 confirms TIA's current 2026-27 classification statement but no visible 2026-27 DGCIS mapping download among reviewed public links. DGFT policy notifications are not statistical mapping. FY26-27 mapping remains NOT_ACCEPTED / UNKNOWN.
- Active highest-priority country task remains PER (Peru); do not switch country or repeat accepted C353 pair QA / C363 V3 join / C365 HS6 comparison / C366 portal review.
- Next executable sequence:
  1. Recheck Library for newly arrived official DGCIS 2026-27 QE/PC mapping bytes or a user-side portal export with effective-vintage evidence; if absent, retain UNKNOWN and do not reuse FY25-26 mapping.
  2. Inspect newly arrived Peru FY26-27 Apr-Sep four source files only for source metadata/filter receipt and exact six-month Value/Quantity reconciliation; reuse existing C353 pair QA and do not repeat unchanged row pairing.
  3. Obtain missing FY25-26 March Export and complete monthly Import Value+Quantity files plus source-side Peru/direction/FY/month/HS-level/filter/export receipt. No CY substitution.
  4. Continue issuer materiality only from official company disclosures/contract or shipment evidence; Hindalco country-origin remains verified but Peru-specific quantity/value/materiality UNKNOWN; Adani reported plans/negotiations are not execution.
  5. Only after the above gates, build synchronized issuer/sector/FX/commodity/VIX/final FPI-DII transmission. All-63 four-file manifest and comparable Top-HS8 matrix remain NOT_COMPUTED / NOT_CERTIFIED; no rank or composite.
- Stop rule: if official mapping/receipts/monthly payloads are not accessible, document the exact blocker and move only to independent tasks explicitly ranked above Peru by a newly fetched queue; do not manufacture evidence or claim completion.
- C365 report commit 2a8e1f2086b3b54e5b9a344237c3b9a92040488c; C366 report commit 331187af112a6b73d52f95e48021fb949e099924. C365/C366 details are in Master Ledger.

## Continuation 367 — Peru source-metadata and issuer evidence refresh (2026-12-02)
- C367 reopened the four FY26-27 Apr-Sep Library workbooks. Their SHA-256 hashes exactly match C353; reuse C353 pair alignment PASS, do not rerun. Import 136 rows, Export 2,240; HS8 partial 126/136 and 2,225/2,240; source receipts/filters/extraction timestamp absent. Six-month Value bridge reproduces C353 (Import USD4,132.991m; Export USD739.397m).
- TIA page refreshed: current classification uses 2026-27 mapping but visible download list still through 2025-26. DGCI&S finalized/PC data through Aug-2026; MEIDB through Sep-2026; FTSPCC through Oct-2026. These are coverage statements, not missing mapping or source receipt proof.
- Issuer update: Adani/Kutch's reported Attero domestic recycled-anode agreement (Nov-2026) and Chile Codelco supply are not Peru-origin. Hindalco Peru country-origin remains disclosed, but Peru-specific volumes/value/materiality UNKNOWN. No verified executed Peru deal.
- Active priority remains PER. Next: (1) normal user-side official TIA export receipt/filter evidence or official FY26-27 mapping bytes; (2) FY25-26 March Export and full 12-month Import Value+Quantity payloads with receipts; (3) official Peru-origin issuer contract/shipment and materiality; (4) synchronized market panel only after issuer gate. Do not repeat C353 pair QA, C355 mapping code-presence, C365 CY HS6 comparison or C366 public mapping-page review without changed evidence.
- Fixed-63 manifest / comparable Top-HS8 matrix remain NOT_COMPUTED / NOT_CERTIFIED. No score/rank or stock signal; UNKNOWN remains neither PASS nor FAIL.


## Continuation 368 — PER official TIA extraction route documented (2026-12-02)
- Rechecked Library for official FY26-27 mapping bytes, extraction/filter receipts and missing FY25-26 monthly payloads; no new qualifying source bytes surfaced. Reused C353/C355/C363/C365/C366/C367; no duplicate QA.
- New executable path is now documented from official TIA FAQ/manual: user-side Peru, FY, month, Import/Export, HS8, Value/Volume and currency filters; inspect Filter Parameter; submit and manually enter CAPTCHA; download original Excel/CSV; retain URL, filters, timestamp, vintage, raw bytes and SHA-256. Monthly extraction is supported. Do not bypass CAPTCHA.
- DGCIS free PC query is a separate evidence route, not a substitute for HS8 mapping or missing monthly HS8 payloads.
- Active Peru blockers remain: official 2026-27 mapping/effective-vintage proof; FY25-26 March Export and full-year monthly Import Value+Quantity with receipts; Peru-specific executed issuer shipment/contract/materiality; then synchronized market panel. C353 pair QA and C363/C365/C366/C367 checks remain closed absent new evidence.
- Fixed-63 manifest / comparable Top-HS8 matrix remain NOT_COMPUTED / NOT_CERTIFIED. No rank or stock signal. Report: docs/GCR_CONTINUATION368_PERU_OFFICIAL_TIA_EXTRACTION_ROUTE_AND_MISSING_EVIDENCE_GATE_20261202.md (commit c7273486172da1ab842db4b9c71e2b72758e16f4). ₹0; invariants unchanged.


## C368A correction — Peru FY26-27 raw four-file Library set located (2026-12-02)
- Correction to C368: targeted Library search confirms all four Peru FY2026-27 Apr-Sep HS8 raw files are already present: Import Value, Import Quantity, Export Value, Export Quantity. C368's claim that no raw files surfaced was too broad; the files existed and are now explicitly indexed here.
- These are 6/12-month snapshots only. C353 pair alignment PASS and C367 exact hashes/Value bridge are reused; no duplicate QA. FY26-27 DGCIS mapping/effective-vintage and official filter receipt remain separate NOT_CAPTURED / UNKNOWN gates. Do not describe these four files as absent.
- FY25-26 missing March Export and full 12-month Import Value+Quantity remain outstanding. Continue issuer materiality gate thereafter. Report C368 remains the official extraction route; C368A correction is recorded in Ledger and Registry. No rank/stock signal.


## Continuation 369 — PER Peru FY26-27 HS8 cross-vintage diagnostic (2026-12-02)
- All four FY26-27 Apr-Sep raw files exist; reuse C353/C367 pair QA. FY25-26 annual Peru import/export value/quantity files, mapping workbook and a FY25-26 DGCIS_DATA (3).csv were also found in /Peru; they are not FY26-27 mapping evidence.
- FY25-26 mapping code-presence diagnostic only: Import 124/126 strict HS8 (98.41%), Export 2,216/2,225 (99.60%); 11 strict codes unmatched. No guessed normalization. Heterogeneous units retained.
- Official TRADESTAT warns HS codes may be dropped/reallocated and units changed from Apr-2026; FY25-26 mapping cannot be accepted as FY26-27. FY26-27 official mapping/effective vintage and TIA export/filter receipt remain UNKNOWN / NOT_ACCEPTED.
- Report docs/GCR_CONTINUATION369_PERU_FY2026_27_HS8_CROSS_VINTAGE_DIAGNOSTIC_AND_SOURCE_VINTAGE_GATE_20261202.md; commit ad3c49dad88de8f67e5d87fac227099b86de96d7. Next action is official 2026-27 mapping and receipt, not repeated raw pair QA. No rank/signal; invariants unchanged.


## Continuation 370 — Peru FY2026-27 DGCIS mapping / TIA receipt gate (2026-12-03)
- Official TIA page says live classification uses latest DGCIS 2026-27 mapping; visible download list still ends at 2025-26. No FY26-27 mapping file bytes/hash or effective-date/revision proof located. Status UNKNOWN / NOT_ACCEPTED.
- Official manual/FAQ show ordinary TIA extraction flow; actual user-side filter/export receipt remains NOT_CAPTURED. Do not bypass CAPTCHA.
- Exact 11 unmatched strict-HS8 codes: Import 13021939, 84219990; Export 13021921, 13021925, 13021939, 29242999, 29333999, 39232999, 84159090, 84219910, 84219990. No guessed or fuzzy assignments.
- Reuse C353/C367 Apr-Sep four-file pair QA. Full FY26-27 mapping validation awaits original official mapping/effective-vintage proof and actual TIA receipt. No ranking/stock signal.
- Report: docs/GCR_CONTINUATION370_RESEARCH_VERIFICATION74_PART1_PERU_DGCIS_MAPPING_AND_TIA_RECEIPT_GATE_20261203.md (commit edac84f91ad91216c6fdd1f83a81b86b11d8c0e3). Active country remains Peru; fixed-63 and production invariants unchanged.


## Continuation 371 — Peru RV74 Part 2 approved mapping acquisition (2026-12-03)
- Official TIA portal states live classification uses latest DGCIS 2026-27 mapping, but visible mapping files end at 2025-26. DGCIS homepage QE/PC links also end at 2025-26. Public PC query/guest portals do not substitute for HS8 QE/PC mapping bytes or user-side extraction receipt.
- FY26-27 mapping workbook/hash/revision, effective-date proof, TIA filter receipt and actual export receipt remain NOT_CAPTURED. Full HS8 reconciliation BLOCKED / NOT_AUTHORIZED.
- Reuse C353/C367 pair QA. C369 cross-vintage diagnostic only: Import 124/126; Export 2,216/2,225; same 11 unmatched codes retained. No guessed mapping. Apr-Sep only; PARTIAL / NOT_RANKED.
- Report docs/GCR_CONTINUATION371_RESEARCH_VERIFICATION74_PART2_PERU_APPROVED_MAPPING_ACQUISITION_AND_FULL_HS8_RECONCILIATION_20261203.md (commit f519299ce69d50bb95f82cf3207b336cb0937193). Continue Peru only when original official mapping/effective-vintage proof and user-side TIA receipt arrive. Fixed-63 / production invariants unchanged.


## GCR Continuation 372 — Research Verification 74 Part 3 initial fixed-63 product screen (2026-12-03)
- Cross-country trade-to-equity comparison started from the immutable 63-country cohort; no cohort rebuild. Reused C360 Uruguay, C361 Serbia, C362 Nigeria and C363 Peru evidence and all accepted pair PASS work.
- 12 cohort countries have FY2025-26 descriptive product profiles in the report: CHN, IDN, BRA, CHL, THA, VNM, BGD, PHL, NGA, PER, URY, SRB. Top product/value lines, trade direction, cross-country commodity clusters and QA exceptions are documented in C372.
- New Library inventory checked 18 cohort locations; full 63-country manifest initialized, with remaining 45 marked NOT_INVENTORIED. Twelve separate four-file candidates exist; several still fail code-set alignment or provenance. SAU/ZAF/NPL/LKA combined structures, KAZ missing Import Value/duplicate Import Quantity, and MYS alternate-path search remain open.
- Current decision: product leaders are descriptive raw-workbook evidence only; no normalized 40/25/20/10/5 score, no country ranking, no issuer materiality PASS (Peru/Hindalco origin only), and no 1-5 session stock signal. Full comparable 63-country matrix remains PARTIAL / NOT_CERTIFIED.
- Report `docs/GCR_CONTINUATION372_RESEARCH_VERIFICATION74_PART3_FIXED63_COUNTRY_PRODUCT_AND_ISSUER_TRANSMISSION_INITIAL_BATCH_20261203.md` commit `99c5d5bcfaf8aad5cf3d6285cb7cdccd8d4c9a27`; manifest `docs/evidence/trade_overlay/2026Q2_fixed63_hs8_trade_inventory_20261203.csv` commit `3c00e3c58db8ec8acaab946a1d9cbbcab713461e`.
- Next: resolve pair exceptions, inspect combined structures, complete remaining country inventory, obtain official receipts/vintage, then issuer and synchronized market gates. No PASS work rerun. All production and fixed-cohort invariants unchanged; ₹0; UNKNOWN never PASS.

- C372 report amended at commit `99c5d5bcfaf8aad5cf3d6285cb7cdccd8d4c9a27` after final code-fidelity review: five non-8-digit source codes now display exactly as supplied (3061740, 8013100, 8028090, 6022090, 5040059); no padding or normalized mapping was applied. Manifest commit unchanged.


## GCR Continuation 373 — RV74 Part 4 five-country HS8 exception audit (2026-12-03)
- Preflight complete; C372 and current Ledger/Queue/Registry/63-country manifest re-read. Prior accepted country pair work C353/C360/C361/C362/C363 reused, not rerun.
- Raw Import/Export Value/Quantity files reopened for CHN, IDN, THA, VNM, PHL. Quantity-only HS code counts: CHN 296/184, IDN 121/166, THA 361/322, VNM 321/326, PHL 3/141 (Import/Export); total 2,241. One PHL Import shared-code description mismatch (35069999), three PHL Import quantity-only codes (84162000, 12071090, 33069000), one blank-HS Value row in PHL Export. Country-label, blank-unit and blank-description exceptions recorded.
- PHL alternate validated Import Quantity file is byte-identical to the original; no independent repair evidence. No fuzzy joins, code padding, unit conversion or value imputation.
- Exception register `docs/evidence/trade_overlay/2026Q2_C372_FIVE_COUNTRY_HS8_PAIR_EXCEPTIONS_20261203.csv` commit `4a2397adbb59091f7b61e4ad1f190a689f4d0902`; 63-row manifest update commit `f821c2322815b20ed9f35b56f96ba5774b130624`; report C373 commit `35e109681f833fb2be6f7da2e3db658c1821f159`.
- Status remains FAIL/PARTIAL/NOT_ACCEPTED for five countries; no source receipts/vintage. Full fixed-63 comparable matrix and issuer/market composite remain NOT_CERTIFIED/NOT_COMPUTED. Next: fresh official receipts/extracts, combined-file audits SAU/ZAF/NPL/LKA, KAZ and MYS, then remaining countries. No PASS work rerun; production invariants unchanged.


## GCR Continuation 374 — RV75 Part 1 combined workbook audit (2026-12-03)
- Reused C372/C373 and prior PASS country work. Reviewed existing Library audits for SAU, ZAF, NPL and LKA. Pair alignment is supported in the combined/two-workbook outputs, but strict HS8/provenance remains PARTIAL: SAU non-8-digit 17/268; ZAF 40/194; NPL 21/292 plus one export description mismatch; LKA original 7-digit codes normalized in outputs (100 import / 324 export), raw-code fidelity pending.
- No FULL_PASS or 63-country ranking. Source/filter receipts, extraction timestamps and mapping vintage remain missing. KAZ import Value / duplicate quantity and MYS alternate alias tasks remain open; C373 exceptions unchanged.
- Report docs/GCR_CONTINUATION374_RESEARCH_VERIFICATION75_PART1_FIXED63_COMBINED_WORKBOOK_AND_COUNTRY_GATE_AUDIT_20261203.md commit f957904264da52939d2167b2e155032132ebdfe6.
- Next: verify raw source-code fidelity and official receipts/vintage for SAU/ZAF/NPL/LKA; resolve KAZ/MYS; then inventory remaining cohort. No production changes; ₹0; UNKNOWN is neither PASS nor FAIL.


## GCR Continuation 375 — RV75 Part 2 Malaysia and Kazakhstan trade audit (2026-12-03)
- Malaysia: all four FY25-26 bilateral Value/Quantity workbooks located via Library semantic search despite missing /MALAYSIA folder. Import 3,224/3,224 and Export 5,475/5,475 exact HS-code joins; zero unmatched/duplicates/description/country mismatches; non-8-digit 24 Import / 283 Export. Pairing PASS, strict HS8 PARTIAL, receipts/vintage UNKNOWN.
- Strict-HS8 annual USD descriptive leaders: Malaysia imports to India — crude palm oil $2.948bn, petroleum crude $578.05m, digital IC $514.62m; India exports to Malaysia — turbo-jets $444.37m, distillate oil $363.08m, automotive diesel $315.42m. No issuer or stock signal.
- Kazakhstan: two Import Quantity files have identical cell content (113x17) but different raw bytes/SHA-256; not independent evidence. Import Value absent in country folder and not found in bounded search. Remains BLOCKED.
- Report docs/GCR_CONTINUATION375_RESEARCH_VERIFICATION75_PART2_MALAYSIA_KAZAKHSTAN_TRADE_PAIR_AUDIT_20261203.md commit bc23cadfefa72576a453005b027e3b624591b4fb; manifest commit 9db3c830eba961c5ba2e47ad1365e6b3b8a20d1c.
- Next: Malaysia source receipts/vintage and issuer transmission; KAZ Import Value; continue remaining 63-country inventory. No production changes; ₹0; UNKNOWN is neither PASS nor FAIL.


## Research Verification 75 — Part 3 / GCR Continuation 376 (2026-12-03)
- Mandatory preflight: reopened current Ledger, GCR Priority Queue, Historical Task Registry, RV75 Part-1/Part-2 reports and fixed-63 manifest. Reused prior PASS work; no repeat of MYS or KAZ audits. Fixed 63 cohort unchanged.
- Poland four Library workbooks found: Import Value/Quantity and Export Value/Quantity FY2025-26. Exact code joins: Import 1,938/1,938 matched; Export 3,451/3,451 matched; zero unmatched, duplicate, shared-description or country-label mismatches. Non-8-digit counts: 32 Import / 109 Export. Each Quantity file has one blank Unit Name. Pair alignment PASS; strict HS8 PARTIAL.
- Strict-HS8 annual USD leaders (12 monthly USD columns): Poland imports from India? Trade direction in dataset is India imports from Poland — Other cokes of coal HS27040090 $239.99m; milk albumin HS35022000 $62.60m; turbo-jets HS84111200 $56.99m. India exports to Poland — cotton T-shirts HS61091000 $70.26m; ceramic tiles HS69072100 $65.42m; medicines HS30049099 $64.85m. Descriptive bilateral values only; no issuer materiality or stock signal.
- Source/filter receipts, extraction timestamps, effective mapping vintage and issuer source/contract evidence remain NOT_CAPTURED. Poland not FULL_PASS; fixed-63 matrix NOT_CERTIFIED.
- Report docs/GCR_CONTINUATION376_RESEARCH_VERIFICATION75_PART3_POLAND_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md commit 3c4a84c47d08976c5a9ed2108db43a5e4d0bef40; manifest commit ff5a14b14209e5e86592d64f12fa57824e7f1108.
- Next: continue remaining NOT_INVENTORIED cohort countries, then official provenance/vintage and issuer evidence. ₹0; fixed cohort and production invariants unchanged; UNKNOWN is neither PASS nor FAIL.


## GCR Continuation 377 — Argentina ARG Library four-file HS8 pairing gate (2026-12-03)
- Argentina FY2025-26 Import Value/Quantity exact join 300/300; Export Value/Quantity 2,482/2,482; zero unmatched/duplicate/description/country mismatches; non-8-digit codes 17 Import / 40 Export; pair PASS, strict-HS8 PARTIAL; provenance/vintage UNKNOWN; issuer materiality NOT_ESTABLISHED.
- Strict-HS8 annual USD leaders and four raw-file SHA-256 values recorded in `docs/GCR_CONTINUATION377_RESEARCH_VERIFICATION75_PART4_ARGENTINA_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md`.
- Do not repeat unchanged Argentina pair QA. Reopen only on new raw file version, source/filter receipt, mapping-vintage proof, or issuer executed shipment/contract evidence. Continue remaining NOT_INVENTORIED fixed-cohort countries. No composite/rank/stock signal; ₹0; UNKNOWN neither PASS nor FAIL.


## GCR Continuation 378 — Mexico MEX Library four-file HS8 pairing gate (2026-12-03)
- Mexico FY25-26 Import Value/Quantity exact join 1,283/1,283; Export Value/Quantity 3,671/3,671; zero unmatched/duplicate/blank-HS/shared-description/country-label mismatches. Strict HS8: 6 Import / 65 Export non-8-digit. Export HS 29143950 blank description in both files; Export Quantity HS 68021000 blank Unit Name. Pair PASS both directions; strict-HS8 PARTIAL; source receipt/vintage UNKNOWN; issuer materiality NOT_ESTABLISHED.
- Strict-HS8 annual USD leaders and raw SHA-256 values recorded in `docs/GCR_CONTINUATION378_RESEARCH_VERIFICATION75_PART5_MEXICO_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md`.
- Do not repeat unchanged Mexico pair QA. Reopen only on new raw file version, official filter/export receipt, mapping-vintage proof, source mismatch or issuer executed shipment/contract evidence. Continue remaining NOT_INVENTORIED fixed-cohort countries. No composite/rank/stock signal; ₹0; UNKNOWN neither PASS nor FAIL.


## GCR Continuation 379 — Hungary HUN Library four-file HS8 pairing gate (2026-12-03)
- Hungary FY25-26 Import Value/Quantity exact join 972/972; Export Value/Quantity 1,614/1,614; zero unmatched/duplicate/blank-HS/shared-description/country-label mismatches. Strict HS8: 5 Import / 17 Export non-8-digit; one Import Quantity blank description; no blank units. Pair PASS both directions; strict-HS8 PARTIAL; source receipt/vintage UNKNOWN; issuer materiality NOT_ESTABLISHED.
- Strict-HS8 annual USD leaders and raw SHA-256 values recorded in `docs/GCR_CONTINUATION379_RESEARCH_VERIFICATION75_PART6_HUNGARY_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md`.
- Do not repeat unchanged Hungary pair QA. Reopen only on new raw file version, official filter/export receipt, mapping-vintage proof, source mismatch or issuer executed shipment/contract evidence. Continue remaining NOT_INVENTORIED fixed-cohort countries. No composite/rank/stock signal; ₹0; UNKNOWN neither PASS nor FAIL.


## GCR Continuation 380 — Armenia ARM fixed-63 four-file HS8 and issuer gate (2026-12-03)
- Armenia FY25-26 Import Value/Quantity exact join 36/36; Export Value/Quantity 939/939; zero unmatched/duplicates/shared-description/country-label mismatches. Strict HS8: 2 Import / 35 Export non-8-digit; Export Quantity has 2 blank Unit Name. Pair PASS both directions; strict-HS8 PARTIAL; source receipts/timestamp/mapping vintage UNKNOWN.
- Strict-HS8 annual USD leaders and raw SHA-256 values recorded in `docs/GCR_CONTINUATION380_RESEARCH_VERIFICATION76_PART2_ARMENIA_FOUR_FILE_HS8_PAIR_AND_PRODUCT_ISSUER_GATE_20261203.md`. Embassy/World Bank calendar-2025 corroboration is separate from workbook FY2025-26 vintage. BEL country-level Armenia export disclosure exists, but no HS8 product allocation/contract/revenue materiality; issuer link at HS8 level NOT_ESTABLISHED.
- Fixed-63 manifest updated. Do not repeat unchanged Armenia pair QA; reopen only on new raw version, source receipt/filter evidence, mapping-vintage proof, source mismatch or issuer-specific executed shipment/contract disclosure. Continue next NOT_INVENTORIED country. No country score/rank/composite/stock signal; ₹0; UNKNOWN neither PASS nor FAIL.


## GCR Continuation 381 — Azerbaijan AZE fixed-63 four-file HS8 and completeness gate (2026-12-03)
- Azerbaijan FY25-26 Import Value/Quantity exact join 48/48; Export Value/Quantity 842/842; zero unmatched/duplicates/description/country mismatches. Strict HS8: 1 Import / 35 Export non-8-digit; blank Unit Name 1 Import / 2 Export. Pair PASS both directions; strict-HS8 PARTIAL.
- Workbook USD totals Import 1.844m / Export 67.705m. Embassy Baku 2025 calendar-year figures: imports 175m (mostly crude oil), exports 226m. Period/source differ, but no crude-oil leader in the workbook and magnitude gap create OPEN coverage exception; no AZE rank/composite pending official receipt/filter/vintage reconciliation.
- ONGC country-level Azerbaijan strategic asset link verified via wholly owned OVL; no HS8 trade-to-issuer allocation. Report `docs/GCR_CONTINUATION381_RESEARCH_VERIFICATION76_PART2_AZERBAIJAN_FOUR_FILE_HS8_PAIR_AND_COUNTRY_ISSUER_GATE_20261203.md`; manifest updated. Do not repeat unchanged pair QA. Continue next NOT_INVENTORIED country. No score/rank/stock signal; ₹0; UNKNOWN neither PASS nor FAIL.


## GCR Continuation 382 — Ecuador ECU fixed-63 four-file HS8 and issuer gate (2026-12-03)
- Ecuador FY25-26 Import Value/Quantity exact join 108/108; Export Value/Quantity 1,976/1,976; zero unmatched/duplicates/description/country mismatches. Strict HS8: 6 Import / 21 Export non-8-digit; blank Unit Name 0 Import / 2 Export. Pair PASS both directions; strict-HS8 PARTIAL.
- Workbook USD totals Import 126.738m / Export 447.421m. MEA profile: FY24-25 bilateral USD668.53m; crude-oil imports >50% of bilateral trade in last two FYs; no crude-oil leader in workbook. Period/source differ, but coverage/vintage exception OPEN. MEA country presence of named Indian IT/pharma/agrochemical/auto companies does not prove HS8 shipment attribution.
- Report `docs/GCR_CONTINUATION382_RESEARCH_VERIFICATION76_PART2_ECUADOR_FOUR_FILE_HS8_PAIR_AND_ISSUER_GATE_20261203.md`; manifest updated. Do not repeat unchanged pair QA. Continue next NOT_INVENTORIED country. No rank/composite/stock signal; ₹0; UNKNOWN neither PASS nor FAIL.


## GCR Continuation 383 — Costa Rica CRI fixed-63 four-file HS8 and issuer gate (2026-12-03)
- Costa Rica FY25-26 Import Value/Quantity exact join 136/136; Export Value/Quantity 1,364/1,364; zero unmatched/duplicates/description/country mismatches. Strict HS8: 1 Import / 23 Export non-8-digit; blank Unit Name 0 Import / 2 Export. Pair PASS both directions; strict-HS8 PARTIAL.
- Workbook USD totals Import 141.432m / Export 250.064m; combined USD391.496m aligns rounded PIB FY25-26 bilateral USD391m. Source filter receipts, extraction timestamp and mapping vintage UNKNOWN. MEA names country-level operating presence for Infosys, L&T Infotech, Wipro, WNS, CSS Corp, Gravita and UPL; no HS8 shipment attribution established.
- Report `docs/GCR_CONTINUATION383_RESEARCH_VERIFICATION76_PART2_COSTA_RICA_FOUR_FILE_HS8_PAIR_AND_ISSUER_GATE_20261203.md`; manifest updated. Do not repeat unchanged pair QA. Continue next NOT_INVENTORIED country. No rank/composite/stock signal; ₹0; UNKNOWN neither PASS nor FAIL.


## GCR Continuation 384 — Georgia GEO fixed-63 four-file HS8 and issuer gate (2026-12-03)
- Georgia FY25-26 Import Value/Quantity exact join 92/92; Export Value/Quantity 1,658/1,658; zero unmatched/duplicates/description/country mismatches; blank descriptions/units zero. Strict HS8: 2 Import / 85 Export non-8-digit. Pair PASS both directions; strict-HS8 PARTIAL.
- Workbook totals Import USD87.022m / Export USD345.179m / combined USD432.200m; close to MEA July-2026 FY25-26 figures relayed as USD87.03m / USD345.18m / USD432.21m. Strong aggregate check; vintage receipt/timestamp/mapping UNKNOWN. Export non8 USD79.844m, including 7-digit frozen bovine meat HS string 2023000 USD70.224m; no padding.
- KEC 103km Georgia overhead transmission-line tender is a country-level project link, not a steel-pipe HS8 trade link. Product-to-issuer mapping NOT_ESTABLISHED. Report `docs/GCR_CONTINUATION384_RESEARCH_VERIFICATION76_PART3_GEORGIA_FOUR_FILE_HS8_PAIR_PRODUCT_AND_ISSUER_GATE_20261203.md`; manifest updated. Continue next NOT_INVENTORIED country; no rank/composite/stock signal; ₹0.


## GCR Continuations 384–385 — Georgia and Belarus fixed-63 audit (2026-12-03)
- GEO: Import exact pair 92/92; Export 1,658/1,658; strict HS8 90/92 and 1,573/1,658; no unmatched/duplicates/description/country mismatch. Workbook total USD432.200m closely matches MEA FY25-26 432.21m. Export non8 USD79.844m incl seven-digit frozen bovine meat USD70.224m. KEC Georgia overhead-line tender is country project only, not HS8 product link.
- BLR: Import exact pair 105/105; Export 765/765; strict HS8 105/105 and 750/765; no unmatched/duplicates/description/country mismatch. Workbook total USD124.017m matches Embassy Minsk/DoC FY25-26 124.02m. Export non8 USD12.461m incl code 3049900 "OTHER" USD10.921m. Historic BHEL Grodno power project is not HS8 trade link.
- Reports C384/C385 and manifest updated. Source receipts/timestamps/mapping vintages UNKNOWN; no HS8 issuer mapping or ranking. Continue next NOT_INVENTORIED row; do not repeat unchanged QA; ₹0; production invariants unchanged.


## GCR Continuation 386 — Guinea GIN fixed-63 HS8 and issuer-product gate (2026-12-03)
- Guinea FY25-26 Import Value/Quantity exact pair 30/30; Export 2,675/2,675; zero unmatched/duplicates/description/country mismatches; strict HS8 29/30 and 2,563/2,675; blank descriptions/units 0. Pair PASS both directions; strict-HS8 PARTIAL.
- Workbook totals Import USD1,472.079m / Export USD941.933m / combined USD2,414.012m match Embassy Conakry/DoC official rounded FY25-26 USD1,472.08m / 941.93m / 2,414.01m. Non8 import cashew HS string 8013100 USD138.529m; non8 export 112 rows USD9.520m; no padding.
- Ashapura Minechem (NSE ASHAPURMIN) disclosed Guinea bauxite mining/export and Q1 FY25-26 export 2.05 MMT; this is direct issuer-country-product link. But destination of Ashapura bauxite to India and allocation to HS26060010 India imports USD470.076m are NOT_ESTABLISHED. Gold importer issuer not identified. Report C386; manifest updated. No ranking/stock signal; ₹0.


## Continuation 387 — Mongolia MNG four-file FY2025-26 HS8 trade overlay (2026-12-03)
- Fresh preflight reopened current Master Ledger, queue, Historical Task Registry and fixed-63 trade inventory. Existing Mongolia BOP C179–C235 reports were reused only to avoid repeating closed routes; BOP work remains PARTIAL/BLOCKED and separate from trade overlay.
- Four Library files found: Import Value/Quantity 10 rows each; Export Value/Quantity 476 rows each. Exact ordered HS-string pair joins PASS (10/10; 476/476), no unmatched/duplicates/description/country mismatches. Import strict HS8 10/10; export strict HS8 464/476, 12 seven-digit exceptions retained; export quantity has two blank units.
- Import has 11 monthly USD columns and only 10 HS rows (April absent); displayed subtotal USD1.125534m is not a full-year total. Export has 12 monthly columns; displayed sum USD35.760776m. Source receipt/filter, extract timestamp and HS vintage UNKNOWN.
- Product leaders: export HS84021100 water-tube boilers USD12.429366m and HS84162000 furnace burners USD4.070169m; import HS51022010 goat hair USD808,862 in the 11-month display. No named exporter/consignee. Thermax capability and Mahindra Mongolia farm-equipment presence are not proof of exact HS8 shipment. Issuer link NOT_ESTABLISHED.
- Report: docs/GCR_CONTINUATION387_RESEARCH_VERIFICATION76_PART4_MONGOLIA_FOUR_FILE_HS8_TRADE_AND_LISTED_ISSUER_GATE_20261203.md. Fixed-63 manifest updated. Do not promote MNG to FULL_PASS or compare its partial import sum as annual; next action is to recover the missing April/full import extract and source-vintage receipt, then continue the next NOT_INVENTORIED member. No production changes; ₹0; UNKNOWN never PASS.


## Continuations 388–389 — Angola path check and Albania trade overlay (2026-12-03)
- AGO: bounded Library path check across /DGCIS Trade Data, /Trade Data, /Trade_Data and /TradeData plus semantic search found no Angola country files/folder in inspected roots. Status PATH_CHECKED only; do not infer no trade.
- ALB: four directional CSV files exact-joined Import 13/13 and Export 701/701; zero unmatched/duplicates/description/country mismatches; strict numeric HS8 PASS both directions; leading-zero codes preserved; 2 blank export quantity units remain open. Import total USD4.783m; export total row USD88.227m, rounded line sum USD88.201m (USD26k residual). Embassy FY25-26 total-row cross-check USD93.01m passes rounded aggregate. Product leaders: import ferrochrome HS72024100 USD3.10m and marble HS25151210 USD1.36m; export ceramic tiles HS69072100 USD35.644m and two robusta coffee lines combined USD13.767m. Exact listed issuer linkage NOT_ESTABLISHED; provenance/vintage UNKNOWN.
- Report docs/GCR_CONTINUATIONS388_389_RESEARCH_VERIFICATION76_PART5_ANGOLA_PATH_CHECK_ALBANIA_FOUR_FILE_HS8_ISSUER_GATE_20261203.md. Do not assign named companies based on sector relevance. Continue next fixed-63 NOT_INVENTORIED member; no ranking/stock signal until gates pass.


## Continuations 390–393 — BDI/BIH path checks, BLZ and BOL trade overlay (2026-12-03)
- BDI Burundi and BIH Bosnia: bounded Library path checks across four trade roots and semantic search found no country files/folders; PATH_CHECKED only.
- BLZ Belize: two workbooks with VALUE/QUANTITY tabs; exact pairs Import 13/13 and Export 484/484; strict HS8 13/13 and 478/484; 6 non8 export strings and one blank export unit. Workbook sums Import USD1.220316m / Export USD16.079834m. Embassy CY2025 figures not same FY; coverage/provenance open.
- BOL Bolivia: four files; exact pairs Import 46/46 and Export 812/812; strict HS8 46/46 and 798/812; 14 non8 export strings USD39,232 and 2 blank units. Totals USD1,257.809523m imports / USD55.990253m exports match rounded FY25-26 country brief. Gold lines USD1,253.544038m (99.66% of imports). No issuer link established.
- Detail report docs/GCR_CONTINUATIONS390_393_RESEARCH_VERIFICATION76_PART5_BURUNDI_BOSNIA_PATH_CHECK_BELIZE_BOLIVIA_TRADE_AUDIT_20261203.md. Continue next NOT_INVENTORIED member; no ranking or stock signal.


## Continuation 394 — Colombia COL FY2025-26 HS8 merchandise overlay (2026-12-03)
- Preflight re-opened current Ledger/Queue/Registry/manifest and prior COL C151/C152/C162/C248 reports. BOP portfolio A/L remains BLOCKED/NOT PASS; known 502/dashboard route not retried. Merchandise trade overlay is separate.
- Two workbooks, Import 230 rows and Export 2,852 rows, each containing merged monthly value/quantity columns. In-row serial/description alignment PASS; zero duplicates; all HS codes strict 8-digit; blank units 1 import / 3 export. Totals import USD2,902.756m, export USD1,805.720m; official Embassy rounded USD2.9bn/1.8bn/4.7bn cross-check PASS.
- Imports led by crude oil USD1,565.616m and unwrought gold USD805.597m; exports led by motorcycles 75–250cc USD493.906m, passenger cars USD131.907m, motorcycle parts USD65.210m and medicines USD50.557m.
- Hero MotoCorp Colombia manufacturing and model launches; Bajaj Auto Colombia market-share growth; TVS Motor Colombia launch/export presence verify country-product links. Exact HS8 shipment attribution remains NOT_ESTABLISHED. Source receipt, extract timestamp, mapping vintage UNKNOWN.
- Report docs/GCR_CONTINUATION394_RESEARCH_VERIFICATION76_PART5_COLOMBIA_TWO_WORKBOOK_HS8_TRADE_AND_ISSUER_GATE_20261203.md. Continue next NOT_INVENTORIED member; no stock signal/ranking.

## Continuations 395–398 — CPV/DOM/GMB/HND bounded path checks (2026-12-03)
- CPV Cabo Verde, DOM Dominican Republic, GMB Gambia and HND Honduras: exact-name/title and semantic Library searches plus recursive inspection of the four trade roots found no country-specific files/folders. Status PATH_CHECKED only, not zero trade or no-data conclusion.
- Report docs/GCR_CONTINUATIONS395_398_RESEARCH_VERIFICATION76_PART5_CPV_DOM_GMB_HND_BOUNDED_LIBRARY_PATH_CHECKS_20261203.md. Continue next NOT_INVENTORIED member IND India; reopen only on new country files/folder/official source receipt. No proxy rows, no rank or stock signal.
## Continuations 399–402 — IND/KOS/LAO/LSO bounded path checks (2026-12-03)
- India, Kosovo, Lao PDR and Lesotho: exact-name/title/semantic Library searches and root/folder checks found no country-specific HS8 file sets. One unrelated generic workbook contained Kazakhstan rows only and was rejected. PATH_CHECKED only, not no-trade.
- Report docs/GCR_CONTINUATIONS399_402_RESEARCH_VERIFICATION76_PART5_IND_KOS_LAO_LSO_BOUNDED_LIBRARY_PATH_CHECKS_20261203.md. Next is Morocco MAR; two direction-specific workbooks found, quantity layer to be checked. No proxy data or ranking.
## GCR Continuation 403 — Morocco MAR (2026-12-03)
- Two country workbooks, four logical tabs. Import exact pair 320/320; Export 2,566/2,566. Strict HS8 import 308/320, export 2,513/2,566; 12/53 non8 exceptions retained; blank quantity units 1/2. No unmatched, duplicates, blank descriptions or country mismatch.
- Import USD2,896.861m, export USD1,067.530m; top five phosphate/fertilizer import HS8 products USD2,832.093m (97.76%). PPL (NSE PARADEEP) official OCP rock-phosphate and phosphoric-acid contracts establish listed issuer/product/country relevance; no exact transaction allocation. DAP/superphosphate not assigned to PPL.
- Detail docs/GCR_CONTINUATION403_RESEARCH_VERIFICATION76_PART5_MOROCCO_FOUR_TAB_HS8_AND_PARADEEP_ISSUER_GATE_20261203.md; next MDA Moldova. Source filters and HS vintage UNKNOWN. No composite GCR ranking/stock signal.
## GCR Continuations 404–406 — Moldova, North Macedonia, Montenegro (2026-12-03)
- MDA Moldova and MNE Montenegro: bounded Library path checks only; no country-specific HS8 files/folders found. Generic Kazakhstan workbook was not reused for Montenegro.
- MKD North Macedonia: 2 workbooks, exact VALUE/QUANTITY pair joins import 79/79 and export 479/479. Critical audit defect: two import HS codes were zero-padded upstream; quarantine both; strict import 77/79, export 479/479. Totals USD1.357m import / USD31.167m export; Embassy FY25-26 rounded values match. Mahindra official distributor channel sells tractors in Macedonia; export tractor HS87019300+87019200 USD2.969m; exact customs exporter attribution NOT_ESTABLISHED.
- Report docs/GCR_CONTINUATIONS404_406_RESEARCH_VERIFICATION76_PART5_MOLDOVA_NORTH_MACEDONIA_MONTENEGRO_20261203.md. Next fixed-63 NOT_INVENTORIED member PAK Pakistan after fresh preflight.
## GCR Continuation 407 — Pakistan IR (PAK) (2026-12-03)
- Four separate value/quantity files; exact pair PASS import 4/4, export 460/460. Strict HS8 import 4/4; export 455/460 with five non8 codes retained; export blank units 2. Annual import USD68,520, export USD258.148m.
- Export leaders are vaccines/biologicals, anti-tubercular drugs, antibiotics, insulin and organic chemicals. Official Govt May-Oct 2025 trade answer reports drug formulations/biologicals and bulk drug intermediates as top exports.
- Policy gate: India prohibited all imports originating in or exported from Pakistan effective 2-May-2025. Annual USD68,520 import has no monthly transaction dates; leave legal timing UNKNOWN/OPEN. No listed issuer shipment attribution.
- Report docs/GCR_CONTINUATION407_RESEARCH_VERIFICATION76_PART5_PAKISTAN_IR_FOUR_FILE_HS8_POLICY_AND_ISSUER_GATE_20261203.md. Continue next NOT_INVENTORIED member PAN Panama; no rank or stock signal.
## GCR Continuation 408 — Panama PAN (2026-12-03)
- Four generic root files all verified Country Name PANAMA REPUBLIC. Import pair 154/154, export 1,900/1,900. Strict HS8 import 154/154, export 1,825/1,900; 75 non8 exceptions; blank units 1/2. Totals USD242.400m import / USD310.894m export.
- Import top five: copper ores, crude oil, teak, other waste/scrap, aluminium scrap = USD226.079m (93.27%). Export led by passenger cars, cotton apparel, medicines. Colon Free Zone re-export means origin/consignment/end-use must be separated.
- M&M Panama farm-equipment presence is country channel only; no exact issuer shipment. No automaker or copper/oil importer attribution.
- Report docs/GCR_CONTINUATION408_RESEARCH_VERIFICATION76_PART5_PANAMA_FOUR_FILE_HS8_TRADE_AND_ISSUER_GATE_20261203.md; next PRY Paraguay.
## GCR Continuation 409 — Paraguay PRY (2026-12-03)
- Import pair 48/48; export pair 1,190/1,190; zero unmatched/duplicates/blank descriptions. Strict HS8 import 48/48; export 1,186/1,190; four non8 USD346,527; export blank units 2.
- Totals import USD26.259m/export USD188.221m; Embassy FY25-26 values 26.26m/188.22m match.
- UPL (NSE UPL) Paraguay crop-protection presence; fungicide HS38089260+38089299 USD16.683m product-level candidate. M&M (NSE M&M) Paraguay vehicle/tractor channel; HS8701 exports USD3.659m. No exact shipment allocation.
- HS38089362 workbook description conflicts with official code classification; USD12.949m quarantined from product mapping. Report docs/GCR_CONTINUATION409_RESEARCH_VERIFICATION76_PART5_PARAGUAY_TWO_WORKBOOK_FOUR_TAB_HS8_UPL_MAHINDRA_GATE_20261203.md; next ROU Romania.
## GCR Continuation 410 — Romania ROU (2026-12-03)
- Exact pair Import 851/851, Export 2,110/2,110; strict HS8 848/851 and 2,055/2,110; non8 totals USD0.179m / USD13.599m; blank units 2/2.
- Workbook totals Import USD250.699m / Export USD808.353m. Embassy May-2026 official FY25-26 values import USD250.70m / export USD974.77m; later TradeStat-derived 29-Oct-2026 summary reports export ~USD808m/import ~USD251m. Export scope conflict USD166.417m remains OPEN; do not promote.
- Gravita India (NSE GRAVITA) has Romania operations and recycler business; workbook Romania-origin aluminium scrap USD3.747m, but no importer/counterparty evidence. No exact issuer link.
- Report docs/GCR_CONTINUATION410_RESEARCH_VERIFICATION76_PART5_ROMANIA_FOUR_FILE_HS8_AND_EXPORT_SCOPE_ISSUER_GATE_20261203.md; next RWA Rwanda.


## GCR Continuation 411 — Rwanda RWA bounded Library path check (2026-12-03)
- Rwanda was the next NOT_INVENTORIED fixed-63 member after C410. Fresh ledger/queue/registry/manifest preflight completed.
- Exact-name/semantic searches and one-level listings of /DGCIS Trade Data, /Trade Data, /Trade_Data and /TradeData found no Rwanda folder or country-specific HS8 import/export four-file set in inspected roots. Generic workbooks labelled Kazakhstan/Uganda and a Turks and Caicos README were explicitly rejected as unrelated.
- Inventory PATH_CHECKED only, not no-trade/Library-wide absence. Pairing and strict HS8 NOT_TESTED; source vintage UNKNOWN; issuer link NOT_ESTABLISHED. Report docs/GCR_CONTINUATION411_RESEARCH_VERIFICATION76_PART5_RWANDA_BOUNDED_LIBRARY_HS8_PATH_CHECK_20261203.md. Next SLB Solomon Islands.


## GCR Continuation 412 — SLB Solomon Islands fixed-63 trade overlay path check (2026-12-03)
- Reopened latest Master Ledger, Queue, Registry and fixed-63 manifest. SLB was next NOT_INVENTORIED after C411 Rwanda.
- Targeted Library searches found no Solomon Islands-specific import/export HS8 value/quantity files. One-level checks of /DGCIS Trade Data, /Trade Data, /Trade_Data and /TradeData found no Solomon Islands folder in the inspected roots. PATH_CHECKED only; no inference of zero trade or full Library absence.
- Prior BOP C99/C132/C232 is separate and remains PARTIAL; no repeat of the same unsupported CBSI XLSX route, no IMF query or BOP arithmetic.
- Report: docs/GCR_CONTINUATION412_RESEARCH_VERIFICATION76_PART5_SOLOMON_ISLANDS_BOUNDED_LIBRARY_HS8_TRADE_PATH_CHECK_20261203.md. Next fixed-63 NOT_INVENTORIED member: SLV El Salvador. No rank/composite/stock signal; ₹0; production invariants unchanged.


## Continuation 390 — SLV El Salvador fixed-63 trade overlay (2026-12-03)
- Four Library files found: Import Value/Quantity 31 rows each; Export Value/Quantity 1,087 rows each. Exact HS string pairing PASS (31/31; 1,087/1,087), zero unmatched/duplicates/description/country mismatches. Strict HS8 Import 31/31 PASS; Export 1,077/1,087 PARTIAL with 10 seven-digit strings preserved. Export quantity has two whitespace-only blank units.
- 12-month workbook sums: import USD3.899354m, export USD184.421340m. Embassy FY25-26 benchmark is import USD3.60m, export USD164.59m, total USD168.19m; material discrepancy remains OPEN. Source receipt, extraction timestamp, effective HS mapping vintage UNKNOWN.
- Product leaders: imports aluminium scrap USD1.072318m, paper waste HS47071000+47079000+47072000 USD1.473436m aggregate, copper scrap USD0.372796m; exports motorcycles HS87112029 USD28.981994m, medicines HS30049099 USD13.907094m, flavoured instant coffee HS21011110 USD9.479806m, ceramic tiles HS69072100 USD8.944m. TVS official El Salvador models/distributor establishes country/product-sector relevance, not exact shipment attribution.
- Report: `docs/GCR_CONTINUATION390_RESEARCH_VERIFICATION76_PART5_EL_SALVADOR_FOUR_FILE_HS8_AND_LISTED_ISSUER_GATE_20261203.md`; manifest updated. Keep SLV coverage exception open; do not rank or signal. Next fixed-63 NOT_INVENTORIED member after SLV.


## Continuations 399–400 — SLB Solomon Islands path check and SLV El Salvador trade overlay (2026-12-03)
- SLB: bounded Library search and recursive checks of four known trade roots found no country-specific file/folder. PATH_CHECKED only.
- SLV: four FY25-26 workbooks; exact pair Import 31/31 and Export 1,087/1,087, no unmatched/duplicate/description/country mismatches. Strict HS8 Import 31/31, Export 1,077/1,087; ten 7-digit exceptions retained; two blank export quantity units. Workbook totals USD3.899354m import / USD184.421340m export, materially above Embassy/DGCIS FY25-26 benchmark USD3.60m / USD164.59m; reconciliation OPEN.
- Leading exports: HS87112029 motorcycles USD28.982m; HS30049099 medicines USD13.907m; HS21011110 instant coffee USD9.480m; HS69072100 tiles USD8.944m. Leading imports: HS76020010 aluminium scrap USD1.072m and HS47071000 paper scrap USD0.910m.
- TVS Motor and Bajaj Auto have official El Salvador motorcycle product presence; exact HS8 shipments NOT_ESTABLISHED. Provenance/filter/timestamp/mapping vintage UNKNOWN. Report docs/GCR_CONTINUATIONS399_400_RESEARCH_VERIFICATION76_PART5_SOLOMON_ISLANDS_PATH_CHECK_EL_SALVADOR_FOUR_FILE_HS8_ISSUER_GATE_20261203.md. Next country TJK.
## GCR Continuation 413 — El Salvador SLV (2026-12-03)
- Four files verified country label EL SALVADOR. Import pair 31/31; Export Value 927 rows / Quantity 996, 69 quantity-only; first 927 align. Strict HS8 import 31/31, export value 918/927; 9 non8 USD459,722; export quantity blank units 2.
- Workbook import USD3.899m/export USD155.432m vs Embassy FY25-26 import USD3.60m/export USD164.59m; aggregate reconciliation open.
- TVS Motor official exclusive distributor, Bajaj official distributor and Balaxi FY26 El Salvador market presence verified. Motorcycle/scooter HS8 USD32.882m; retail medicine HS8 USD17.083m. No exact exporter allocation.
- Report docs/GCR_CONTINUATION413_RESEARCH_VERIFICATION76_PART5_EL_SALVADOR_FOUR_FILE_HS8_PAIR_COVERAGE_AND_ISSUER_GATE_20261203.md; next TJK Tajikistan.


## Continuation 401 — Tajikistan TJK four-file mixed-vintage HS8 overlay (2026-12-03)
- Exact joins PASS: Import 5/5, Export 641/641; no unmatched/duplicates/description/country mismatch. Strict HS8 Import 5/5, Export 609/641; 32 non8 strings unchanged; two blank export units.
- Import files only contain four FY25-26 month columns (Dec–Mar) plus five FY26-27 months; four-month subtotal USD0.791819m equals rounded Embassy annual import USD0.79m but missing eight months remain unverified. Export has all 12 FY25-26 months plus six FY26-27; FY25-26 sum USD58.120273m aligns official USD58.12m.
- Export leaders: HS30049099 retail medicines USD18.084m, HS17011490 cane sugar USD3.042m, HS30042019 cephalosporins USD2.104m, HS69072100 tiles USD1.430m. Non8 USD7.975m incl 2023000 frozen bovine meat USD7.175m.
- Historical Ajanta Pharma pharma plant reference is not current shipment attribution. Exact issuer-HS8 link NOT_ESTABLISHED. Report docs/GCR_CONTINUATION401_RESEARCH_VERIFICATION76_PART5_TAJIKISTAN_FOUR_FILE_MIXED_VINTAGE_HS8_ISSUER_GATE_20261203.md. Next fixed-63 country TLS.


## GCR Continuation 414 — Tajikistan TJK four-file FY2025-26 trade overlay (2026-12-03)
- Four Library workbooks found: Import 5 rows, Export 641 rows. Exact source HS-code cell pair joins PASS 5/5 and 641/641; zero unmatched/duplicates/country mismatch. Strict HS8 import 5/5; export 609/641 (32 non8 unchanged); three blank export descriptions; two whitespace-only export quantity units.
- Import only has four FY25-26 monthly columns (USD0.791819m visible subtotal) plus FY26-27 columns. Export has twelve FY25-26 columns (USD58.120273m) plus FY26-27 columns. Official Embassy/PIB FY25-26 export USD58.12m and import USD0.79m; export reconciles; import month coverage remains partial.
- Top export HS30049099 retail medicines USD18.084188m; HS2023000 seven-digit frozen bovine meat USD7.175414m; sugar HS17011490 USD3.041579m; cephalosporins HS30042019 USD2.103654m. Import visible 4-month HS13019013 asafoetida USD0.791819m.
- Ajanta Pharma (NSE AJANTPHARM) is a historic Tajik pharma-plant/country-sector lead per MEA, but current HS8 shipment allocation is NOT_ESTABLISHED. Source receipt, extraction timestamp and HS mapping vintage UNKNOWN.
- Report docs/GCR_CONTINUATION414_RESEARCH_VERIFICATION76_PART5_TAJIKISTAN_FOUR_FILE_HS8_PERIOD_AND_AJANTPHARM_GATE_20261203.md. C240 BOP route is separate and not repeated. Next fixed-63 NOT_INVENTORIED member TLS Timor-Leste after fresh preflight; no country rank/composite/stock signal.


## Continuation 414 — El Salvador SLV raw-file row-coverage correction (2026-12-03)
- C414 supersedes C413 export row-count claim: exact same raw Library export value/quantity hashes each contain 1,087 rows; ordered HS strings/descriptions/country labels match 1,087/1,087. No quantity-only rows; no unmatched or duplicate codes. Strict HS8 1,077/1,087 in both; ten seven-digit strings unchanged; two blank export units HS99930010 and HS99930090.
- Corrected export sum USD184.421340m; strict HS8 USD183.961604m; non8 USD459,736; import USD3.899354m; combined USD188.320694m. Embassy FY25-26 values USD164.59m export / USD3.60m import / USD168.19m combined; aggregate mismatch OPEN. The earlier first-927-row export slice was incomplete and must not be reused.
- C413 detail report amended; C413-R1 correction report docs/GCR_CONTINUATION413A_RESEARCH_VERIFICATION76_PART5_EL_SALVADOR_RAW_FILE_ROW_COVERAGE_CORRECTION_20261203.md. SLV remains coverage-exception open, no issuer shipment allocation, no country rank or stock signal. Next TJK after fresh preflight.


## GCR Continuation 415 — Tanzania TZA fixed-63 four-file HS8 trade overlay (2026-12-03)
- Four Library workbooks: Import Value/Quantity 310 rows each; Export Value/Quantity 5,909 rows each. Exact HS-string joins PASS 310/310 and 5,909/5,909; zero unmatched, duplicate, description or country mismatch. Strict HS8 Import 270/310; Export 5,700/5,909; 40 and 209 non8 source strings retained unchanged. Export 29 blank descriptions; blank quantity units Import 2 / Export 3.
- All 12 FY25-26 monthly columns present; six FY26-27 columns separated. FY25-26 Import USD3.602607468bn, Export USD5.420104517bn, combined USD9.022711985bn; HCI official bilateral total USD9.02bn, rounded aggregate reconciliation only.
- Copper import top four HS8 lines USD2.365571bn (65.66%); selected petroleum export HS27 lines USD3.019948bn (55.72%). Import non8 leaders cashew HS8013100 USD390.583m, pigeon peas HS7136000 USD203.731m, Bengal gram HS7132020 USD98.333m, avocado HS8044000 USD34.559m. Export product leads diesel/gasoline, medicines, motorcycles, tankers, sugar, three-wheelers and tractors.
- HCI official page lists TVS/Bajaj motorcycles and three-wheelers, M&M/Escorts/Sonalika tractors and Hester animal vaccines in Tanzania. Product-country channel evidence only; exact HS8 shipment allocation NOT_ESTABLISHED. No copper importer or petroleum exporter attribution.
- Report `docs/GCR_CONTINUATION415_RESEARCH_VERIFICATION76_PART5_TANZANIA_FOUR_FILE_HS8_COPPER_PETROLEUM_AND_ISSUER_GATE_20261203.md`; manifest updated. Keep provenance/vintage UNKNOWN and all coverage exceptions open. Do not rank/score. TZA C266 BOP remains separate. ₹0; production unchanged.


## Continuation 418 — Tanzania TZA value-layer completion after C417 quantity-only audit (2026-12-03)
- New value files found and paired with C417 quantities: Import 310/310; Export 5,909/5,909 exact HS-string matches; zero unmatched/duplicates/description/country mismatches. Strict HS8 import 270/310, export 5,700/5,909; non8 unchanged; blank descriptions 0/29; blank units 2/3.
- FY25-26 only (12 months; FY26-27 excluded): import USD3,602.607468m, export USD5,420.104517m, total USD9,022.711985m, close to HCI rounded USD3.60bn/USD5.42bn/USD9.02bn.
- Copper HS8 import concentration USD2,365.571208m (65.66%). Export leads diesel USD1,782.750m, gasoline USD1,119.283m, medicines USD116.708m, motorcycles USD89.790m.
- HCI names listed issuer product channels M&M/Escorts/Ashok Leyland/Eicher/Bajaj/TVS/Hester; no exact HS8 shipment attribution. Source receipt/filter, timestamp and HS vintage UNKNOWN. C418 report docs/GCR_CONTINUATION418_RESEARCH_VERIFICATION76_PART5_TANZANIA_VALUE_LAYER_PAIRING_AND_HS8_ISSUER_GATE_20261203.md. Next UKR.
## GCR Continuation 415 — Tanzania TZA (2026-12-03)
- Exact import pair 310/310; export pair 5,909/5,909; zero unmatched/duplicates. Strict HS8 import 270/310, export 5,700/5,909; non8 USD744.746m import / USD15.900m export; blank descriptions 29 export; blank units 2/3.
- FY25-26 totals import USD3.603bn, export USD5.420bn; High Commission rounded totals 3.60bn/5.42bn match.
- Imports led by copper blister/anodes/ores/cathodes; non8 cashew, pigeon peas, Bengal gram significant. Exports led by diesel/gasoline, pharma, motorcycles, tankers, sugar and vehicles. Fuel export total USD2.971bn.
- TVS, Bajaj, M&M have official Tanzania product/distributor channels; HS87112029 motorcycle USD89.790m, HS87032120 three-wheeler USD28.699m, HS8701 tractor USD27.328m. No exact exporter allocation; no petroleum or copper issuer assigned.
- Report docs/GCR_CONTINUATION415_RESEARCH_VERIFICATION76_PART5_TANZANIA_FOUR_FILE_HS8_AND_LISTED_ISSUER_CHANNEL_GATE_20261203.md; next UKR Ukraine value-only files.

## Continuation 419 — Ukraine UKR three-file partial trade overlay (2026-12-03)
- Three files found: Import Value 364 rows, Export Value 1,474 rows, Export Quantity 1,474 rows; Import Quantity missing. Export exact pair PASS 1,474/1,474, no unmatched/duplicates/description/country mismatches. Import pair NOT_TESTED.
- Strict HS8: import value 354/364, export 1,393/1,474; non8 10/81 retained; blank descriptions 2/10; export blank units 2. FY25-26 totals Import USD850.674m / Export USD220.136m; close to HCI official USD851.03m / USD220.14m.
- Top import sunflower oil HS15121110 USD780.094m. Top exports medicines HS30049099 USD20.322m, steel billets HS72071920 USD13.025m, food preparations HS21069099 USD11.141m. HCI names Dr Reddy's/Ranbaxy/Sun Group pharma presence; exact issuer HS8 shipment NOT_ESTABLISHED.
- Report docs/GCR_CONTINUATION419_RESEARCH_VERIFICATION76_PART5_UKRAINE_THREE_FILE_PARTIAL_HS8_ISSUER_GATE_20261203.md. Next UZB.


## C419 Ukraine issuer-source amendment (2026-12-03)
- AWL Agri Business Limited (NSE AWL) Investor Day 2026 lists Ukraine as a crude sunflower-oil sourcing origin; Ukraine import HS15121110 is USD780.094m. This is a verified listed-issuer/country/product sourcing channel, not shipment attribution; do not assign the national amount to AWL.
- Dr. Reddy's Laboratories (NSE DRREDDY) is Embassy-named as a Ukraine pharma representative-office channel; HS30 exports USD61.227m strict-HS8 subtotal, but no transaction-level company allocation. Sun Group is not silently resolved to Sun Pharma.
- C419 detail report amended at commit 4ca9ce861486bc8ebc6c0304dfc962d4a467fb8b; import quantity remains missing, exact HS8 shipment attribution NOT_ESTABLISHED, source vintage UNKNOWN.


## Continuation 420 — Uzbekistan UZB four-file HS8 trade overlay (2026-12-03)
- Exact pairing PASS: Import 105/105; Export 2,154/2,154; zero unmatched/duplicates/description/country mismatches. Strict HS8 94/105 import, 2,095/2,154 export; 11/59 non8 retained; blank descriptions 1/12; blank units 1/2.
- FY25-26 sums Import USD14.637118m / Export USD657.914099m / total USD672.551217m; matches TradeStat-derived rounded USD14.64m/USD657.91m. FY26-27 excluded; source receipt/filter, timestamp and HS vintage UNKNOWN.
- Export non8 is USD401.567m (61.0%), led by HS2023000 frozen bovine meat USD301.133m and HS8039010 bananas USD83.882m. HS8 export leaders: medicines HS30049099 USD35.455m, NSAIDs USD7.746m, biologicals USD7.395m, vehicle parts USD6.490m.
- Dr Reddy's pharma and Spark Minda auto-parts country/product presence; exact HS8 shipment NOT_ESTABLISHED. Report docs/GCR_CONTINUATION420_RESEARCH_VERIFICATION76_PART5_UZBEKISTAN_FOUR_FILE_HS8_ISSUER_GATE_20261203.md. Next WSM.


## UKR fixed-63 manifest synchronization (2026-12-03)
- Corrected the UKR manifest row to match accepted C416/C419 evidence: three Library files exist (Import Value, Export Value, Export Quantity); only Import Quantity is missing.
- Export quantity is present in /Trade_Data/UKRAINE/EXPORT_HS8 and pairs 1,474/1,474 with export value. The prior manifest row incorrectly omitted this file and mislabeled the export pair as value-only.
- No new trade audit or continuation number assigned; existing C416/C419 reports remain authoritative. UKR stays EXCEPTION_AUDITED_PARTIAL because the import quantity pair is missing and HS8/provenance exceptions remain.


## GCR Continuation 421 — Samoa WSM bounded trade-file path check (2026-12-03)
- WSM was final NOT_INVENTORIED fixed-63 member after UZB C420. Exact/semantic Library searches for Samoa/Western Samoa HS8 trade files and recursive checks of four established roots found no country-specific workbook/folder.
- Mark WSM PATH_CHECKED only, not "no trade". No proxy or mirror data substituted. Report docs/GCR_CONTINUATION421_RESEARCH_VERIFICATION76_PART5_SAMOA_PATH_CHECK_FIXED63_INVENTORY_CLOSEOUT_20261203.md.
- All 63 inventory rows now have a status; unresolved country product comparisons, source coverage, provenance, issuer attribution and ranking gates remain open. Do not claim 63 FULL_PASS or create GCR rank until the required evidence gates pass.


## Continuation 421 — Samoa WSM final inventory path check (2026-12-03)
- Country-specific Library searches and recursive checks of four known trade roots found no Samoa-labelled trade files/folder. Generic IMPORT_HS8.xlsx was checked and excluded because Country Name = ZAMBIA.
- WSM PATH_CHECKED only; not proof of no trade or Library-wide absence. Fixed-63 manifest now has zero NOT_INVENTORIED rows; inventory selection pass closed, while all partial/exception/vintage/issuer gates remain open as recorded.
- Report docs/GCR_CONTINUATION421_RESEARCH_VERIFICATION76_PART5_SAMOA_PATH_CHECK_FIXED63_INVENTORY_CLOSEOUT_20261203.md.


## GCR Continuation 421 — WSM Samoa and fixed-63 inventory closeout (2026-12-03)
- WSM was the final NOT_INVENTORIED member. Country-specific Samoa/Western Samoa Library searches and recursive checks of the four known trade roots found no Samoa-labelled import/export HS8 file or folder in the inspected scope. Generic Zambia, Saudi Arabia, Hong Kong, Singapore, Philippines and Peru matches were rejected.
- WSM PATH_CHECKED only; no inference of zero trade. Existing BOP C295-C297 was reused for duplicate prevention, not repeated.
- Fixed-63 manifest read-back: 63/63 rows have a status; NOT_INVENTORIED=0. Counts: PATH_CHECKED 29; FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN 17; FILES_FOUND_PAIRING_PASS 9; EXCEPTION_AUDITED_PARTIAL 6; FILES_FOUND_PATH_ALIAS_UNRESOLVED 2.
- Country inventory pass is closed; full GCR product/issuer comparison is not. Next priority is to close open data/provenance gates: missing value/quantity companions, non8 HS source corrections, source receipt/filter parameters, extraction timestamps, HS mapping vintages and issuer-specific shipment/contract evidence. No ranking/composite/stock signal until gates pass.
- Report: docs/GCR_CONTINUATION421_RESEARCH_VERIFICATION76_PART5_SAMOA_PATH_CHECK_FIXED63_INVENTORY_CLOSEOUT_20261203.md. ₹0; production invariants unchanged; UNKNOWN neither PASS nor FAIL.

## GCR Continuation 422 — fixed-63 country × product × listed-issuer evidence bridge, Stage 1 (2026-12-03)
- Fixed-63 inventory selection is now assigned for all 63 rows (0 NOT_INVENTORIED), but statuses remain heterogeneous: 29 PATH_CHECKED, 17 pairing-pass coverage-exception, 9 pairing-pass, 6 partial audits and 2 unresolved path aliases.
- Consolidated verified country/product channels include PPL/Chambal/Tata Chemicals–Morocco phosphate; AWL–Ukraine crude sunflower oil; Ashapura–Guinea bauxite; Hindalco–Peru copper origin; UPL/M&M–Paraguay; TVS/Bajaj/Balaxi–El Salvador; TVS/Bajaj/M&M/Escorts–Tanzania; Dr Reddy/Spark Minda–Uzbekistan; Bajaj/Sun Pharma–Brazil; weaker capability/project leads Thermax/Mongolia, KEC/Georgia, BHEL/Belarus and Mahindra/Panama.
- No national HS8 value is assigned to an issuer without shipment/counterparty evidence. Copper, energy, gold and electronics commodity clusters remain issuer-unallocated in several countries. 40/25/20/10/5 score, country ranking and stock signal NOT_COMPUTED.
- C422 report docs/GCR_CONTINUATION422_RESEARCH_VERIFICATION76_PART5_FIXED63_CROSS_COUNTRY_PRODUCT_ISSUER_EVIDENCE_BRIDGE_STAGE1_20261203.md. Next: resolve source receipt/vintage, non8/blank/missing-file exceptions and named issuer shipment/materiality before ranking.


## GCR Continuation 423 — Morocco source provenance follow-up (2026-12-03)
- New AUDIT-tab evidence and raw hashes captured for the two combined workbooks. Import: 320/320, 12 non8, source filename tokens import-data-2026-12-01T06-53-28.xlsx / 06-54-28.xlsx. Export: 2,566/2,566, 53 non8, source filename tokens export-data-2026-12-01T06-53-58.xlsx / 06-55-16.xlsx.
- XLSX core properties creator=openpyxl and created/modified 2026-12-01 11:10:21/22 are container metadata, not authenticated DGCIS extraction timestamps. Source receipt/filter/query, timezone and HS mapping vintage remain UNKNOWN.
- C423 report docs/GCR_CONTINUATION423_RESEARCH_VERIFICATION76_PART5_MOROCCO_AUDIT_TAB_PROVENANCE_AND_WORKBOOK_METADATA_20261203.md. No repeated pair QA; PPL/Chambal/Tata phosphate channel unchanged; no national HS value assigned to issuers.


## GCR Continuation 425 — Chile CHL FY2025-26 copper trade / listed-issuer bridge (2026-12-03)
- Reused C372 Chile product screen and C422 issuer-gap register; no repeated BOP/BCCh/IMF task.
- Current four Library files exact-pair PASS: Import 282/282; Export 2,713/2,713. Zero unmatched/duplicates/description/country mismatch. Strict HS8 259/282 import and 2,628/2,713 export; 23/85 non8; blank units 1/2. Current Export row count 2,713 supersedes old manifest snapshot 996; historical raw hash unavailable, so cause unresolved.
- FY25-26 Library totals Import USD5.034866bn / Export USD1.220327bn; copper basket HS26030000+74020010+74020090+74040012+74040022 USD2.382752bn. HS26030000 copper ores/concentrates USD2.199478bn; gold HS71081290 USD1.817487bn.
- Codelco official confirms concentrate supply agreement to Kutch Copper; KCL is wholly owned Adani Enterprises subsidiary. Chile→copper concentrate→KCL→NSE ADANIENT channel VERIFIED. National HS8 customs line not allocated to KCL. HINDCOPPER/Codelco exploratory MoU only; HINDALCO Chile shipment not established.
- C425 report docs/GCR_CONTINUATION425_RESEARCH_VERIFICATION77_PART3_CHILE_COPPER_KUTCH_COPPER_ISSUER_BRIDGE_20261203.md (commit cc33d809be1b7bb35d1948a0c5a1924aa8c647f2); fixed-63 CHL row updated (commit 9898dd81a0f14f3227446f7334ab11e0936b2e8d).
- CHL source receipt/filter, authenticated extraction timestamp/timezone, FY25-26 HS vintage, KCL procurement allocation and financial materiality remain UNKNOWN/NOT_CAPTURED. No market panel, matured outcomes, country score/rank or stock signal.
- Next unfinished actions: (1) recover CHL TIA/DGCIS query/export receipt and effective FY25-26 HS vintage; (2) obtain KCL official Chile-specific procurement volume/value and copper-segment materiality; (3) resolve old 996 vs current 2,713 export-row discrepancy only if old raw version/receipt appears; (4) continue next unclosed fixed-63 issuer/product gate without repeating PASS work. No production change; ₹0; UNKNOWN neither PASS nor FAIL.


## Fixed-63 inventory status after C425 (2026-12-03)
- Current fixed-63 manifest read-back: 63 rows / 63 unique codes; PATH_CHECKED 28; FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN 18; FILES_FOUND_PAIRING_PASS 9; EXCEPTION_AUDITED_PARTIAL 6; FILES_FOUND_PATH_ALIAS_UNRESOLVED 2; NOT_INVENTORIED 0.
- This supersedes the C422/C421 snapshot counts (29 PATH_CHECKED / 17 pairing-pass coverage-exception) because CHL advanced after C425's current raw-file pair audit. No country has been promoted to FULL_PASS by this status-count update. Provenance/vintage, issuer shipment allocation, financial materiality and market response remain separate gates.


## GCR Continuation 426 — Research Verification 77 Part 5: full-GCR preflight / PER blocker (2026-12-03)
- Re-fetched Master Ledger, current Priority Queue, Historical Task Registry and fixed-63 manifest; inspected /Peru Library inventory and searched for new official mapping, receipts and missing monthly payloads. Reused C422–C425 and C353/C355/C363/C365/C366/C367/C368/C369/C370/C371 evidence; no PASS work repeated.
- PER remains the queue's active highest-priority task. Library contains prior FY25-26 annual files/mapping/V3 and FY26-27 Apr-Sep four raw files, but no new FY26-27 QE/PC mapping/effective-vintage proof, TIA filter/export receipt, FY25-26 March Export or complete 12-month monthly Import Value/Quantity files.
- Existing FY26-27 Apr-Sep pair QA is reused; mapping code-presence 124/126 Import and 2,216/2,225 Export is diagnostic only, not vintage acceptance. Hindalco Peru country-origin verified; Peru-specific supplier/volume/spend/HS8 allocation/earnings materiality UNKNOWN. Adani/Kutch Peru activity remains reported plan/negotiation/exploration, execution UNKNOWN.
- Queue stop rule: switch only to independent tasks explicitly ranked above PER if official inputs inaccessible. No such higher-ranked independent task found in the current fetched queue; do not switch countries or invent a completion.
- Fixed-63 comparable Top-HS8 matrix remains NOT_COMPUTED / NOT_CERTIFIED; 40/25/20/10/5 score, country ranking, issuer materiality and synchronized market response remain NOT_COMPUTED/UNKNOWN. No GCR completion claim or stock signal.
- Detail: docs/GCR_CONTINUATION426_RESEARCH_VERIFICATION77_PART5_GCR_COMPLETION_PREFLIGHT_AND_PERU_SOURCE_BLOCKER_20261203.md. Next trigger: official Peru source receipts/raw monthly payloads and applicable mapping-vintage proof, or a newly ranked higher-priority independent task. ₹0; cohort and all production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## C429 queue status update (2026-12-03)
- PER remains the active highest-priority country task under the C428 stop-rule snapshot; no independent task is authorized above PER. Do not switch countries absent a newly fetched queue explicitly changing that priority.
- C429 completed a bounded read-back of the existing FY25-26 Peru Market Impact Matrix against the V3 mapped workbook. This closes only the read-back subtask, not the parent country gate.
- PER remains BLOCKED / NOT_ACCEPTED pending official TIA filter/export receipt and extraction timestamp, FY26-27 mapping effective-vintage proof, missing FY25-26 monthly payloads and issuer shipment/counterparty materiality. Existing pair QA remains reused; no rerun.
- Next action: wait for/inspect new official source receipts or original monthly files in Library; then validate only the newly arrived evidence and proceed to issuer and synchronized market-response gates. No country ranking or stock signal.
- C429 report: `docs/GCR_CONTINUATION429_RESEARCH_VERIFICATION78_PART2_PERU_MARKET_IMPACT_MATRIX_READBACK_AND_ISSUER_GATE_20261203.md` (commit `43bc4622fa7282c6cd7ec9d7c58a7132d7554d58`).


## C430 queue status update (2026-12-03)
- PER remains active highest-priority task; no higher-ranked independent task authorized. Do not switch countries absent a newly fetched queue update.
- C430 completed a bounded official TIA portal-vintage and Peru Library delta audit. TIA currently states DGCIS data through Sep-2026 and current classification uses FY2026-27 mapping; this is not a Peru-specific extraction receipt or a mapping file/effective-date proof.
- No new Peru raw source bytes or receipts found. Parent PER remains BLOCKED / NOT_ACCEPTED pending Peru-specific official extraction, missing FY25-26 monthly payloads, FY26-27 mapping-vintage proof and issuer shipment/procurement allocation. Fixed-63 comparable matrix and 40/25/20/10/5 score remain NOT_COMPUTED / NOT_CERTIFIED.
- Next: validate only newly supplied official receipt/raw files or mapping-vintage evidence; no PASS reruns, no unsupported country switch, no stock signal. C430 report: `docs/GCR_CONTINUATION430_RESEARCH_VERIFICATION78_PART3_PERU_TIA_OFFICIAL_VINTAGE_AND_LIBRARY_DELTA_20261203.md` (commit `b76df0c306d29990e3863d60bbee93d97ac75fa5`).


## C431 queue status update (2026-12-03)
- PER remains active highest-priority task; no higher-ranked independent task authorized. No country switch.
- C431 inspected the official TIA Data Extraction UI and manual. Exact available controls include FY/CY, month, country, direction, HS8, Value/Volume and USD/INR display units; CSV/XLSX export is documented.
- The form was not submitted; no Peru-specific download, extraction receipt or raw bytes were captured. This closes only the UI-contract audit, not the Peru data gate.
- Parent PER remains BLOCKED / NOT_ACCEPTED; monthly FY25-26 payloads, extraction receipt, FY26-27 mapping effective-vintage and issuer shipment materiality remain open. GCR NOT_COMPLETE / NOT_CERTIFIED.
- C431 report: `docs/GCR_CONTINUATION431_RESEARCH_VERIFICATION78_PART4_PERU_TIA_FILTER_CONTRACT_AND_EXECUTION_BOUNDARY_20261203.md`. No PASS reruns, country switch, stock signal or production change.


## C432 queue status update (2026-12-03)
- PER remains active highest-priority task; no country switch.
- New user metadata describes Peru reporter / Import / World partner monthly FY25-26 HS8 Value, but exact CSV is absent from current attachments/Library and SHA-256 is a placeholder. Record as metadata-only, not raw capture.
- This scope measures Peru imports from the world, not India's imports from Peru. Require separate bilateral India↔Peru extract before Indian issuer attribution. Exact source endpoint/vintage and 10-digit NANDINA→HS8 crosswalk also unresolved.
- Parent PER remains BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE / NOT_CERTIFIED. C432 report: `docs/GCR_CONTINUATION432_RESEARCH_VERIFICATION78_PART5_PERU_IMPORT_HS8_VALUE_PROVISIONAL_RECEIPT_GATE_20261203.md`. No production or cohort changes.


## C433 queue status update (2026-12-03)
- PER remains active priority; no country switch.
- Completed the Peru Arancel 2022 10-digit→8-digit NANDINA parent crosswalk; preserved 8,017 source rows, descriptions and AD VALOREM, with 7,672 parents and 206 multi-child parents. Output saved under `/Peru/QA/`.
- Reused Import/Export mapped V2 files and audited Value/Volume dimensions. Exact-key intersections against Peru NANDINA parents are diagnostic only because the files carry India-side ITCHS8, not Peru national 10-digit codes. Direct mapping QA cannot be certified without official India ITCHS↔NANDINA concordance.
- FY2025-26 amendment gate PARTIAL_PASS: MEF confirms current Arancel 2022; DS 338-2025-EF updates selected price-band tables effective 2026-01-01; complete dated code-level amendment concordance remains open.
- Peru parent remains BLOCKED / NOT_ACCEPTED; no GCR completion, stock signal or production change. C433 report: `docs/GCR_CONTINUATION433_RESEARCH_VERIFICATION78_PART6_PERU_NANDINA_CROSSWALK_AND_FY25_26_MAPPING_QA_20261203.md`.


## Continuation 434 — Research Verification 79 Part 1: Peru FY2026-27 ITC(HS) amendment and source-vintage gate (2026-12-03)
- Report: `docs/GCR_CONTINUATION434_RESEARCH_VERIFICATION79_PART1_PERU_FY26_27_ITC_HS_AMENDMENT_AND_VINTAGE_GATE_20261203.md`; commit `ac44de96fd78c5e9cc584178c2686bcff3a9e0f2`.
- Reused C429-C433, existing crosswalk/V2/V3 QA and four FY2026-27 Apr-Sep India-side bilateral HS8 Library files (Import Value/Quantity; Export Value/Quantity). No PASS QA rerun; no duplicate source bytes admitted.
- Official TIA states current DGCIS classification uses FY2026-27 mapping, but public downloadable mapping list ends at FY2025-26. FY2026-27 mapping file/version/effective date and code-change concordance remain NOT_CAPTURED.
- New official DGFT evidence: Notification 24/2026-27 (22-Jul-2026) amends ITC(HS) Schedule-I Import Policy; Notification 26/2026-27 (27-Jul-2026) amends Schedule-II Export Policy. Both are immediate-effect amendments with inserted/deleted/amended/split/merged codes and/or descriptions. Code-by-code impact against Peru HS8 file keys not yet audited.
- No Peru-specific TIA extraction submitted; no filter receipt/query ID/authenticated export timestamp/raw-download hash. FY25-26 missing March Export and complete 12-month monthly Import Value/Quantity remain open.
- C434 bounded audit COMPLETED; parent PER BLOCKED / NOT_ACCEPTED; India ITCHS↔Peru NANDINA concordance NOT_CERTIFIED; GCR NOT_COMPLETE. Fixed-63 comparable matrix, score/rank, issuer materiality and synchronized NSE response remain NOT_COMPUTED/UNKNOWN; no stock signal.
- Next: inspect DGFT annexures against bilateral Peru HS8 code keys, then obtain official FY26-27 DGCIS mapping/effective date and genuine TIA receipt. ₹0; fixed cohort and production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 435 — Research Verification 79 Part 2: Peru FY2026-27 Code-Level Exception Matrix (2026-12-03)
- Report: `docs/GCR_CONTINUATION435_RESEARCH_VERIFICATION79_PART2_PERU_FY26_27_CODE_LEVEL_EXCEPTION_MATRIX_20261203.md`; commit `1bead07bc00bc279a59fbe3330be8d5eff5415c7`.
- Reused the four existing FY26-27 Apr-Sep India-side Peru bilateral HS8 workbooks and C433 NANDINA crosswalk; no PASS work rerun. Import Value/Quantity: 136 unique keys each, exact key-set match, zero duplicates (PASS). Export Value/Quantity: 2,240 unique keys each, exact key-set match, zero duplicates (PASS).
- Exact direction-specific DGFT overlap: 5 Import Schedule-I code matches (08104020, 08119092, 08119099, 13021939, 84219990); 9 Export Schedule-II matches (13021921, 13021925, 13021939, 29242999, 29333999, 39232999, 84159090, 84219910, 84219990). 14 directional rows / 12 distinct HS8 codes.
- Matched six-month values: India imports from Peru USD5,541,173; India exports to Peru USD1,369,170. These are source-file USD sums, not issuer materiality or stock returns. Quantities retained by native unit; KGS and NOS not combined.
- All 14 matched bilateral source rows have blank HS Description cells; notification descriptions are used only as labels. Six Import Notification 24 Annexure-II description-revision codes (29171970, 29333700, 73051119, 73051219, 73051919, 73061919) had zero exact matches in the four files.
- Critical limitation: India-side ITC(HS) bilateral HS8 keys are not Peru-reporter national 10-digit codes. Official India ITCHS↔Peru NANDINA concordance, FY26-27 DGCIS mapping version/effective date and Peru-specific TIA receipt remain missing. Therefore overlap is DIAGNOSTIC ONLY; no old-parent values redistributed; no mapping PASS.
- C435 bounded exception audit COMPLETED; parent PER BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE / NOT_CERTIFIED; no issuer-level materiality, market-response panel, country rank or stock signal.
- Workbook: `PERU_C435_FY2026-27_CODE_LEVEL_EXCEPTION_MATRIX.xlsx`; SHA-256 `564b1dcc89d84f652313e3006d26d7ba3431b3d7ab0efc4cf4294b0c1778355f`.
- Next: obtain official FY26-27 DGCIS mapping/version and India ITCHS↔Peru NANDINA concordance; then re-open only the affected HS8 code rows and issuer evidence. ₹0; fixed-63 cohort and all V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 436 — Research Verification 79 Part 3: Official India ITC(HS) ↔ Peru NANDINA Affected-Code Reconciliation (2026-12-03)
- Report: `docs/GCR_CONTINUATION436_RESEARCH_VERIFICATION79_PART3_PERU_INDIA_ITCHS_NANDINA_AFFECTED_CODE_RECONCILIATION_20261203.md`; commit `881fa52d0273e7035f039284f497c8556fdeb221`.
- Reviewed official SUNAT Arancel 2022 portal/PDF, SUNAT structure/correlations pages, Peru MEF tariff policy, India DGCIS ITC-HS 2022, and DGFT Notifications 24/2026-27 and 26/2026-27. Official bilateral India ITC(HS)8↔Peru NANDINA8/10 concordance was NOT LOCATED in reviewed official public sources.
- Used shared HS6 prefix only to enumerate Peru-side candidate NANDINA8 lines from the saved Peru 10D→NANDINA8 crosswalk. 14 directional rows / 12 distinct India HS8 codes; 55 candidate tariff rows. 0 mappings accepted/certified; HS6 is candidate-generation only.
- Critical collisions: 08119092 numeric match has India description Blueberries vs Peru 0811.90.92.00 Camu Camu (Myrciaria dubia), A/V 11%; reject. 84219910 numeric match has India Notification 26 description household RO membrane element vs Peru 8421.99.10.00 engine-filter element, A/V 0%; reject.
- Other key candidate findings: 08104020→single broader Peru 08104000 Vaccinium line; 13021921/25/39 map only to multi-candidate Peru 130219 family with no species-level proof; 29242999, 29333999, 39232999 each have multiple Peru splits; 84159090→single broad Peru 84159000 Parts line; 84219990→Peru 84219910/90 candidates, no one-to-one proof.
- No same-number code assumed equivalent; no trade values redistributed; no company exposure or stock impact inferred. C435 source rows have blank descriptions, so product-level resolution remains pending.
- Workbook: `PERU_C436_OFFICIAL_ITCHS_NANDINA_AFFECTED_CODE_RECONCILIATION.xlsx`; SHA-256 `8a9f050c0bccce3ddde8d7f3f7fa7114497161d3f13446cada39289b5052076f`.
- Acceptance: official source discovery PASS; candidate enumeration/reconciliation COMPLETED; bilateral concordance NOT_LOCATED/BLOCKED; certified mappings 0; Peru parent PER BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE / NOT_CERTIFIED; no country rank or stock signal.
- Next: obtain official SUNAT item-level classification/correlation response and DGCIS FY26-27 directory/version/effective date; recover product-level descriptions for all 14 rows; promote only supported code pairs with relation type and version evidence. ₹0; fixed-63 cohort and all V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 437 — Research Verification 79 Part 4: Peru Official Classification & Unresolved Code Resolution (2026-12-03)
- Report: `docs/GCR_CONTINUATION437_RESEARCH_VERIFICATION79_PART4_PERU_OFFICIAL_CLASSIFICATION_AND_UNRESOLVED_CODE_RESOLUTION_20261203.md`; commit `947fd6ddf28deb2022676c39088ce0165427d864`.
- Re-reviewed official SUNAT Arancel 2022, tariff structure and theoretical correlation index; India DGFT Notifications 24/2026-27 (Import Schedule-I) and 26/2026-27 (Export Schedule-II); DGCIS ITCHS directory/8-digit lookup pages; and Department of Commerce TradeStat directory note.
- Peru rule confirmed: NANDINA is 8 digits; Peru national tariff identification is 10 digits. SUNAT public correlation index has no India-specific bilateral concordance. No official bilateral India ITC(HS)↔Peru NANDINA file was located.
- DGCIS master directory gate remains open: public edition list surfaced through 2017; 8-digit lookup page currently says “New Website Coming Soon”; TradeStat Help says its latest DGCIS directory is April 2024. Thus separate DGCIS FY2026-27 master directory/version/effective date is NOT_VERIFIED. DGFT 2026 notifications are schedule amendments, not proof of obtaining that master directory.
- Confirmed 08119092 collision: India DGFT description = Blueberries; Peru 0811.90.92.00 = Camu Camu (Myrciaria dubia), A/V 11%; reject numeric equivalence.
- Confirmed 84219910 collision: India DGFT description = household-type RO membrane element; Peru 8421.99.10.00 = filter elements used in engine filters; reject numeric equivalence.
- Botanical audit: India 13021921 = Withania somnifera; 13021925 = Emblica officinalis; 13021939 = Other. Peru Arancel 2022 lists Uncaria tomentosa retail extract, soy extract and residual “Other” lines under 1302.19; no Withania- or Emblica-specific Peru tariff line found. No species-level pair certified.
- Remaining directional rows (08104020, 08119099, 13021939, 29242999, 29333999, 39232999, 84159090, 84219990) remain broad/multi-candidate/unresolved due absent item-level description or non-unique Peru national splits.
- C437 public-source classification audit COMPLETED; 14 directional rows retained; 0/14 one-to-one mappings certified; SUNAT written clarification NOT_REQUESTED; no external contact made. C435 source descriptions remain blank, so item-level resolution cannot be inferred.
- Workbook: `PERU_C437_OFFICIAL_CLASSIFICATION_AND_UNRESOLVED_CODE_RESOLUTION.xlsx`; SHA-256 `08e610c7c95068236423dd469396953e70404d4fc02163fe1d832dd61dfa018f`.
- Acceptance: public-source review COMPLETED; official bilateral concordance NOT_LOCATED; DGCIS FY26-27 directory/version NOT_VERIFIED; SUNAT product-specific clarification PENDING USER APPROVAL; Peru parent BLOCKED / NOT_ACCEPTED; GCR Peru NOT_COMPLETE / NOT_CERTIFIED; no issuer exposure or stock signal.
- Next: obtain DGCIS FY26-27 master directory/version/effective date; recover item-level product descriptions for all 14 rows; ask SUNAT for written product-specific clarification only after explicit approval. ₹0; fixed-63 cohort and V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 438 — Research Verification 79 Part 5: Peru Official Evidence Gap & Product-Level Recovery Audit (2026-12-03)
- Report: `docs/GCR_CONTINUATION438_RESEARCH_VERIFICATION79_PART5_PERU_OFFICIAL_EVIDENCE_GAP_AND_PRODUCT_LEVEL_RECOVERY_20261203.md`.
- Inspected the four saved C435 India↔Peru bilateral source workbooks directly (Import Value, Import Quantity, Export Value, Export Quantity; FY2026-27 Apr–Sep). Pair key counts remain Import 136 and Export 2,240; all 14 directional exception source rows were found exactly once in both the relevant value and quantity files.
- Critical correction to the interpretation: the source rows contain **0/14 populated HS Description fields**. This confirms product identity cannot be recovered from those row descriptions. No descriptions were imputed from nearby codes or tariff labels.
- Recomputed six-month directional values from source files: Import exceptions USD 5,541,173; Export exceptions USD 1,369,170; total directional source value USD 6,910,343. Quantities retained in native units, not added across KGS/NOS. Values remain India-reported bilateral trade observations, not issuer materiality.
- Official DGCIS evidence: full ITC-HS 2022 PDF found (effective 1-Apr-2022); official DGCIS ITC-HS page exposes 2003/2007/2012/2017/2022 editions; legacy 8-digit lookup UI has year selector and code search. DGCIS 2024-25 report mentions 99-chapter ITCHS Revision 2024 with insertions/deletions/modifications, but no complete downloadable FY2026-27 row-level master directory/version/effective date was obtained. DGFT Notifications 24/2026-27 and 26/2026-27 remain schedule-specific amendments, not a substitute for a full master directory.
- The official DGCIS ITC-HS 2022 PDF does not include the newly observed codes 08119092, 13021921, 84219910, 29333999 in searchable text; those code descriptions must be sourced from the applicable later official amendment/version, not backfilled from the 2022 base PDF.
- SUNAT official guidance confirms tariff classification is product-specific and depends on commercial/technical name, identifying characteristics, components, use, graphics and presentation. SUNAT provides a searchable classification-resolution database by description; however its linked query backend was inaccessible to the current web retrieval, so no claim is made that no matching resolutions exist.
- C438 created a reproducible query protocol for SUNAT resolution search terms covering blueberries/Vaccinium, Camu Camu, Withania, Emblica, plant extracts, RO membranes, engine-filter elements, filtration parts, chemical compounds, plastic bags and AC parts. Exact chemical classification still requires molecule/CAS/specification; broad HS residual labels cannot identify products.
- Workbook: `PERU_C438_OFFICIAL_EVIDENCE_GAP_AND_PRODUCT_LEVEL_RECOVERY_AUDIT.xlsx`; SHA-256 `4fd203bf77ac3765176b23a801ac3a5c324650a0e45a6baa41deddbbdf85975e`.
- Acceptance: four source workbooks inspected; 14/14 exception rows paired; source-description completeness 0/14; official SUNAT resolution search facility identified but result-level search pending; DGCIS FY26-27 master directory/version NOT_VERIFIED; bilateral concordance NOT_LOCATED; certified mappings 0/14; Peru parent BLOCKED / NOT_ACCEPTED; GCR Peru NOT_COMPLETE / NOT_CERTIFIED.
- Next: obtain item-level commercial invoice/packing-list/technical descriptions for the 14 affected lines, or equivalent official customs line data; search SUNAT resolution portal against those actual descriptions; independently obtain the DGCIS 2024/2026 current 8-digit schedule and effective-date evidence. Only then escalate the irreducible product-specific cases for SUNAT clarification. No external contact made.
- Controls: ₹0 research spend; fixed 63-country cohort; V11.3 production selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged; UNKNOWN neither PASS nor FAIL; no trade value redistribution, issuer exposure, country rank or stock signal.


## Continuation 439 — Fixed-63 trade-to-issuer preflight / stop-rule reaffirmation (2026-12-03)
- Latest fixed-63 inventory has 63 rows: 28 PATH_CHECKED, 18 FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN, 9 FILES_FOUND_PAIRING_PASS, 6 EXCEPTION_AUDITED_PARTIAL, 2 FILES_FOUND_PATH_ALIAS_UNRESOLVED. This is not a completed product/issuer ranking; market_panel_status remains UNKNOWN_NOT_CAPTURED for all 63.
- Fresh Library search found no new Peru invoice descriptions/specifications/CAS, TIA receipt, or FY26-27 DGCIS mapping version/effective-date proof. Existing C435/C437 files only.
- PER remains BLOCKED / NOT_ACCEPTED. C438/C439 confirm the missing evidence boundary. No external contact made.
- Queue stop rule remains: do not switch country until an updated queue explicitly ranks an independent task above PER. This continuation did not authorize a country switch.
- Full 63-country product/issuer matrix NOT_COMPUTED / NOT_CERTIFIED; no GCR rank or stock signal.
- Detail: docs/GCR_CONTINUATION439_FIXED63_TRADE_TO_ISSUER_PREFLIGHT_AND_PERU_BLOCKER_20261203.md.


## Continuation 440 — Commercially material trade-data scope and evidence-tier policy (2026-12-03)
- User-fixed research rule: for each country, collect and use only import/export information with a plausible, traceable channel to Indian listed-company operations and Indian equity-market outcomes. Prioritize commercially material products, trade values/volumes, direction, partner concentration, tariff/policy changes, supply-chain dependence, and issuer-linked evidence where publicly available.
- Phase 1 must use readily accessible, lawful, free official/public sources and robust aggregate/product-level data. Prefer reproducible official customs/trade-statistics datasets and official policy/tariff sources. Avoid delaying the research for hard-to-access, legally restricted, confidential, low-materiality, or high-cost records (e.g. private invoices, packing lists, confidential DAM fields, private RUC/IEC or broker records).
- Keep a deferred-evidence register for difficult or legally constrained fields. Retrieve them only when the field is material to an unresolved decision and a lawful/public or user-authorized route exists. No scraping around access controls, no bypassing CAPTCHA/login, no paid databases/services, and no external contact without explicit user approval.
- Evidence tiers: (A) official public aggregate/product trade data and official policy/tariff sources; (B) official public shipment/customs line details when lawfully accessible; (C) user-provided or explicitly authorized private commercial documents; (D) difficult/restricted/low-priority evidence deferred. Never treat inferred product identities, code overlap, or aggregate HS values as invoice-level proof.
- Decision rule: prioritize by potential Indian listed-company materiality, availability/reliability, and research time; record source, vintage, unit, direction, limitations, and confidence. Unknown remains UNKNOWN, not PASS/FAIL. Do not block a country-level first-pass market/supply-chain assessment solely because confidential shipment documents are unavailable; mark the affected detail UNKNOWN and proceed with supported higher-level evidence.
- Applies consistently to the fixed 63-country cohort and future country work. Does not alter the 63-country denominator, CORE-672, V11.3 engines, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, or any trading logic. Budget remains ₹0; official/free sources only.


## Continuation 441 — Research Verification 80 Part 1: Peru Commercial Materiality First Pass (2026-12-03)
- Report: `docs/GCR_CONTINUATION441_RESEARCH_VERIFICATION80_PART1_PERU_COMMERCIAL_MATERIALITY_FIRST_PASS_20261203.md`; commit `9b53fce7bfd0355f8be3303b7187455528ae7bc4`.
- Re-fetched current Master Continuity & Acceptance Ledger, this queue and fixed-63 inventory (63 rows); reused C435-C440 and C363 Peru FY25-26 mapped V3 / issuer bridge. No accepted PASS pair QA or mapping work rerun.
- Applied C440 policy to reconcile old Peru stop-rule: confidential invoices / private records do not block a supported first-pass country assessment. Peru FY25-26 Import/Export product materiality can proceed; FY26-27 affected-code classification / mapping vintage / TIA receipt remain separately BLOCKED.
- Directly inspected four FY25-26 Library raw workbooks. Import 154/154 and Export 2,646/2,646 exact value-quantity HS-key pairing; zero duplicate keys, zero description mismatches, country PERU. Source sums: India imports USD8,870,464,667; exports USD1,149,132,060; total USD10,019,596,727. Native quantity units preserved.
- Import basket: unwrought gold HS71081290 USD7,920.946m (89.30%); copper ores HS26030000 USD720.593m (8.12%); tin HS80011090 USD64.784m; silver HS71069229 USD37.618m and HS71069221 USD34.128m. Top five = 98.96%.
- Export basket: HS87 vehicles USD374.382m (32.58%); HS52 cotton USD163.794m (14.25%); HS30 pharma USD95.841m (8.34%); HS84 machinery USD78.139m (6.80%); HS53 vegetable textile fibres USD48.842m (4.25%).
- Issuer channels: Hindalco official copper due-diligence report lists Peru among copper sourcing countries; no Peru tonnage/supplier/HS8/revenue share. Bajaj Auto FY26 MD&A names Peru among export-growth contributor countries. TVS Peru official site identifies Indian Motos S.A.C. as TVS official representative. Exact HS8 shipment-to-issuer allocation remains NOT_ESTABLISHED. Gold importer/issuer allocation UNKNOWN.
- Embassy of India FY25-26 trade total USD10.02bn / exports USD1.15bn / imports USD8.87bn corroborates rounded raw-file totals.
- Peru first-pass status PARTIAL / NOT_FULLY_ACCEPTED; FY26-27 14 exception rows remain 0/14 certified bilateral India ITC(HS)↔Peru NANDINA mappings; 0/14 source descriptions; DGCIS mapping vintage / TIA receipt NOT_VERIFIED; market panel UNKNOWN.
- Next: continue next unfinished fixed-63 country with available trade files and uncompleted issuer bridge; preserve Peru FY26-27 exceptions in deferred-evidence register. No composite rank, GCR country rank or stock signal.
- Controls: ₹0; free official sources; no private access / external contact / access-control bypass; fixed 63 cohort; CORE-672, V11.3 production logic and invariants unchanged; UNKNOWN neither PASS nor FAIL.

### Updated execution rule after C440
A blocked confidential / difficult item-level evidence gate must not block a supported aggregate or product-level first-pass for that country. Keep the blocked detail in a separate exception/deferred-evidence register and proceed to the next unfinished cohort country. Do not change cohort membership, denominator, or accept unsupported code mapping.


## Continuation 442 — Research Verification 80 Part 1: Philippines Commercial Materiality First Pass (2026-12-03)
- Report: `docs/GCR_CONTINUATION442_RESEARCH_VERIFICATION80_PART1_PHILIPPINES_COMMERCIAL_MATERIALITY_FIRST_PASS_20261203.md`; commit `c078afcb610527e0d0d5b98a130d802d8d5ecb55`.
- Reused Philippines FY2025-26 validation report dated 2026-12-02. Existing HS8 Value/Quantity pair QA PASS: Export 3,782/3,782; Import 908/908; no duplicate or blank HS codes; descriptions match; all country labels PHILIPPINES. Seven-digit numeric HS values had already been zero-padded in the validated output; no re-QA or re-padding.
- Four validated monthly workbooks inspected. USD totals: India imports from Philippines USD1,568,381,702; India exports to Philippines USD2,332,312,711; total USD3,900,694,413; India surplus USD763,931,009. DGCIS TIA rounded totals and PIB FY26 bilateral total USD3.9bn independently corroborate.
- Import leaders: gold HS71081290 USD218.248m; copper ores HS26030000 USD109.982m; unrefined copper/anodes HS74020090 USD95.443m; phosphoric acid HS28092010 USD70.234m; digital ICs HS85423100 USD68.059m; office-machine parts HS84734090 USD61.192m; blister copper HS74020010 USD55.215m.
- Export leaders: frozen boneless bovine meat HS02023000 USD176.597m; retail medicaments HS30049099 USD175.806m; motorcycles HS87112029 USD98.651m; special-purpose vehicles HS87059090 USD76.990m; frozen potatoes HS20041000 USD62.255m; passenger cars HS87032191 USD57.113m; 3-wheeler chassis HS87060031 USD47.118m.
- Issuer channels: Sun Pharma Philippines Inc. subsidiary financial statements establish India-origin pharmaceutical group channel and FY25 subsidiary revenue PHP652.634m; exact HS8 attribution UNKNOWN. Bajaj Auto official Philippine distributors and TVS Motor official Philippines presence establish product-country channels; exact HS8 allocation UNKNOWN. Copper/gold/electronics importer-to-listed-issuer allocation UNKNOWN.
- Philippines first-pass PARTIAL / NOT_FULLY_ACCEPTED; synchronized market panel UNKNOWN; no rank/composite/stock signal.
- Next: proceed to next unfinished fixed-63 country; reuse accepted PASS work.
- ₹0, free official sources; fixed cohort and all V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Next selected task after C442 — Poland (POL), QUEUED
- Fixed-63 inventory already records four FY2025-26 source files for Poland and accepted exact HS-key pair QA: Import 1,938/1,938; Export 3,451/3,451; zero unmatched/duplicates/description/country mismatches; non-8-digit exceptions 32 Import / 109 Export and one blank Unit Name in each quantity workbook. Reuse this PASS; do not rerun pair QA.
- Next continuation C443: compute product leaders and basket shares from the existing four Poland workbooks; preserve native quantity units; verify issuer-country product channels using official public evidence; distinguish company-country presence from exact HS8 shipment/revenue attribution.
- Status: QUEUED / NOT_STARTED for commercial materiality bridge; source pair PASS remains inherited, not a C443 result.


## Continuation 443 — Research Verification 80 Part 3: Poland Commercial Materiality First Pass (2026-12-03)
- Report: `docs/GCR_CONTINUATION443_RESEARCH_VERIFICATION80_PART3_POLAND_COMMERCIAL_MATERIALITY_FIRST_PASS_20261203.md`; commit `7c47b1a9dec4039da2dac2f3f254b95f28326ffa`.
- Preflight: re-fetched current Master Continuity Ledger, GCR Priority Queue, fixed-63 inventory and C441/C442 reports. Poland is next queued country. Reused existing accepted pair QA: Import 1,938/1,938; Export 3,451/3,451 exact pair match; no duplicate/unmatched/description/country mismatches. Not rerun.
- Four Library workbooks inspected directly. FY2025-26 India imports from Poland USD1,250,164,792; exports to Poland USD2,796,273,922; total USD4,046,438,714; India surplus USD1,546,109,130. DGCIS TIA FY25-26 YTD dashboard rounded figures ~$1.25bn import / ~$2.8bn export corroborate.
- Import top lines: coal coke HS27040090 USD239.988m (19.20%); whey protein/albumin HS35022000 USD62.600m; turbojets HS84111200 USD56.995m; aluminium alloy plates HS76061200 USD52.455m; iron/steel scrap HS72044900 USD48.577m; synthetic rubber HS40021990 USD37.440m; brass scrap HS74040022 USD29.762m; electrodes HS85451900 USD26.052m; fresh apples raw source code 8081000 USD21.844m (code remains literal/non-8-digit exception); MRI equipment HS90181300 USD21.788m.
- Export top lines: cotton T-shirts HS61091000 USD70.255m; ceramic tiles HS69072100 USD65.424m; retail medicaments HS30049099 USD64.849m; granite/stone HS68022390 USD50.264m; instant coffee HS21011120 USD41.212m; optical fibres HS90011000 USD40.505m; agricultural tyres HS40117000 USD37.266m; coated flat steel HS72107000 USD34.681m; vehicle parts HS87089900 USD31.029m; turbojets HS84111200 USD28.143m.
- Issuer channels: Glenmark FY24-25 report lists wholly-owned Glenmark Pharmaceuticals Sp. z.o.o. Poland; relevant country/pharma footprint, but HS30049099 customs allocation/revenue UNKNOWN. Infosys Poland 100% subsidiary is services-only evidence, not merchandise attribution. Uflex 2025-26 report lists Polish subsidiary but states PlasticFix Europa not yet commenced operations; no HS39 revenue attribution. Sector hypotheses for coke/steel scrap/aluminium/rubber not issuer-confirmed; do not assign Tata Steel/JSW/Jindal/tyre issuers absent importer/source link.
- Existing code exceptions: 32 Import / 109 Export non-8-digit source representations; one blank Unit Name in each quantity workbook. No new padding or mapping. Market panel UNKNOWN.
- Poland first-pass PARTIAL / NOT_FULLY_ACCEPTED; no country rank/GCR composite/stock signal.
- Next: select next country from live inventory/source availability and accepted gates; skip PASS.
- ₹0; free official/public sources; fixed cohort and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 443 — Research Verification 80 Part 3: Poland Commercial Materiality First Pass (2026-12-03)
- Report: `docs/GCR_CONTINUATION443_RESEARCH_VERIFICATION80_PART3_POLAND_COMMERCIAL_MATERIALITY_FIRST_PASS_20261203.md`; commit `7c47b1a9dec4039da2dac2f3f254b95f28326ffa`.
- Reused pre-existing Poland FY25-26 pair QA PASS: Import 1,938/1,938; Export 3,451/3,451; zero unmatched/duplicates/description/country mismatches. Not rerun. Non-8-digit exceptions remain 32 import / 109 export; one blank unit in each quantity file.
- Four Library files directly inspected; import USD1,250,164,792; export USD2,796,273,922; combined USD4,046,438,714; India surplus USD1,546,109,130. DGCIS TIA rounded FY25-26 YTD $1.25bn import / $2.8bn export corroborates.
- Imports led by coke HS27040090 USD239.988m (19.20%), whey protein USD62.600m, turbojets USD56.995m, aluminium alloy plates USD52.455m, steel scrap USD48.577m, synthetic rubber USD37.440m. Source literal code 8081000 for apples retained without padding.
- Exports led by cotton T-shirts HS61091000 USD70.255m, ceramic tiles HS69072100 USD65.424m, retail medicaments HS30049099 USD64.849m, granite USD50.264m, instant coffee USD41.212m, optical fibre USD40.505m, agricultural tyres USD37.266m, coated flat steel USD34.681m, vehicle parts USD31.029m.
- Glenmark FY24-25 report verifies wholly-owned Poland pharmaceutical subsidiary; HS30049099 customs/revenue allocation UNKNOWN. Infosys Poland 100% subsidiary verifies services presence only. Uflex report lists Poland subsidiary but notes PlasticFix Europa not commenced; no shipment/revenue link. Coke, scrap, aluminium and rubber importer-to-listed-issuer assignments remain unverified.
- Poland first-pass PARTIAL / NOT_FULLY_ACCEPTED; market panel UNKNOWN; no rank or stock signal.
- Next: inspect fixed-63 inventory and prior country artifacts, then choose next country with available source files and uncompleted issuer/materiality bridge; do not assume alphabetical order or repeat PASS.
- ₹0, free official sources; fixed cohort, CORE-672 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## C444 — Argentina (ARG) commercial materiality first pass (2026-12-04)
- Status: PARTIAL / NOT_FULLY_ACCEPTED; pair-QA inherited PASS, commercial materiality analyzed.
- Four Library workbooks inspected. FY2025-26 India imports USD4.955bn; exports USD1.013bn; total USD5.968bn; deficit USD3.942bn.
- Import concentration: soybean oil HS15071000 USD2.848bn; gold HS71081290 USD902.063m; sunflower oil HS15121110 USD817.570m. Export leaders include automotive diesel HS27101944 USD176.496m; motorcycles HS87112029 USD48.959m; herbicides HS38089399 USD41.082m; diesel-engine parts HS84099941 USD30.541m.
- Bajaj, TVS, UPL, KABIL and ONGC Videsh public Argentina product/strategic channels identified; no exact national HS8 customs allocation or revenue link. Oilseed/gold importer attribution UNKNOWN; market panel UNKNOWN.
- Report: `docs/GCR_CONTINUATION444_RESEARCH_VERIFICATION80_PART4_ARGENTINA_COMMERCIAL_MATERIALITY_FIRST_PASS_20261204.md`. Do not rerun pairing QA; retain 17 import and 40 export non8 rows without padding; source vintage/receipt/timestamp UNKNOWN.
- Next: choose next unfinished country from live fixed-63 inventory, reusing PASS work.


## India Trade Exposure / GCR country-to-issuer overlay — Continuation 446 selection (2026-12-04)
- Separate research lane under the user-directed 40/25/20/10/5 research-priority policy; this does not reorder or override the upstream 63-country BOP/FX source-validation queue and does not change production weights.
- Current selected country: **Nigeria (NGA)**. Reason: High Commission of India reports FY2025-26 bilateral trade USD9.02818bn; crude petroleum and LNG represent ~89.55% of the current Library import Value-file total. Four FY25-26 Library workbooks exist and pair gates are now established.
- C446 corrects C362's export Value/Quantity row count from 996 to 4,965 and export value from USD541.144m to USD3,131.822070m. Export pair 4,965/4,965 PASS; strict HS8 4,788/4,965 PARTIAL. Import PASS retained at 373/373; no repeat.
- Issuer channels: Bajaj Auto Nigeria 2W/3W; TVS product catalogue with historic dispatch-pause caveat; IOCL–NNPC historical contract only; UFlex Nigeria subsidiary with FY26 turnover INR60,863.91 lakh and PAT INR8,142.78 lakh. Exact HS8 shipment allocation remains UNKNOWN.
- Next Nigeria gate: official DGCIS raw query/filter/period/mapping-vintage receipt; reconcile USD0.517930m export residual; company-specific public sales/dispatch data. No confidential customs data, external contact or paid source.
- Report: `docs/GCR_CONTINUATION446_RESEARCH_VERIFICATION81_PART3_NIGERIA_EXPORT_VALUE_CORRECTION_AND_ISSUER_BRIDGE_20261204.md`; ₹0; fixed cohort and production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 81 — Part 4 / C447 — Nigeria provenance gate closed as UNKNOWN; Tanzania next issuer bridge candidate (2026-12-04)
- Report: `docs/GCR_CONTINUATION447_RESEARCH_VERIFICATION81_PART4_NIGERIA_DGCIS_PROVENANCE_AND_ISSUER_EVIDENCE_20261204.md`; commit `9bee0e04573c31a517b9ba919914e91c079259eb`.
- Nigeria source workflow and DGCIS mapping/period caveats now documented; raw country-specific receipt/filter/vintage not captured. HCI vs Library export residual USD0.517930m remains unexplained; no forced reconciliation.
- UFlex audited Nigeria subsidiary and 45,000 MTPA packaging-film capacity verified; Bajaj distributor channel verified; TVS current catalogue but FY26 dispatch UNKNOWN; IOC-NNPC historical channel only. Exact HS8 attribution UNKNOWN; Nigeria FULL_PASS=NO.
- Close repetitive generic Nigeria issuer searches for this pass. Reopen only on new official raw DGCIS extract or new issuer filing with FY26 Nigeria sales/dispatch/shipment data.
- Provisional next selection in the separate 40/25/20/10/5 trade-to-issuer lane: **Tanzania (TZA)**. Existing C415 four-file pair PASS and product analysis are already recorded; skip all pair QA. Execute only a bounded public official petroleum exporter/issuer evidence check. This provisional selection is not a normalized score or production rank and does not change upstream 63-country BOP/FX queue order.
- ₹0; free official sources; fixed 63-country denominator and V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C449 — China current raw trade and issuer bridge (2026-12-05)
- China is Tier-0 in the India Trade Exposure overlay and fixed-63 cohort. Current Library raw files re-read; Import pair PASS 7,912/7,912; Export pair PASS 5,104/5,104. This supersedes C373 pair counts only for the current four raw Library files; C373 historical record preserved and discrepancy cause UNKNOWN.
- FY25-26 workbook values: imports USD131.620bn; exports USD19.471bn; combined USD151.091bn. Product leaders and current hashes are recorded in C449 and the updated fixed-63 inventory.
- Waaree China PV-cell/component sourcing, Mangal Electrical China raw-material/CRGO exposure, and Apex China shrimp-market channel verified at company-country/product-channel level. Exact HS8 shipment allocation UNKNOWN; provenance/vintage UNKNOWN; no normalized score, rank or stock signal.
- Report: docs/GCR_CONTINUATION449_RESEARCH_VERIFICATION82_PART1_CHINA_VALUE_RECONCILIATION_AND_ISSUER_MATERIALITY_20261205.md; commit d2899831c2f6557ffbdebfaf85a019ea3bdd5963.
- Next candidate within fixed cohort: Saudi Arabia (SAU), Tier-0. First inspect existing combined workbooks, current Library folder, and old reports; skip accepted BOP/FX routes and all PASS tasks. Do not include non-cohort USA/UAE/Russia/Iraq in fixed-63 denominator.
- ₹0; official/free sources; all V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C450 — Saudi Arabia product/issuer bridge (2026-12-05)
- Reused C374 Saudi pair-QA PASS: Import 1,067/1,067; Export 5,808/5,808. No pair rerun. Strict HS8 remains partial; provenance/vintage UNKNOWN.
- FY25-26 values: imports USD30.790bn, exports USD10.281bn, combined USD41.071bn. Product and issuer channels: IOC–Saudi Aramco crude/LPG term contracts; Coromandel–Ma'aden DAP; SUNLITE copper scrap sourcing; LT Foods Saudi Basmati sales; Maruti Saudi passenger-vehicle exports. Exact issuer-HS8 allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION450_RESEARCH_VERIFICATION82_PART1_SAUDI_ARABIA_PRODUCT_ISSUER_MATERIALITY_20261205.md; commit 0aa2db0e53317ee13ca34c8882c79c63e428394e.
- Next fixed-63 country candidate: Indonesia (IDN), Tier-1. Reuse C373 exception audit; do not rerun pair QA. Proceed with value-side product materiality and bounded listed-issuer bridge only; preserve quantity-only and source-label exceptions.
- ₹0; official/free sources; fixed cohort and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C451 — Indonesia provisional value and issuer screen (2026-12-05)
- C373 pair exceptions reused, not rerun. Current Library Value rows Import 2,381 / Export 4,434 conflict with C373's prior Value rows 876 / 831; discrepancy cause UNKNOWN. Keep pair exception gate open; no pair PASS.
- Provisional Value totals imports USD20.292bn, exports USD4.491bn. Product leaders include steam coal, crude palm oil, stainless semi-finished products; exports include frozen bovine meat, groundnuts and diesel. Current Value-only strict HS8 2,310/2,381 Import and 4,339/4,434 Export.
- Issuer channels: Tata Power and Adani Enterprises Indonesian coal; AWL crude palm oil source Indonesia; TVS Motor Indonesian manufacturing. Exact bilateral issuer-HS8 allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION451_RESEARCH_VERIFICATION82_PART1_INDONESIA_VALUE_SCREEN_AND_ISSUER_MATERIALITY_20261205.md; commit 3c2c879ac87304cd4e71bb22daf25a8055ba89ab.
- Next candidate: South Africa (ZAF) for value-side product materiality and listed-issuer bridge; reuse C374 paired-workbook evidence and skip accepted BOP/FX routes.
- ₹0; official/free sources; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C452 — South Africa product and issuer bridge (2026-12-05)
- Reused C374 combined-workbook Pair-QA PASS: Import 1,216/1,216; Export 5,335/5,335. No pair rerun. Strict HS8 remains partial; provenance/vintage UNKNOWN.
- FY25-26 values: imports USD8.560bn, exports USD7.008bn, combined USD15.569bn. Main imports gold, steam coal, diamonds, dissolving pulp and manganese ore; main exports passenger cars, diesel, gasoline and medicines.
- Issuer channels: Adani Enterprises South Africa coal sourcing; Maruti South Africa vehicle exports; MOIL manganese price/import-parity transmission. Exact issuer-HS8 allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION452_RESEARCH_VERIFICATION82_PART1_SOUTH_AFRICA_PRODUCT_ISSUER_MATERIALITY_20261205.md; commit eea529001040f9e900c860366c13a9d0813b1d10.
- Next fixed-63 candidate: Thailand (THA), reuse C373 exception audit; do not rerun pair QA; conduct value-side product materiality and bounded issuer bridge, keeping all existing exceptions.
- ₹0; official/free sources; fixed cohort and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C453 — Thailand value screen and issuer bridge (2026-12-05)
- C327 Thailand macro/policy trade-to-equity audit reused; no duplicate. C373 pair exceptions reused, not rerun: 361 Import quantity-only and 322 Export quantity-only; blank descriptions 5/4. Current Value row counts 3,833/5,509 conflict with C373 matched/value-side counts; reason UNKNOWN; no pair PASS.
- Current Value totals USD16.427bn imports and USD5.059bn exports, combined USD21.485bn; aggregate aligns rounded PIB USD21.49bn and IBEF USD21.47bn. Product leaders include CPO, platinum-group products, cut diamonds, engines, squid and capsicum.
- Issuer channels: KIRLOSBROS Thailand pump assembly/orderbook; SHYAM spices market; TVSMOTOR local market; BAJAJ-AUTO Thailand engineering centre. Exact HS8 shipment allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION453_RESEARCH_VERIFICATION82_PART1_THAILAND_VALUE_SCREEN_AND_ISSUER_BRIDGE_20261205.md; commit 9530ee4a0d36eb49f5a3863386ab269c124e4085.
- Next: Vietnam (VNM) after preflight; reuse existing pair/issuer reports; do not repeat PASS work.
- ₹0; official/free sources; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C454 — Vietnam value screen and issuer competition bridge (2026-12-05)
- C373 pair exceptions reused; no pair QA rerun: Import 321 quantity-only, Export 326 quantity-only; blank descriptions 6/8 and one blank Import unit. Current Value rows 3,055/4,788 differ from C373 matched/value-side counts; cause UNKNOWN; no pair PASS.
- Current Library Value totals imports USD11.614bn and exports USD6.666bn; official DGCIS Apr-Dec 2025 provisional totals imports USD8.59610bn/exports USD4.76038bn provide directional nine-month check only.
- Import leaders telecom parts, cameras, copper tubes, OLED, PV modules; export leaders bovine meat, Vannamei shrimp, aluminium ingots. Issuer/sector channels: APEX Vietnam shrimp tariff competition; SCODATUBES Vietnam welded-pipe import competition; solar PV Vietnam source share. Exact HS8 company allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION454_RESEARCH_VERIFICATION82_PART1_VIETNAM_VALUE_SCREEN_AND_ISSUER_COMPETITION_BRIDGE_20261205.md; commit 5572c08972c6b24ef1711236dae7a517567bc5e9.
- Next: select next unfinished fixed-63 country only after live inventory/priority/duplicate preflight; skip PASS work.
- ₹0; official/free sources; fixed cohort and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C455 — Bangladesh HS8 and issuer bridge (2026-12-05)
- Current raw Import pair PASS 1,077/1,077; Export pair PASS 5,804/5,804; zero unmatched/duplicates/description/country mismatches. Strict HS8 partial; raw hashes and exceptions in C455.
- FY25-26 values imports USD1.780bn, exports USD10.587bn, total USD12.368bn. Exports led by electricity, diesel, parboiled rice, cotton yarn/raw cotton and motorcycle parts; imports by cotton garments, areca nuts, cotton rags, footwear and jute.
- Issuer channels: NTPC/NVVN cross-border power supply; BPCL subsidiary NRL HSD via IBFPL; Marico Bangladesh FY26 revenue ₹1,470cr; Dabur Bangladesh subsidiary. Exact issuer-HS8 value allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION455_RESEARCH_VERIFICATION82_PART1_BANGLADESH_HS8_AND_ISSUER_BRIDGE_20261205.md; commit b298fab4d9e5b3d4d5c207307b32e3757b51d4eb.
- Next country selection only after fresh inventory/priority/duplicate preflight; skip Nepal C343 and all accepted PASS work.
- ₹0; official/free sources; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 82 — Part 1 / C456 — Malaysia product-value and issuer bridge (2026-12-05)
- Reused C375 exact pair-QA PASS: Import 3,224/3,224, Export 5,475/5,475; strict HS8 partial (24/283 non8); no pair rerun. Current Value raw hashes captured in C456.
- FY25-26 values: imports USD14.174bn; exports USD6.826bn; combined USD21.000bn; matches C326/IBEF rounded Indian FY series. Import leaders crude palm oil USD2.948bn, crude petroleum USD578m, digital IC USD515m, processing units USD388m, safety glass USD333m. Export leaders frozen bovine meat raw 7-digit 2023000 USD632m, turbojets USD444m, distillate oil USD363m, diesel USD315m, ATF USD247m.
- AWL FY24-25 annual report directly names Malaysia/Indonesia as crude palm-oil sources and says >70% palm oil is sourced from Wilmar International. AWL Malaysia-only share and exact HS8 value UNKNOWN. Other issuer-HS8 allocations UNKNOWN.
- Report: docs/GCR_CONTINUATION456_RESEARCH_VERIFICATION82_PART1_MALAYSIA_VALUE_SCREEN_AND_ISSUER_MATERIALITY_20261205.md; commit 9032ade4011dbd3ad262233caae8ff3eee86a3f0.
- Do not repeat MYS C375 pair QA, C326 trade overlay or C299 BOP/FX/IMF. MYS BOP vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. ₹0; fixed 63 and V11.3 invariants unchanged.


## Continuation 457 — CHL Chile copper issuer financial-materiality reopen (2026-12-05)
- Reopened the Chile issuer-materiality gate only because new official AEL Q2/H1 FY27 results now quantify Copper segment operations. Existing C425 current raw four-file Pair-QA and Codelco→KCL supply relationship are reused; no repeat pair QA.
- AEL official Q2 FY27 Copper revenue ₹14,843cr / EBITDA ₹1,283cr; H1 FY27 Copper EBITDA ₹2,033cr versus AEL consolidated H1 EBITDA ₹11,958cr (~17.0%). Q2 copper sales 80.6KT; utilisation 64%. This proves parent Copper segment operating/financial materiality, not Chile-specific procurement or earnings.
- Chile→Codelco→KCL→ADANIENT remains a verified direct supply-chain channel. KCL/Codelco exploration MoUs remain non-binding; Chile-origin feedstock tonnes/value/share, national HS8 customs allocation, Chile-specific segment revenue/EBITDA and DGCIS/TIA receipt/vintage remain UNKNOWN.
- C457 report: docs/GCR_CONTINUATION457_RESEARCH_VERIFICATION83_PART1_CHILE_COPPER_ISSUER_FINANCIAL_MATERIALITY_20261205.md (commit 1d3324eb0c2a2afddef58d04f1fc2daadff359bc; blob b4a24443516a271c467d03be345ed924def5ff9f).
- Do not repeat C335/C425 trade or pair-QA work, CHL BOP/BCCh/IMF routes, or Codelco exploration MoU discovery. Reopen only on official KCL/AEL/Codelco source-specific procurement volume/value/term/origin-share evidence or TIA receipt/mapping-vintage evidence. No GCR score/rank or stock signal.


## Continuation 458 — CHL bounded procurement-coverage update (2026-12-05)
- C458 extends the already-open C457 Chile issuer-materiality task only; it does not change the upstream fixed-63 country order. PER remains active highest-priority upstream blocker.
- Codelco official 21-Nov-2025 release confirms earlier 2025 agreement to supply copper concentrates for KCL/Mundra; no public tonnes/value/term/price/delivery schedule or Chile-origin share disclosed.
- ET 06-Nov-2026 report quoting AEL head of finance after the 28-Oct results call: KCL concentrate procurement approximately 50–60% long-term plus another 20% short-term contracted (~70–80% overall reported cover). This is management-call reporting, not independently reviewed transcript, and is not Codelco/Chile-specific. NSE filed investor-call audio submission exists; no audio transcription completed.
- Kaburkaala 11-Nov-2026 MoU is exploration only; not producing asset or guaranteed offtake. H1 FY27 Copper business EBITDA ₹2,033cr and sales 145.3KT retained from official AEL results; no Chile-specific attribution.
- C458 report docs/GCR_CONTINUATION458_RESEARCH_VERIFICATION83_PART2_CHILE_COPPER_PROCUREMENT_COVER_AND_KCL_EXPOSURE_20261205.md (commit 87730267c96b6e14dc8b7afb674346fea470505c). Reuse C425/C457; do not rerun Chile pair QA, BOP routes or old trade overlay. Reopen attribution only on official source-wise procurement/tonnes/value/term/origin-share disclosure. No score/rank/stock signal.


## Continuation 459 — PER standardized country-product/issuer bridge + first copper cluster (2026-12-06)
- PER remains active highest-priority queue task. Reused accepted FY25-26 source value/quantity sequence QA and existing C363/C434/C435/C437/C438 work; no duplicate QA or classification re-run.
- FY25-26 Library India-side totals Import USD8,870.465m / Export USD1,149.132m; import basket gold HS71081290 USD7,920.946m (89.30%), copper HS26030000 USD720.593m (8.12%). Export basket led by passenger cars, motorcycles, cotton yarn, three-wheelers, coir pith and medicines.
- Hindalco official DD report (Aug2024-Sep2025) lists Peru among copper sourcing countries; country-specific tonnes/value/supplier and issuer financial share are not disclosed. Adani/KCL Peru sourcing only press-reported as planned/early-stage; no actual Peru-specific shipment/contract allocation verified. Gold jeweller names sector watch only.
- CY2025 HS6 WITS India copper-import cluster: Chile USD1,749.085m; Australia USD928.547m; Peru USD668.599m; Indonesia USD399.085m; Canada USD242.925m; Tanzania USD228.656m; Mexico USD227.827m; PNG USD198.340m; Brazil USD189.228m; DRC USD152.102m; Philippines USD110.054m; Panama USD90.568m. Descriptive common product cluster only, not full 63-country score.
- PER source vintage/TIA receipt and FY26-27 exception rows remain blocked; parent PER BLOCKED/NOT_ACCEPTED. Fixed-63 row updated from stale PATH_CHECKED to FILES_FOUND_PAIRING_PASS_MATERIALITY_PARTIAL_PROVENANCE_OPEN.
- C459 report docs/GCR_CONTINUATION459_RESEARCH_VERIFICATION83_PART3_PERU_STANDARDIZED_COUNTRY_PRODUCT_ISSUER_BRIDGE_AND_COPPER_CLUSTER_20261206.md (commit b2c316e82e4045b78fde3e7ada9663ced1c3c07f). Do not claim 63-country matrix complete; no composite, rank, market panel or stock signal. ₹0; fixed 63 and production invariants unchanged.

## Continuation 460 — PER official mapping-vintage and provenance gate (2026-12-06)
- PER remains active highest-priority task. C363 annual pair QA and C459 product/issuer work reused; no repeat.
- Official TIA FY25-26 mapping hyperlink resolves to `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`, matching Library workbook filename/hash; filename/vintage reference PASS, binary hash equivalence UNKNOWN (official server download not retrievable in JS application session).
- TIA current live data use 2026-27 mapping; keep separate. Public TIA allows FY25-26, PERU, Import/Export, HS8, Value/Volume and CSV/XLSX; no historic receipt/filter/timezone metadata found in Library. TIA disclaimer: visual analytics not primary raw source, underlying raw redistribution prohibited, data provisional, exports FOB/imports CIF.
- Embassy of India Lima official page confirms rounded FY25-26 bilateral total USD10.02bn, exports USD1.15bn, imports USD8.87bn; Library annual values reconcile at rounded precision.
- Monthly DGCIS_DATA (1).csv contains Apr-Feb 11 months; March absent; C338 had already logged missing March export series. Monthly full-year remains PARTIAL.
- Parent PER remains BLOCKED/NOT_ACCEPTED; next exact task is user-side TIA extraction receipt/original download metadata and missing March/monthly Import legs. Do not infer, pay, contact or bypass CAPTCHA.
- C460 report `docs/GCR_CONTINUATION460_RESEARCH_VERIFICATION83_PART4_PERU_OFFICIAL_MAPPING_VINTAGE_AND_PROVENANCE_GATE_20261206.md` commit `f8991c1ba1e3a80a8ca6c73c6f704986caab6f3a`. Fixed-63 and V11.3 invariants unchanged; no score/rank/signal.

## Research Verification 83 — Part 4 / GCR Continuation 461 — Peru HS8 exception materiality and official tariff triage (2026-12-06)
- Mandatory preflight re-read Master Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, C460 report and Peru Library V3/mapping workbooks. Reused accepted C363 Import 154/154 and Export 2,646/2,646 Value–Quantity sequence QA; no rerun.
- Inspected actual V3 exception tabs. Import: 17 generic OTHER/OTHERS description rows USD3,382,223 and one unit mismatch HS90319000 USD72; total flagged USD3,382,295 (0.0381% of annual imports). Export: 262 description rows USD62,052,843 (248 generic OTHER/OTHERS = USD61,335,624; 14 non-generic = USD717,219), 28 unit mismatches USD7,816,669, one unresolved original 7-digit code 3049900 USD303,465, one missing mapping unit HS90278930 USD563; total flagged USD70,173,540 (6.1067% of annual exports). These are exception exposures, not extra trade.
- Official DGFT schedules independently confirm 3 source-description conflicts: 29309014 source herbicide label vs official L-cystine (USD12); 38089349 source tropical-wood label vs official plant-growth-regulator category (USD1,747); 95030010 source “DOLLS OF WOOD” vs official “Electronic” (USD8,741). Total USD10,500. Original source descriptions retained; no corrections. Remaining 11 non-generic export description mismatches remain REVIEW_REQUIRED; generic OTHER/OTHERS labels remain a separate limitation, not false PASS.
- Unit conflicts remain unresolved; largest is 73082011 towers source KGS vs mapping NOS, USD5,400,719. No unit conversion or replacement. Unresolved 7-digit code not padded; missing mapping unit not imputed.
- Annual pair QA remains PASS; mapping QA remains PARTIAL. Peru parent remains BLOCKED/NOT_ACCEPTED pending source-description/unit/7-digit exceptions, TIA receipt/vintage, missing March and monthly import legs, and issuer materiality. No rank/score/stock signal or 63-country completion claim.
- C461 report `docs/GCR_CONTINUATION461_RESEARCH_VERIFICATION83_PART4_PERU_HS8_MAPPING_EXCEPTION_MATERIALITY_AND_OFFICIAL_TARIFF_TRIAGE_20261206.md`; commit `7f2bfc26b438b069ed8e2578c175058d6b7ea495`. Official references: DGFT Trade Notice 04, Appendix 4RE (2025), Appendix 4R and Trade Notice 11; TIA public extraction. ₹0; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.

## Research Verification 83 — Part 4 / GCR Continuation 462 — Peru remaining non-generic description tariff review (2026-12-06)
- Reused C363 annual pair QA and C461 exception audit; no PASS rerun. Reviewed all 11 remaining non-generic export description mismatches against official DGFT tariff schedules.
- Three additional confirmed source-description conflicts: HS62045919 source “other fibres” vs official silk-other (USD2,770); HS62149049 source “other textile fibres” vs official cotton scarves-other (USD33,667); HS29336960 source jewellery wording vs Chapter 29 chemical tariff line / Supplementary Note 16 (USD74,368). Combined USD110,805. Together with C461's 29309014, 38089349 and 95030010, six confirmed conflicts total USD121,305. Preserve all original source descriptions; no recoding.
- Seven of the 11 reviewed rows are official-description compatible or generic-compatible (95030020 broad non-electronic toys; 63042000 bed nets; 52085230 shirting; 52085190 generic other; 73082019 OCR O/0 variant; 84439951 cartridges/toners; 72104990 zinc-coated other). HS62043999 USD1,276 remains REVIEW_REQUIRED. Do not convert generic labels to false PASS.
- Peru annual pair QA PASS reused; mapping remains PARTIAL and parent PER remains BLOCKED/NOT_ACCEPTED due six confirmed source-description conflicts, one review row, generic source labels, unit mismatches, unresolved 7-digit code, missing mapping unit, monthly/provenance gaps and issuer attribution. No score/rank/signal or matrix completion claim.
- C462 report `docs/GCR_CONTINUATION462_RESEARCH_VERIFICATION83_PART4_PERU_REMAINING_NON_GENERIC_DESCRIPTION_TARIFF_REVIEW_20261206.md`; commit `79f487b9e2af1a18a41125d510173276e6a124d7`. Official DGFT Notification_ITCHS, Notification 09, Trade Notice 11 and Annexure 39 used. ₹0; fixed 63 and V11.3 invariants unchanged.



## Research Verification 84 — Part 1 / GCR Continuation 463 — Peru immutable description exception register (2026-12-06)
- Preflight: re-read current Master Ledger, GCR priority queue, C461/C462 reports and Library Peru V3 workbook. Reused accepted C363 annual Value–Quantity sequence QA (Import 154/154; Export 2,646/2,646); no pair QA rerun.
- Materialized source workbook SHA-256: `c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d`. Built row-level immutable register with original source code/description/unit, mapping description/unit, row number, row SHA-256, USD value, tariff reference, disposition; source rows not modified.
- Six confirmed source-description conflicts preserved: HS62045919 USD2,770; HS62149049 USD33,667; HS29336960 USD74,368; HS95030010 USD8,741; HS29309014 USD12; HS38089349 USD1,747. Combined USD121,305.
- HS62043999 USD1,276 remains REVIEW_REQUIRED. V3 workbook says `JACKETS OF ALL OTHR FIBRES-OTHER`; C462's cited tariff wording describes “other” under dresses. The source text describes fibre material rather than an identified garment; no garment/composition evidence resolves the discrepancy. Do not recode.
- Register CSV: `data/research/peru/PERU_FY2025-26_IMMUTABLE_DESCRIPTION_EXCEPTION_REGISTER_C463_20261206.csv`; CSV commit `f99153793977b9f00d929cfb6b30bdc3435ef6c4`; local attachment SHA-256 `a1430dc8f1698047d57f14a2eaf27eb4574efa465e95fb04c9026a46623c16ad`.
- C463 report: `docs/GCR_CONTINUATION463_RESEARCH_VERIFICATION84_PART1_PERU_IMMUTABLE_EXCEPTION_REGISTER_20261206.md`; commit `004b5013acefb61153ca21ebf3abdee6833c6978`.
- Bounded task status: immutable register CREATION PASS. Peru mapping remains PARTIAL; parent PER BLOCKED/NOT_ACCEPTED. No pair QA, source mapping, country score, ranking or stock signal was promoted.
- Next exact work: resolve 28 Export + 1 Import unit mismatches only with official evidence; recover March-2026 Export and monthly Import Value–Quantity pairs with original TIA/DGCIS extraction receipts; verify extraction timestamp and mapping vintage; then validate issuer↔HS8 links. No synthetic data, guessed unit conversion, source edits, or country switch.
- ₹0; free official sources only; fixed 63 and all V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL; no PR merge or production integration.


## Research Verification 84 — Part 1 / GCR Continuation 464 — Peru unit mismatch triage (2026-12-06)
- Reused V3 workbook exception tabs and source SHA-256 `c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d`; no pair QA rerun.
- Offline triage confirms 28 Export UNIT_MISMATCH rows / USD7,816,669 and 1 Import UNIT_MISMATCH row / USD72; combined USD7,816,741. HS73082011 is the largest exposure: source KGS vs mapping NOS, USD5,400,719. No unit adjudication, conversion or substitution has been made.
- Separate from the 29 unit mismatches: Export original code 3049900 USD303,465 remains unresolved 7-digit; HS90278930 USD563 remains mapping-unit-missing. Neither is included in the 29-row count.
- Triage CSV SHA-256: `bf74873354615a85f054a674f682d8a9a09e58f0b9a307ce8a61b5024ae1df31`. C464 report `docs/GCR_CONTINUATION464_RESEARCH_VERIFICATION84_PART1_PERU_UNIT_MISMATCH_TRIAGE_20261206.md`, commit `e9cbac4753f88ee461a398907c3968e235e6b46b`.
- Bounded status: mismatch inventory/triage PASS; official unit adjudication UNKNOWN / NOT_DONE. Parent PER remains BLOCKED / NOT_ACCEPTED.
- Next: retrieve official FY25-26 DGCIS source unit metadata and matching QE/PC mapping vintage with raw URL/hash; resolve highest-value mismatches first. Keep KG/KGS label semantics separate from KGS/NOS differences. No conversion, no source mutation.
- ₹0; official/free sources only; fixed 63 and all V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL; no PR merge or production integration.


## Research Verification 84 — Part 1 / GCR Continuation 465 — Peru March 2026 and monthly trade source route (2026-12-06)
- Official TRADESTAT MEIDB confirms monthly data Jan-2018..Sep-2026; Revised Final through Mar-2026 and Final through Sep-2026; page last updated 18-Nov-2026. Country-wise export/import and all-commodities routes identified.
- TRADESTAT commodity pages warn ITC-HS codes may be dropped/reallocated and units may change from Apr-2026; keep FY2025-26 and FY2026-27 mapping/unit vintages separate.
- TIA FAQ/manual confirms Data Extraction supports financial year, month, country, Export/Import/Both, HS8, Value/Volume and requires CAPTCHA before final CSV/XLSX download. No CAPTCHA bypass, reverse engineering or scraping. TIA metadata states monthly data are obtained from DGCIS; no raw Peru export has yet been captured.
- Status: March-2026 route DISCOVERED; monthly Import Value–Quantity raw data NOT YET CAPTURED; receipt/timestamp/mapping vintage NOT VERIFIED. No March values or row counts invented. Peru remains BLOCKED/NOT_ACCEPTED.
- C465 report: `docs/GCR_CONTINUATION465_RESEARCH_VERIFICATION84_PART1_PERU_MARCH_AND_MONTHLY_TRADE_SOURCE_ROUTE_20261206.md`; commit `ed2c69f1c914d1d152f7cc31f84968b51f6e4d91`.
- Next: use ordinary official TradeStat/TIA UI for FY2025-26 Peru, separate Export/Import and Value/Volume extracts; retain filter summary, receipt, timezone, file bytes, row counts, schema, unit, mapping vintage and SHA-256. No external contact or CAPTCHA bypass.
- ₹0; official/free sources only; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL; no PR merge or production integration.


## Research Verification 84 — Part 2 / C466 — Peru HS73082011 unit evidence update (2026-12-07)
- Highest-value mismatch audited: HS73082011, Peru Export, USD5,400,719. Raw DGCIS-derived Library quantity row reports 2,434 KGS; raw workbook SHA-256 `22eb0bbbc5e36a6f7bdfc8eb16caef55774ee8d5ca36c185dcb5f48f07be7661`.
- FY25-26 DGCIS QE-PC mapping workbook records NOS for HS73082011 in both IMPORT and EXPORT sheets; mapping workbook SHA-256 `0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8`. Official TIA page links the matching file, but server binary equivalence remains UNKNOWN.
- DGFT 2025 Appendix 4RE/4R lists unit `u`; no undocumented equivalence between `u` and NOS assumed. Old 2007 kg schedule is historical only.
- Decision: official mapping-side unit evidence found; raw KGS source row conflicts with FY25-26 mapping. Cause and correction unresolved; no conversion, overwrite or source edit. Keep row in immutable exception register.
- C466 report: `docs/GCR_CONTINUATION466_RESEARCH_VERIFICATION84_PART2_PERU_HS73082011_OFFICIAL_UNIT_ADJUDICATION_20261207.md`; commit `eabc479729cc44873bff9a6d4f1ca4d40f006ae2`.
- Updated bounded next actions: (1) find official FY25-26 raw-source schema/metadata explanation for HS73082011 KGS vs NOS; (2) proceed to next-highest-value mismatch one code at a time; (3) recover March-2026 Peru Export and missing monthly Import Value–Quantity pairs via ordinary TIA/TradeStat UI with receipt, timestamp/timezone, filters, schema, unit, vintage and raw hashes; (4) later validate issuer-HS8 linkage. No country switch, no duplicate PASS work.
- Status: mapping evidence PASS (Library copy); official download byte equivalence UNKNOWN; source-record conflict CONFIRMED / UNRESOLVED; Peru parent BLOCKED / NOT_ACCEPTED. ₹0; official/free sources; no synthetic data; fixed 63 and V11.3 invariants unchanged.


## C466 artifact integrity addendum (2026-12-07)
- Report content SHA-256: `0d736775b0e4bbc5bbfcd2ad6417ab037f3318dcd56ac237076076c63dfc8712` (local UTF-8 Markdown snapshot); GitHub report blob SHA-1: `dd0100e52e3ed54ea6f5dac0319b8406715ff8af`.
- C466 report commit: `eabc479729cc44873bff9a6d4f1ca4d40f006ae2`; Master Ledger update commit: `cc872c1b83ab6b899a75d6079cfd5b590b751dcd`; GCR Priority Queue update commit: `f743f128f0918e7f48d40b4c1fc7971a11c8dee7`.
- No prior PASS artifact, run ID, commit SHA or SHA-256 was changed.

## Research Verification 84 — Part 3 / GCR Continuation 467 — Indonesia C373 historical snapshot and current file identity audit (2026-12-07)
- User instruction: pause Peru; no Peru source, file or task was accessed/modified in C467.
- Preflight: re-read current Master Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, Master Historical Audit 1–84, Library Mother Archive 1–81, C373 and C451. Reused C373; no pair QA rerun.
- C373 baseline retained: IDN Import Value/Quantity 876/997 with 121 quantity-only; Export 831/997 with 166 quantity-only and export country-label variant. C373 report blob SHA 0c0b9adff7994b76b68d7eb7544c24178de169df; exception register blob SHA 71a9471d306cb15274f2612ff74d5a2374ac48bf. Neither records historical four-file raw SHA-256.
- Current Library /INDONESIA exposes one current copy of each of the four files. Current workbook rows (header excluded): Import Value 2,381; Import Quantity 2,381; Export Value 4,434; Export Quantity 4,434. This establishes current row-count parity only; no current Value/Quantity key join or pair QA was run.
- Current raw hashes: Import Value d2a193f83635b6635a661b2c0a4febb63f7841690675985e99f063a81c1d9a78; Import Quantity 3d9c24ff7e0913784f48b9b60500f145b446b0ba8220a9d43f7d1d09ae939bcd; Export Value 8b6dda8e711dd0df2651dfa5e9951bd0bfb05d08abde78a406a9bc9fdaeb8033; Export Quantity 28e86449953491a5fb538cfa65c28431579d917879191baac9eb55740055b1c7. File sizes: 379,022; 229,424; 696,617; 415,617 bytes respectively.
- Library listing metadata dates the four current files to 2026-12-01 04:37 UTC; no previous version ID/current-version history surfaced. Exact C373 raw workbook bytes were not found in bounded Library/GitHub search. Therefore the historical-to-current version change and cause remain UNKNOWN / NOT_RESOLVED. A different snapshot/extraction version is a plausible explanation, not a proven cause.
- Do not erase C373 121/166 exceptions or infer current pair PASS from equal row counts. Historical C373 pair status remains FAIL/PARTIAL; current pair status NOT_RETESTED / NOT_CERTIFIED; provenance/receipt/timestamp/mapping vintage remain UNKNOWN.
- C467 report docs/GCR_CONTINUATION467_RESEARCH_VERIFICATION84_PART3_INDONESIA_C373_HISTORICAL_SNAPSHOT_AND_CURRENT_FILE_IDENTITY_AUDIT_20261207.md; report commit 199115181b130498d226238f28f00a780d1365cd.
- Fixed-63 inventory IDN row updated to preserve old C373 exception counts and add current four-file row counts/hashes; inventory commit 8753acda2b16d9b5707ae936d65e9ab6dfef2649.
- Next: if C373 exact raw bytes/hash manifest or official TIA/DGCIS receipt becomes available, compare versions before any new pair QA. Otherwise preserve C373/current snapshots separately and proceed to the next highest-priority non-Peru unfinished fixed-63 task after fresh preflight.
- ₹0; free official/public sources only; no synthetic rows, inferred correction, country switch, pair QA rerun, score/rank/stock signal or production change; fixed 63 and all V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.

## Research Verification 84 — Part 3 / GCR Continuation 468 — Indonesia current snapshot exact Value–Quantity QA (2026-12-07)
- C468 is a new current-snapshot audit justified by the hash-identified four-file snapshot captured in C467; it is not a rerun of C373. Peru remains paused and was not accessed.
- Current snapshot exact literal HS Code joins: Import 2,381/2,381 PASS; Export 4,434/4,434 PASS. Zero unmatched codes, duplicate keyed rows, shared-code description mismatches, blank HS codes, blank descriptions or country-label mismatches.
- One blank Import Quantity Unit Name remains REVIEW; Export Quantity blank units 0. Strict numeric HS8: Import 2,310/2,381 (71 non8); Export 4,339/4,434 (95 non8). No padding, truncation, fuzzy match, parent substitution, source mutation or unit conversion.
- Raw SHA-256 manifest: Import Value d2a193f83635b6635a661b2c0a4febb63f7841690675985e99f063a81c1d9a78; Import Quantity 3d9c24ff7e0913784f48b9b60500f145b446b0ba8220a9d43f7d1d09ae939bcd; Export Value 8b6dda8e711dd0df2651dfa5e9951bd0bfb05d08abde78a406a9bc9fdaeb8033; Export Quantity 28e86449953491a5fb538cfa65c28431579d917879191baac9eb55740055b1c7.
- C373 historical snapshot remains separate: Import 876/997 with 121 quantity-only; Export 831/997 with 166 quantity-only and country-label variant. Historical raw hashes/bytes not recovered; root cause of historical/current snapshot change UNKNOWN. Do not retroactively promote C373 to PASS or erase its exceptions.
- Current Indonesia pair gate: PASS for this hash-identified current snapshot only; strict HS8 PARTIAL; provenance/receipt/extraction timestamp/effective FY25-26 mapping vintage UNKNOWN; Indonesia FULL_PASS and GCR score/rank NOT_AUTHORIZED.
- C468 report docs/GCR_CONTINUATION468_RESEARCH_VERIFICATION84_PART3_INDONESIA_CURRENT_SNAPSHOT_EXACT_PAIR_QA_20261207.md; report commit 8e4bff9a86b1349227e153638fcf13e6fec2cbfc. C467 report commit 199115181b130498d226238f28f00a780d1365cd.
- Fixed-63 IDN row updated to distinguish C468 current pair PASS from C373 historical FAIL/PARTIAL; inventory commit 249938bb6c5a7c73e7eb95e6ba23f4511cd74c22.
- Next: preserve both snapshots separately; no pair QA rerun unless raw bytes/source version changes. Select next highest-priority non-Peru unfinished task after fresh preflight. ₹0; free official sources; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.

## C469 handoff — Peru paused; China Q2-2026 sign crosswalk closed (2026-12-07)
- User explicitly paused Peru. Do not access or resume Peru until instructed.
- CHN is Tier 0 in the India Trade Exposure overlay and an eligible member of the immutable 63-country cohort. C469 used the already archived IMF rows and SAFE Q2 release; no IMF re-query, cohort rebuild or repeated SAFE XLSX endpoint attempt.
- SAFE SDDS methodology §2.4.3 confirms the BPM5 financial-account sign convention used by China despite its BPM6 framework. CHN asset sign crosswalk now PASS; both asset/liability comparisons pass at SAFE rounded USD100m publication precision (residuals USD5.540896m / USD13.399286m, bound ±USD50m).
- Same-vintage remains PENDING; detailed SAFE XLSX bytes/hash/unrounded rows NOT_CAPTURED; CHN FULL_PASS=NO; aggregate NOT_AUTHORIZED. Keep CHN open only for new official raw workbook/version or observation-specific revision evidence. Do not retry the same failed XLSX endpoint.
- C469 report: `docs/GCR_CONTINUATION469_RESEARCH_VERIFICATION84_PART4_CHINA_SAFE_BPM5_BPM6_ASSET_SIGN_CROSSWALK_20261207.md`; commit `5029339ca88c221e8caa1c0e9c2c0f37eb2b9897`; blob `e400a6a6ac68501d570de69c83b894486247d6c1`.
- ₹0; fixed 63 and all production invariants unchanged; UNKNOWN neither PASS nor FAIL; no workflow dispatch, PR merge or production integration.


## Research Verification 85 — Part 1 / GCR Continuation 470 (2026-12-08)
- C470 re-read the current Master Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 cohort, current national matrix, India Trade Exposure Priority Overlay and C467/C468/C469 controlling reports. No IMF re-query, cohort rebuild, repeated pair QA, workflow dispatch or production change.
- SAFE Data and Statistics index lists the 29-Sep-2026 “time-series data of Balance of Payments of China” entry, but following it resolves to the same already-known XLSX locator. No distinct transfer route, raw bytes, workbook contents or hash captured. SAFE Q3-2026 preliminary release (13-Nov-2026) has Q3 and first-three-quarter totals, not a distinct revised Q2 portfolio A/L pair. SAFE SDDS metadata §4.1.1 gives general quarterly revision timing as next year's Q4 BOP; this is not observation-specific revision evidence.
- CHN sign crosswalk and rounded dual-leg comparisons remain PASS (residuals USD5.540896m / USD13.399286m within ±USD50m); same-vintage PENDING/UNKNOWN; detailed XLSX bytes/hash/unrounded rows NOT_CAPTURED; FULL_PASS NO; aggregate NOT_AUTHORIZED. Do not retry the same SAFE XLSX endpoint, re-query IMF, back-solve Q3 or substitute IIP stocks.
- Priority preflight: IDN is Tier 1/in-cohort but C193 closed the same-vintage route after no later IMF vintage was found; C186 BI Q2 revision remains mismatched to the 19-Nov IMF archive. C467/C468 trade snapshot work does not change the BOP gate. MYS is Tier 2; C299's general DOSM revision policy and Q2 net corroboration do not establish observation-specific vintage. Other reviewed countries retain their recorded limitations; out-of-cohort Tier 1 names stay outside the denominator.
- Bounded result: no new distinct official route found for checked IDN/MYS candidates; this is not a claim that all 63 routes are exhausted. Next-country selection remains OPEN pending a full remaining-cohort matrix/registry/queue route-history scan. No forced country selection.
- Report: docs/GCR_CONTINUATION470_RESEARCH_VERIFICATION85_PART1_CHINA_SAFE_REVISION_ROUTE_AND_NEXT_COUNTRY_PREFLIGHT_20261208.md; report commit 45dc23ffd36d3528f7db9cd38ae508a46e20d8dc; report blob dff8863f91913cd675a255852040b3cc86d1f5f8.
- ₹0; fixed 63 cohort and all production invariants unchanged; UNKNOWN neither PASS nor FAIL; no PR merge or production integration.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C497 (2026-12-08)
- This is a separate Tier-0 trade-exposure watchlist lane; UAE is outside the immutable fixed-63 Q2 cohort. It does not reorder or modify the upstream BOP/FX queue.
- C497 completed a bounded UAE HS27090010 trade-to-issuer bridge. Reused C492 pair QA, C485/C490 event-study work and C495 event-return dataset; no duplicate PASS work.
- India imports from UAE HS27090010 FY2025-26: USD15.11732008bn / 27.316298328bn KGS. HPCL Murban, IOC Murban/Upper Zakum/ADNOC, and BPCL Upper Zakum procurement-channel evidence exists, but no company-specific allocation of the national HS8 total.
- Existing 3-stock event-study means are heterogeneous across 11-Jun, 29-Jul and 13-Aug; descriptive only, not causal. TIA receipt remains NOT_CAPTURED; issuer-level UAE share/tonnage UNKNOWN.
- C497 report commit 82b2acaec6f3566d0d3583dcda718bff2ed74a45; structured bridge CSV commit 4e9361121dbfb0514475fa18b406521dfd224d72.
- Next: public issuer disclosure audit for UAE/Middle East sourcing share/volume, throughput, crude cost/inventory and product cracks; no country-total pro-rata allocation. Preserve fixed-63 and BOP/FX queue statuses.
- ₹0; no paid sources, synthetic data, external contact, production changes or frozen-invariant changes.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C498 (2026-12-08)
- C498 completed bounded issuer materiality disclosure audit after C497. HPCL FY26: throughput 26.04 MMT, GRM $8.79/bbl, 10 new grades/188 basket; no UAE annual share. IOC H1 FY27: Middle East 24%, Saudi and Dubai major, spot 87%; not UAE-specific. BPCL Q2 FY27: Abu Dhabi 17% of Q2 crude procurement; 10.41 MMT throughput; GRM $32.53/bbl pre-SAED / approx $14 post-SAED; crude inventory ~22 days.
- Do not convert BPCL 17% into tonnage; do not relabel IOC 24% Middle East as UAE; HPCL annual UAE share remains UNKNOWN. No issuer × C497 event-date exposure panel; no causal inference or return recalculation.
- C498 report commit b40efde576abdd03d2213ed5fe99700bb107b1a4; dataset commit 0def57d5cfd244503ab1372c632a8820f78c6f0c.
- Next dependencies: user-held UAE TIA extraction receipt/payload/timestamp/response manifest; new official issuer cargo/grade UAE volume disclosures; matched event-time evidence before any event linkage. No repeat of C497/C498 audits. Fixed-63 BOP queue unchanged.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C499 (2026-12-08)
- Bounded official-source reconciliation added new BPCL and IOC upstream UAE exposure evidence. BPCL subsidiary BPRL FY2025-26 Lower Zakum equity-oil entitlement 4.30m barrels (not proof of actual event-date lifting/import). BPRL FY2024-25 report separately records 2.77m barrels Das Blend equity oil accessed by BPCL Group refineries. IOC-linked Urja Bharat Pte Ltd (BPRL/IOCL subsidiaries 50:50) has Ruwais PCA equity-oil rights; production/lifted volume not disclosed.
- HPCL UAE issuer annual quantity remains UNKNOWN. No company-level allocation from national HS8 total.
- TIA UAE receipt not located in bounded Library search; direct candidate folders not found; recursive listing incomplete. Preserve NOT_LOCATED/NOT_CAPTURED rather than claiming absent globally.
- No event-date cargo match; C497 return panel unchanged and descriptive only. No causal estimate.
- C499 report commit 4418893dbb140ceb5ddcd01a2c5a2ee17bd4cdc5; dataset commit d32d0d8e48c0ad3db74507d9321f7427f51ee913.
- Next: TIA receipt/manifest and actual cargo lift/destination/date reconciliation; HPCL issuer-level quantity if public. Do not rerun C497/C498/C492/C485/C490/C495. UAE stays outside fixed-63 and does not reorder BOP/FX queue.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C500 (2026-12-09)
- C500 completed a bounded Library/source recheck of UAE TIA provenance and issuer cargo delivery. The UAE trade-data folder contains four FY2025-26 Import/Export Value/Quantity workbooks; a distinct TIA extraction receipt, original response manifest, exact filter payload, extraction timestamp/timezone and download receipt were not present in that inspected folder. TIA remains NOT_CAPTURED.
- BPRL official FY26 Lower Zakum equity-oil entitlement 4.30m barrels remains entitlement only, not actual BPCL cargo lifting/delivery. IOC's UAE Onshore Block 1 has two FY26 discoveries via UBPL and Ruwais development/pilot-production pathway; IOC-attributable production/cargo remains UNKNOWN. HPCL FY26 throughput 26.04 MMT is operational context only; UAE annual volume remains UNKNOWN.
- Existing C495 9-row event-return panel reused; no issuer×event-date cargo panel; causal attribution NOT_AUTHORIZED. No return recalculation or production signal.
- C500 report commit `3824878d3844bdd1c3724bdd87ed88a827697c4f`; dataset commit `cdb9ee8b9fde1444c5013a2b6760d31a25e9f04b`.
- Next: wait for original TIA receipt/manifest or issuer/cargo-level actual lifting/destination/date evidence; then match exposure to event timestamps. Do not repeat C497–C500 bounded checks without new evidence. UAE remains outside fixed-63 and does not reorder BOP/FX queue; ₹0; all production invariants unchanged.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C502 (2026-12-09)
- C502 completed a bounded IOC/Urja Bharat actual-production/lifting/UAE-to-India cargo reconciliation. Reused C499/C500 JV/PCA/discovery evidence; no repeat of ownership/discovery, UAE HS8 QA, C485/C490 event study or C495 event-return panel.
- New evidence: BPCL FY26 annual report says Ruwais FDP approved, FEED completed 27-Mar-2026, ADNOC approved Early Production request, EPS procurement ongoing, first oil forecast Q3 2026. Current BPRL page still says development underway/pilot production expected shortly. Q3 forecast window elapsed by 9-Dec-2026 but actual status unconfirmed; no assertion of delay or cancellation.
- IOC filing confirms discovery-well test flows at Shilaif and Habshan, not commercial production. IOC half-year RPT filing records USD11m UBPL equity contribution (development funding only). EIL FY26 report lists Ruwais FEED/PMC assignment (engineering only). IOC Q2 FY27 call checked; no Ruwais/Urja/Abu Dhabi match.
- Actual UBPL production volume UNKNOWN; IOC attributable production UNKNOWN; actual lift/nomination UNKNOWN; cargo/BOL and UAE-to-India shipment NOT_AVAILABLE; India discharge/refinery receipt UNKNOWN; issuer×event-date exposure NOT_AVAILABLE; causal attribution NOT_AUTHORIZED. C495 remains descriptive only.
- C502 report commit `4c674e6ab6300d9f33f8cf3ec874a3193ab6aedc`; dataset commit `d064d85b4e60b6ae0266aaa679112300ed551ff9`.
- Next evidence trigger: source-backed production/lift/cargo/port/refinery records with date, volume, grade, cargo identifier, destination and issuer attribution. Do not repeat C499/C500/C501 completed work. UAE outside fixed-63; BOP/FX queue unchanged; ₹0; invariants unchanged.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C503 (2026-12-09)
- C503 bounded verification of Ruwais Early Production System commissioning, first oil and cargo chain. Current BPRL Operations page still states development underway/pilot production expected shortly; BPCL FY26 report forecast first oil Q3 2026 with EPS procurement ongoing. Q3 window elapsed, achieved commissioning/first oil remains unconfirmed.
- Do not confuse Lower Zakum FY26 production with UBPL Ruwais. IOC Shilaif/Habshan discovery test flows are not commercial production.
- No matched nomination/lifting → grade/quantity/loading → vessel/BOL → UAE export → India discharge → named refinery receipt chain. Issuer×event-date exposure unavailable; causal stock attribution not authorized; C495 remains descriptive only.
- C503 report commit 32c763bc49660ad7eac6b74085143830dfdbea54; dataset commit 5878c1315d9c95df51aa613a751a031574d788bf.
- Next evidence trigger only: new official commissioning/production/lifting/cargo/terminal/customs/port/refinery record with traceable identifiers and issuer attribution. Do not repeat C499–C502 PASS work absent new evidence. UAE outside fixed-63; BOP/FX queue unchanged; ₹0; invariants unchanged.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C504 (2026-12-09)
- C504 completed a bounded new-official-evidence recheck for Ruwais EPS. IndianOil FY2025-26 Annual Report confirms two Onshore Block 1 discoveries through UBPL (Shilaif and Habshan) but does not report Ruwais commissioning, first oil or cargo. Current BPRL Operations page still says development underway/pilot production expected shortly.
- No new dated EPS commissioning/start-up or achieved first-oil date/volume; no new nomination/lifting, vessel/BOL, UAE export, India discharge or named refinery receipt. Existing C503 forecast/cargo gaps remain; no inference from elapsed Q3-2026 forecast.
- C504 report commit 3841feea86ec7081b991a4e4a78c4af190e0e87b; dataset commit 57d721c55c608a642347644afb72caf63c09437b.
- C504 bounded recheck COMPLETE; acceptance PARTIAL. Reopen only on new official commissioning/production/cargo/port/refinery record with traceable identifiers and issuer attribution. C499–C503 PASS work remains closed; UAE remains outside fixed-63; BOP/FX queue unchanged.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C505 (2026-12-09)
- C505 added a project-name collision control: UBPL/BPRL/IndianOil Onshore Block 1 Ruwais crude-oil field is distinct from ADNOC's Ruwais Diyab unconventional natural-gas development (ADNOC FID announcement 2-Nov-2026; gas output forecast from 2029). Do not admit Ruwais Diyab gas FID/output as UBPL crude first-oil/cargo evidence.
- BPRL FY26 report supports UBPL 50:50 BPRL/IOCL subsidiary JV, Ruwais equity-oil rights and FDP/PCA; current BPRL status remains development underway/pilot expected shortly. No achieved first-oil date/volume or cargo chain established.
- C505 report commit 01c65c13d4f9325972f0eb44b9d81e43c8e0f400; dataset commit 946ef27e5c33a8ccde448cf1f9c4a9fa828d2186.
- Identity-disambiguation PASS applies only to project identity QA; GCR acceptance remains PARTIAL. UAE remains outside fixed-63; BOP/FX queue unchanged.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C506 (2026-12-09)
- C506 performed a bounded event-window audit for Chile copper → Codelco → Kutch Copper → Adani Enterprises (ADANIENT), reusing C425/C457/C422. No repeated HS8 pair QA or copper segment financial-materiality extraction.
- Official catalyst: Codelco release 11-Nov-2026 and Adani/NSE filing 12-Nov-2026 08:22:23 IST for Kaburkaala exploration MoU. It is exploration-stage, not production or committed offtake.
- Preliminary secondary ADANIENT closes: 11-Nov ₹2,714.50; 12-Nov ₹2,741.50; 13-Nov ₹2,688; 17-Nov ₹2,745.10; 19-Nov ₹2,703.10. Cumulative vs 11-Nov: +0.995%, -0.976%, +1.127%, -0.420% respectively for event/H+1/H+3/H+5. Secondary only; no accepted raw NSE hash.
- Codelco release exact time/timezone unknown; 11-Nov close may be contaminated. Official NSE raw OHLCV, official Nifty Metal/Nifty50, copper benchmark, RBI/FBIL FX and event-window FPI/DII panel not captured; market-adjusted/abnormal returns NOT_TESTED; causal attribution NOT_AUTHORIZED.
- C506 report commit 493745081936acdd5b05ac288f9c346b86a26d44; dataset commit d6b2adf8a117b29c45c07d7caa715058f0d0a3b4.
- C506 bounded audit COMPLETE; acceptance PARTIAL. Next unique action: acquire official raw market/commodity/FX files and then test event-window impact, including 10-Nov and 11-Nov alternative baselines. Do not repeat C425/C457. Fixed-63 and all production invariants unchanged.


## Separate GCR Trade → Commodity → Listed Issuer → Market Impact lane — C507 (2026-12-09)
- C507 completed a bounded cross-market confounder and relative-return reconciliation for Chile copper → Codelco/KCL Kaburkaala exploration MoU → ADANIENT. Reused C425/C457/C506; no repeated HS8/issuer/event identity work.
- Westmetall LME Copper cash diagnostic: 12-Nov USD13,712/t to 19-Nov USD12,570/t (-8.328%); secondary publisher only, not official LME raw data.
- NSE FBIL display: USD/INR 93.7650 (12-Nov) to 94.1997 (13-Nov), +0.464%; reference fixing only, CSV bytes/hash not captured.
- DIPAM official market monitors: 13-Nov NIFTY50 25,144.30 (-0.61%), NIFTY METAL 12,647.90 (-0.98%); 19-Nov NIFTY50 25,514.30 (+1.14%), NIFTY METAL 12,299.75 (+0.63%). DIPAM 19-Nov includes FII/DII flows 12–18 Nov.
- From 12-Nov ADANIENT close anchor ₹2,741.50: H+1 -1.951%; H+3 +0.131%; H+5 -1.401%. Simple cumulative excess returns: H+1 -1.339pp vs NIFTY50 / -0.975pp vs NIFTY METAL; H+3 -0.217pp / +2.028pp (secondary 17-Nov benchmarks); H+5 -2.250pp / +2.301pp (DIPAM official benchmarks, ADANIENT secondary). No beta adjustment or causal claim.
- Conclusion: no sustained positive broad-market-adjusted response. Metal-relative outperformance coincides with falling copper/sector index. Causal attribution NOT_AUTHORIZED.
- Official raw NSE CM-UDiFF, Nifty Indices CSV, FBIL CSV bytes/hash and official LME payload NOT_CAPTURED; abnormal volume and regression NOT_TESTED. C507 acceptance PARTIAL; GCR remains PARTIAL.
- Report commit a3540a83ad9bd8f1fc6eadc4d017ec9a17976c43; dataset commit 5d67715026ad17e35a106f55896bc957bb6ae35b.
- Next: C508 official raw-file acquisition and QA for 10–19 Nov event window; then adjusted event study. Do not repeat C425/C457/C506/C507. Fixed-63 and frozen invariants unchanged.


## C508 — Next queue state (2026-12-09)
- C508 official raw market-data acquisition/gap audit completed with PARTIAL status. Required NSE CM-UDiFF, Nifty50/Nifty Metal CSV and FBIL CSV payload/hash remain NOT_CAPTURED; LME official daily payload NOT_CAPTURED. No beta adjustment or 20-session abnormal-volume test run.
- Next action remains raw official payload retrieval/read-back and SHA-256/schema/row QA; then adjusted event study. Do not repeat C425/C457/C506/C507.
- C508 report docs/GCR_CONTINUATION508_CHILE_COPPER_OFFICIAL_RAW_MARKET_DATA_ACQUISITION_GAP_AUDIT_20261209.md (commit a879a4089d688b35f26b741c30839d382e88ec55); dataset data/gcr/GCR_C508_CHILE_COPPER_OFFICIAL_RAW_DATA_ACQUISITION_STATUS_20261209.csv (commit 949bc6f3e3b56906976e7519590b42a0fb21bec9). ₹0; fixed-63 and frozen invariants unchanged.



## GCR Five-Run Validation Sprint — Queue Decision (2026-12-10)
- User approved exactly five bounded validation phases C511–C515. Do not expand fixed-63 cohort or open new HS8 branches during sprint.
- C511: existing-evidence triage; select one strongest evidence-ready Trade → Commodity → Indian Listed Company → Stock Market Impact chain, or record NO_QUALIFIED_CHAIN. Reuse C425/C457/C489/C506–C508; do not repeat accepted PASS work.
- C512: issuer-specific commodity/trade exposure validation (source class, commodity/grade, buyer/seller, volume/value, dated binding evidence).
- C513: actual transaction/cargo/production chain linkage using traceable identifiers (contract/award, nomination/lifting, B/L, vessel, export, India discharge/refinery receipt or achieved production).
- C514: only if upstream issuer/event gates pass, perform official raw stock/index/commodity/FX event-window validation with source URL, retrieval timestamp, original bytes, SHA-256, schema/row QA, H+1/H+3/H+5 and suitable market/sector controls.
- C515: end-to-end verdict VALIDATED / PARTIAL / NOT_VALIDATED / NO_QUALIFIED_CHAIN; assess reproducible incremental value to PRECISION-WIRES and recommend continue/pause/redesign. No predictive-lift claim without matured out-of-sample evidence.
- Each phase target <=10 minutes; stop at limit and record blockers. ₹0/free official sources; UNKNOWN neither PASS nor FAIL; no synthetic data, guessed mapping, forward-fill, look-ahead, paid APIs, external contact or production changes.
- Overall GCR completion remains NOT_COMPUTABLE / NOT_CERTIFIED. Historical 62.5% (5/8) is not current overall completion; 29/63 (46.03%) is country source-capture ratio only. Latest matrix: 29 DATA_CAPTURED, 14 SOURCE_FOUND, 20 BLOCKED, 0 vintage PASS, 0 FULL_PASS, 63 NOT_AUTHORIZED.
- Detailed plan: docs/GCR_FIVE_RUN_VALIDATION_SPRINT_DECISION_AND_CONTINUITY_20261210.md; commit 61d9c65830f56cd42439fddf2abc4b85da6c5fde.
- Immediate next action C511 only.


## C511 — Completed evidence triage (2026-12-10)
- Compared Chile copper/KCL/ADANIENT (C425/C457/C458/C506–C508) against UAE crude/refiners (C489). Chile is the stronger official issuer-linkage lead; UAE has more secondary cargo quantity reporting. Neither passes binding transaction/shipment + accepted official market-panel gates.
- Decision: NO_QUALIFIED_CHAIN. C512–C514 HOLD; do not select either chain by force. Reopen only on new issuer-specific transaction/shipment identifiers and accepted official market-data payloads/timestamps.
- Report: docs/GCR_CONTINUATION511_EVIDENCE_TRIAGE_AND_CHAIN_SELECTION_20261210.md; commit 4c42e1f4d811fb997a4034437fb405e3902f18a6. ₹0; fixed-63 and frozen production invariants unchanged.


## C512 precondition recheck — 2026-12-10
- C511 NO_QUALIFIED_CHAIN remains controlling. Library UAE event-return CSV is descriptive only and does not close issuer transaction/cargo gap. Official Adani/Codelco, CARE, HPCL and IndianOil source checks found no new qualifying issuer-primary, origin-specific contract/cargo evidence.
- C512 phase remains NOT_STARTED / HOLD; C513/C514 remain gated. Do not force candidate selection or bypass C511.
- Recheck report docs/GCR_CONTINUATION512_ISSUER_EXPOSURE_GATE_RECHECK_HOLD_20261210.md; commit 6b5735553711e22a8a6fb285ced5482e456eba75. ₹0; fixed-63 and production invariants unchanged.


## Research Verification 99 — C512-A KCL Concentrate Coverage Source-Class Recheck (2026-12-10)
- Reused C511/C512/C489/C457 and Library event panel; no PASS calculations repeated.
- New material: 5-Nov-2026 Economic Times article reproduced inside an NSE archive PDF (the filing issuer is GSPL, not AEL) quotes AEL head of finance: KCL concentrate cover ~50–60% long-term plus ~20% short-term; Q2 FY27 output 80,200t, sales 80,600t, revenue ₹14,843cr, EBITDA ₹1,283cr; H1 EBITDA ₹2,033cr. Classify as secondary media / management quote, NOT issuer-primary procurement evidence; no Chile/Codelco allocation, grade, tonnes, contract value or cargo IDs.
- Codelco official 11-Nov-2026 release is Kaburkaala exploration MoU, not concentrate offtake. Reuters 2-Apr-2025 reported Codelco supply start during 2025 but disclosed no agreement details. HPCL official trade page generic; ERP tender-award portal inaccessible in this check.
- Decision: useful aggregate KCL exposure evidence only; C512 HOLD / NOT_ACCEPTED, no C511 reopening trigger; C513/C514 remain gated. No country allocation inferred.
- Report docs/GCR_CONTINUATION512A_KCL_CONCENTRATE_COVERAGE_SOURCE_CLASS_RECHECK_20261210.md; commit 38365fee8541bb64c627673895a9428252ac99ab. ₹0; fixed-63 and frozen production invariants unchanged.


## C512-B — Official Codelco supply confirmation (2026-12-10)
- Codelco official 1-Apr-2025 release confirms agreed copper-concentrate supply to Kutch Copper from 2025; 21-Nov-2025 Codelco release confirms the later non-binding exploration MoU continued the earlier supply announcement.
- Evidence status: supplier–buyer–commodity–destination/timing qualitative link PRIMARY_CONFIRMED. Executed contract terms, volume, grade, value, duration and shipment/cargo identifiers remain UNKNOWN. No national HS8 allocation to KCL.
- C512 qualitative subtest PASS; quantitative exposure / phase acceptance NOT_ACCEPTED. C511 NO_QUALIFIED_CHAIN remains controlling; C513 and C514 HOLD. Do not promote the 2026 Kaburkaala exploration MoU as achieved production or cargo.
- Report commit 63dd6847bced6e66ce9a91ca48e0742dcdf1b2e4. Next unique action C512-C: seek primary tonnes/grade/period or first shipment identifiers; if absent, record blocker and keep C513 gated.


## Research Verification 101 — C512-C Codelco–KCL Quantitative Terms / Shipment ID Search (2026-12-10)
- Bounded primary-source search rechecked Codelco official 1-Apr-2025 supply announcement, Codelco official 21-Nov-2025 exploration MoU, Adani official 2026 Kaburkaala exploration release and AEL FY2024-25 copper-business disclosure. No Codelco–KCL-specific contracted/delivered tonnes, concentrate grade, contract tenor/value or Codelco-linked first shipment identifier disclosed/found.
- Important anti-misattribution: Kpler's public 19-Dec-2024 report says 32,000t Collahuasi concentrate discharged at Mundra on 10-Dec-2024 by Thomas Selmer. It names Collahuasi, is third-party rather than official customs/B/L evidence, and predates Codelco's Apr-2025 supply announcement. Do NOT attribute this cargo to Codelco. KCL 0.5 MTPA plant capacity is not Codelco contract volume.
- C512-B qualitative named supplier–buyer–commodity relationship remains PASS; C512-C quantitative/first-shipment subtest BLOCKED (tonnes/grade/period UNKNOWN; Codelco cargo IDs NOT_FOUND); C512 phase NOT_ACCEPTED. C511 NO_QUALIFIED_CHAIN remains controlling; C513/C514 HOLD; C515 not started.
- Report: docs/GCR_CONTINUATION512C_CODELCO_KCL_QUANTITATIVE_TERMS_SHIPMENT_ID_AUDIT_20261210.md; commit 4e54af218091dc57fa6b7dfa571b382d60a87e87. ₹0; fixed-63 cohort and frozen production invariants unchanged.

Next action remains gated: wait for a Codelco-specific primary contract quantity/grade/period or official cargo identifier. Do not begin C513 until the upstream blocker is closed; do not begin C514 while C508 official raw market payloads remain unaccepted.


## Research Verification 102 — C512-D KCL Issuer-Primary Aggregate Procurement Coverage Recheck (2026-12-10)
- New source: AEL official Q2 FY27 earnings-call transcript dated 28-Oct-2026. Management states KCL has approximately 50%–60% of copper concentrate/raw-material requirement tied up long-term and an additional approximately 20% contracted short-term. The separate 12%–15% figure relates to copper-tube JV offtake assurance, not procurement.
- This is issuer-primary aggregate KCL procurement coverage, not supplier-specific evidence. No Codelco allocation, tonnes, grade, contract value/period, or Codelco cargo/B/L/India receipt was disclosed. Do not allocate any share of the aggregate coverage to Codelco or derive tonnes from plant capacity.
- C512-D aggregate procurement coverage subtest PASS. C512-C Codelco-specific quantitative/first-shipment subtest remains BLOCKED; overall C512 NOT_ACCEPTED. C511 NO_QUALIFIED_CHAIN unchanged; C513/C514 HOLD; C515 not started.
- Report: docs/GCR_CONTINUATION512D_KCL_ISSUER_PRIMARY_AGGREGATE_PROCUREMENT_COVERAGE_RECHECK_20261210.md; commit 1ca7db894d3f01933a6b4cae5228280a1ec8dbd0. Source transcript: https://www.adanienterprises.com/-/media/project/enterprisesv1/investors/investor-downloads/earnings-call-transcripts/ael_q2fy27earningscall_transcript.pdf
- ₹0; fixed-63 cohort and frozen production invariants unchanged.

Next gate: obtain a Codelco-specific allocation or official transaction/shipment identifier before C513. C512 overall acceptance remains NOT_ACCEPTED; do not bypass C511 NO_QUALIFIED_CHAIN or C508 raw-market-data gaps.


## Research Verification 103 — C512-E Codelco-Specific Procurement Allocation / Final Gate (2026-12-10)
- Re-read latest ledger, queue and C512-D report. Read exact AEL official Q2 FY27 earnings-call transcript (28-Oct-2026, PDF pp.12–13): management gives KCL aggregate procurement cover of ~50–60% long-term plus another ~20% short-term, but names no supplier and gives no Codelco allocation. The 12–15% copper-tube JV figure is offtake, not procurement.
- Rechecked Codelco official 1-Apr-2025 supply announcement (KCL supply from 2025; no tonnes/grade/tenor/value/shipment ID), Codelco/Adani Nov-2026 Kaburkaala exploration MoUs (exploration only), and separate Adani/Caravel Nov-2025 non-binding Australian offtake MoU plus Caravel 2026 annual report (potential future Australian route, not Codelco and not current delivery).
- C512-E allocation search COMPLETE: no public supplier-level Codelco allocation found. C512 qualitative relationship PASS; aggregate KCL procurement coverage PASS; Codelco-specific tonnes/grade/contract terms UNKNOWN and shipment identifiers NOT_FOUND. Overall C512 remains NOT_ACCEPTED.
- C511 NO_QUALIFIED_CHAIN remains controlling; C513 HOLD (no Codelco transaction/cargo chain); C514 HOLD (C508 official raw market-data gaps); C515 not started. No causal or predictive claim.
- Report: docs/GCR_CONTINUATION512E_CODELCO_SPECIFIC_ALLOCATION_FINAL_GATE_20261210.md; commit 132cb88ec8fd8de5586f0bb859a9d23c00ae460a.
- ₹0; fixed-63 cohort and frozen production invariants unchanged.

C512-E is complete. Do not initiate C513 unless a new dated issuer/counterparty-primary Codelco allocation or official shipment identifier appears and the C511 qualification gate is explicitly reopened. C514 remains gated by C508 official raw market payload acceptance.


## Research Verification 104 — C512-F Post-C512-E New Primary Disclosure Trigger Check (2026-12-10)
- Re-read current Ledger, GCR Priority Queue and C512-E final gate; performed recency-limited public-source check for new official Codelco/Adani disclosures that could reopen C512/C511.
- No new Codelco-specific tonnes, grade, supplier allocation, contract period/value, first cargo/vessel/B/L or official Chile-export-to-India-receipt identifier found. Codelco 11-Nov-2026 and Adani 12-Nov-2026 Kaburkaala announcements concern exploration only; not offtake/production/shipment. AEL's 50–60% long-term + ~20% short-term procurement cover remains aggregate and was already captured in C512-D/E. Caravel MoU is a separate non-binding Australian route, not Codelco.
- C512-F trigger check COMPLETE; no reopening trigger. C512 remains NOT_ACCEPTED; C511 NO_QUALIFIED_CHAIN controlling; C513 HOLD for missing Codelco transaction/cargo identifier; C514 HOLD for C508 official raw-market payload gaps; C515 not started.
- Report: docs/GCR_CONTINUATION512F_POST_C512E_NEW_PRIMARY_DISCLOSURE_TRIGGER_CHECK_20261210.md; commit 305bd6f83152f1a381a297ffae4795f082c69bd2.
- ₹0; fixed-63 cohort and frozen production invariants unchanged. No workflow dispatch, merge or production integration.

No next C512/C513 action is authorized until a new dated Codelco-specific primary allocation or official cargo identifier appears. C514 remains blocked by C508 raw official market payload acceptance. Do not fabricate a PASS or bypass the gate.


## Research Verification 105 — C508 Official Raw-Market Retrieval Retry (2026-12-10)
- Re-read C508 gap report and current Ledger/Priority Queue. Reused all accepted upstream work; retried only C508 raw-source acquisition.
- NSE CM-UDiFF: confirmed ZIP format and attempted direct official 10–13 Nov 2026 archive URLs; retrieval interface returned inaccessible. No raw bytes.
- Nifty Indices: official NIFTY50/NIFTY METAL CSV workflow confirmed; date-selected 10–19 Nov payloads not retrieved.
- FBIL: official NSE page visibly displays 11-Nov 93.8075, 12-Nov 93.7650, 13-Nov 94.1997; official FBIL site search-visible result displays 19-Nov 93.3461. These are page-visible values only; no CSV/original bytes/hash. 16–18 Nov remain unadmitted.
- LME Copper: official price page identified; historical raw series requires login/registration. No paid data used.
- Raw bytes captured this retry: 0. C508 raw-data acceptance remains NOT_ACCEPTED; schema/row QA blocked; beta/control regression, 20-session abnormal-volume and event study remain NOT_RUN. No secondary substitution, synthetic rows or causal claim.
- Updated report docs/GCR_CONTINUATION508_CHILE_COPPER_OFFICIAL_RAW_MARKET_DATA_ACQUISITION_GAP_AUDIT_20261209.md; report commit 062c845dfc246c072a4806e73a3b9d7293cac5a2. Updated status CSV data/gcr/GCR_C508_CHILE_COPPER_OFFICIAL_RAW_DATA_ACQUISITION_STATUS_20261209.csv; final CSV commit a327c59e2841c5de3cd24e3b4b3785d9191f5ee2.
- C508 remains PARTIAL / raw-data NOT_ACCEPTED. C512/C513 gates unchanged; C514 cannot run until raw official market payloads are accepted. ₹0; fixed-63 cohort and frozen production invariants unchanged; no workflow dispatch or production changes.

Next action: obtain original official NSE CM-UDiFF ZIPs and Nifty50/Nifty Metal CSV exports through an accessible public download route or already-authorized collector, plus FBIL CSV and public LME historical daily data if available. Preserve bytes, URL, retrieval timestamp/timezone, SHA-256, schema and row QA. Do not run event study or dispatch workflow until gates pass.


## USER-DIRECTED PROJECT PAUSE — 2026-12-10
- GCR expansion and Production Integration are PAUSED. Preserve all existing PASS artifacts, reports, CSVs, commits, hashes and the immutable 63-country cohort/matrix unchanged. Do not initiate new GCR country, HS8, commodity, issuer, cargo or event-study work during the pause.
- C511–C515 final verdict is recorded in `docs/GCR_C511_C515_FIVE_PHASE_VALIDATION_FINAL_VERDICT_20261210.md`: NO_QUALIFIED_CHAIN / end-to-end NOT_VALIDATED / GCR PARTIAL-NOT_CERTIFIED.
- Resume only after BOTH: (A) new dated Codelco-specific primary allocation/transaction evidence or an official traceable shipment identifier; AND (B) C508 official raw market payload acceptance with original bytes, source URL, retrieval timestamp/timezone, SHA-256, schema and row-level QA. Otherwise retain PAUSED/BLOCKED.
- The fixed 63-country cohort remains exactly 63 rows (blob `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`); the 63-country matrix remains exactly 63 rows (blob `5993139faf25e0e15578ce98a0ebcf601641ce5c`). Neither was modified.
- Primary work priority is PRECISION-WIRES core validation: point-in-time early winner discovery; auditable selection and rejection reasons; matured full-universe actual outcome reconciliation; missed-winner and false-positive learning; leakage-safe out-of-sample validation. No production selector/ranking/CORE-672/engine changes.
- Detailed pause and handover: `docs/GCR_PAUSE_AND_PRECISION_WIRES_CORE_RESEARCH_HANDOVER_20261210.md`.
