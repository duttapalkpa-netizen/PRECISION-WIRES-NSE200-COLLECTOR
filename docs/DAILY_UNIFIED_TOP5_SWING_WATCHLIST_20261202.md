# Daily Unified Top-5 Swing Watchlist — 2026-12-02

**Cutoff:** 02-Dec-2026 08:45 IST | **Last archive:** 01-Dec-2026 EOD | **Next NSE EQ session:** 02-Dec-2026  
**Run:** #427 / 46765393447 | **Job:** 143064638794 | **Artifact:** 15550263239  
**Decision:** 0 hard-gate QUALIFIED; 5 PROVISIONAL / WATCH-ONLY. No buy instruction or return assurance.

## Executive status
- Run #427 completed SUCCESS in 8m40s, but final selection is PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED. Live 1m quote call returned HTTP 403; zero rows and zero symbols. No fresh 02-Dec stock quote.
- QA JSON says PASS, but this is not accepted: 200 date labels include 13 official NSE holidays; all 13 holiday rows exactly duplicate the preceding session across all non-date fields. Effective valid session count is 187.
- Security master does not reconcile: 3,009 ranked symbols vs 2,640 security-master symbols; 366 of 2,791 01-Dec EQ symbols have no master join; 3 of 500 archive movers lack ISIN.
- Five names below are research-only provisional candidates from the existing shadow output. Their 01-Dec archive closes are not independently reconciled to retained raw official bhavcopy files. No rupee target prices or target probabilities are issued.
- No new workflow dispatch, no automated NSE scraping/retry, no paid source, and no production logic change.

## Market / calendar
The official NSE 2026 Capital Market holiday circular does not list 02-Dec as a holiday; it is the next session. Public pre-market coverage expected a muted opening amid higher crude, US yields and the RBI decision scheduled for Friday. This is broad context only, not GCR evidence.

01-Dec workflow context: NIFTY 50 −0.98%, BANK NIFTY −0.96%, NIFTY MIDCAP 100 −0.40%, India VIX 15.88 (−1.71%); FII cash net +₹604.06 Cr and DII cash net −₹119.36 Cr. Not independently reconciled.

## Next-Session Top-5 Prospective Stock Picks
All five are **PROVISIONAL / WATCH-ONLY; 0/5 QUALIFIED**. Archive reference close below is not an accepted official quote; per-symbol source receipt timestamp is missing. It must not be used as an execution price. Percentage scenarios only; ₹ target prices withheld until an official reference close and timestamp are reconciled. All probabilities UNKNOWN.

| Rank | Company — NSE symbol / ISIN | 01-Dec archive close; daily move | Trend / volume / RS / delivery | Turnover | Scenario / horizon | Catalyst / risk |
|---:|---|---|---|---:|---|---|
| 1 | V-Mart Retail Ltd — VMART / INE665J01013 | ₹788.50; +1.27% | EMA20 771.95 slightly below EMA50 774.93; RVOL20 2.99; RS5 2.63; delivery 86.78% | ₹15.42 Cr | +2/+5 watch-only; +10/+15/+20 unverified; H+1–H+3 | Q2 filing 03-Nov; no fresh 02-Dec catalyst. EMA alignment incomplete; live quote, sector breadth and ASM/GSM/circuit status missing. |
| 2 | KFin Technologies Ltd — KFINTECH / INE138Y01010 | ₹973.60; −0.65% | EMA20 940.59 above EMA50 915.45; RVOL20 1.62; RS5 3.48; delivery 45.24% | ₹187.73 Cr | +2/+5 watch-only; +10/+15/+20 unverified; H+1–H+3 | Q2 filing 26-Oct. 25-Nov SEBI adjudication penalty ₹10 lakh; company says impact already accounted for in FY25-26 and no further FY26-27 impact. Event risk remains. |
| 3 | Unimech Aerospace and Manufacturing Ltd — UNIMECH / INE0U3I01011 | ₹1,854.20; −0.52% | EMA20 1,798.28 above EMA50 1,729.03; RVOL20 0.93; RS5 4.70; delivery 47.73% | ₹31.31 Cr | +2/+5 watch-only; +10/+15/+20 unverified; H+3–H+5 | Q1 FY27 filing 03-Aug; consolidated revenue ₹107.62 Cr, net profit ₹27.86 Cr. RVOL below 1; no fresh catalyst/sector confirmation. |
| 4 | BSE Ltd — BSE / INE118H01025 | ₹4,080.00; +0.68% | EMA20 3,820.47 above EMA50 3,642.79; RVOL20 1.15; RS5 7.36; delivery 36.58% | ₹1,918.02 Cr | +2/+5 watch-only; +10/+15/+20 unverified; H+1–H+3 | Q2 filing 04-Nov; strong archived liquidity/RS, but no fresh catalyst or market-infrastructure sector breadth. |
| 5 | Laurus Labs Ltd — LAURUSLABS / INE947Q01028 | ₹2,519.30; −2.11% | EMA20 2,387.99 above EMA50 2,231.69; RVOL20 1.12; RS5 5.03; delivery 45.63% | ₹822.73 Cr | +2/+5 watch-only; +10/+15/+20 unverified; H+3–H+5 | Q2 FY27 call transcript 03-Nov and ₹1 interim dividend filing; record date 06-Nov passed. 01-Dec pullback is a risk; no fresh catalyst. |

**Common blockers:** no fresh official 02-Dec price/time; raw 01-Dec CM-UDiFF file and acquisition manifest absent; per-symbol source receipt timestamps absent; current ASM/GSM/price-band/circuit snapshot absent; sector breadth absent; point-in-time decision trace absent. Overall evidence grade LOW. Structural invalidation only: reassess on a verified official close below prior-session low and/or EMA20 structure. No stop price or user trade rule inferred.

**A/B/C attribution for every candidate:** A V11.4 NOT_VALIDATED; B V11.3 UNKNOWN / NOT_AUTHORIZED; C GCR UNKNOWN / BLOCKED. No engine boost.

### Near-miss / exclusions
- COHANCE had a slightly higher shadow score than UNIMECH, but its latest located Q1 filing showed ₹359.89 Cr revenue against ₹1.41 Cr net profit and no fresh positive catalyst; not promoted.
- JYOTHYLAB RVOL20 was 0.72 with no fresh catalyst; not promoted.
- CDSL had Q2 consolidated total income +22% YoY and net profit +24% YoY, but RVOL20 was 0.80 and RS5 below LAURUSLABS; reserve only.
- 01-Dec +2%+ movers are not recycled for 02-Dec without separate continuation evidence.

## Engine scorecard
| Engine | Status | Reason |
|---|---|---|
| A — V11.4 Historical Behavioural Selector | NOT_VALIDATED | 13 holiday duplicate dates; maturity dates missing; denominator/identity parity unresolved. |
| B — V11.3 Cost-aware Trade Replay | UNKNOWN / NOT_AUTHORIZED | No user-approved entry/exit/stop/circuit/cost assumptions or independent executable replay. |
| C — Global Capital Rotation | UNKNOWN / BLOCKED | Macro-Geo P0 remains 6/8; no timestamp-aligned macro-sector-stock panel and matured outcomes. |

## Target-wise capture performance
| Target | Matured verified numerator / evaluated denominator | Hit rate | False positives | Sample |
|---|---|---|---|---|
| +2% | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| +5% | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| +10% | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| +15% | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| +20% | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

No exploratory Run #414/#427 percentage is re-used as validated performance. Historical target-hit rate is not profitable trade return.

## Historical best three
For +2%, +5%, +10%, +15% and +20%: **<3 / UNKNOWN**. No stock-level leaders admitted until session spine, maturity dates, identity mapping and denominators pass.

## 01-Dec full-NSE EQ mover discovery (archive-derived; not accepted as official)
01-Dec archive has 2,791 unique EQ symbols. Exact-threshold scan: 500 movers in +2% to +20%; cumulative +2/+5/+10/+15/+20 counts = 500/110/19/5/1. Mutually exclusive bands: 2–<5 = 390; 5–<10 = 91; 10–<15 = 14; 15–<20 = 4; exactly 20 = 1. Three of the 500 mover symbols lack an ISIN join. SME/other series not audited.

Largest archive movers: ENNATURE +20.00%; MTARTECH +19.9983% (rounds to 20.00%); HEGAM +19.62%; TTL +17.71%; MLKFOOD +15.50%; RATNAVEER +14.60%; SYNCOMF +13.70%; DHANBANK +13.63%; AFCONS +13.56%; POLYSPIN +12.79%; TEJASNET +12.36%; DENTA +12.22%.

This is not an accepted official mover register: raw official EOD files, source URL/retrieval manifest, corporate-action reconciliation, per-symbol source timestamps and complete series coverage are missing.

## Missed-winner and prior-cohort audit
The 01-Dec morning alert had 0 qualified and 0 provisional final picks, so there are no admitted picks to score as matured successes/failures.

Run #414's 30-Nov raw cohort had 10 signal rows / 7 unique symbols. Exploratory 01-Dec archive replay:
- ICIL: high +4.27%, close +3.69% — +2 close hit.
- KRONOX: high +7.30%, close +5.47% — +2 and +5 close hits.
- SHALPAINTS: high +4.36%, close +1.33% — high-touch only, not +2 close.
- RSDFIN: high +1.72%, close −5.04%.
- EBGNG: high +0.56%, close −2.31%.
- ORTINGLOBE: high 0.00%, close −3.53%.
- RMC: high +1.87%, close −2.56%.

These are not accepted matured performance without raw source bytes, acquisition manifest and exact session/horizon dates. The 500 archive-derived 01-Dec movers overlap the prior 7-symbol raw lead set only in ICIL and KRONOX; 498 are outside that raw lead set. This is not an accepted missed-winner denominator without the full eligible-universe decision ledger. No filter/rank attribution without per-symbol decision trace.

## Root-cause evidence
- RATNAVEER — **SUPPORTED** potential pre-move catalyst: official 21-Nov release described long-term supply agreements/order confirmations for nearly 50% of planned CCL capacity. Not causal proof.
- MTARTECH — **POST-MOVE NEWS / HYPOTHESIS**: SpaceX/Bloom Energy report followed the price move; company clarified it was neither party to nor involved in negotiations. Not a pre-market predictive signal.
- HEGAM, DHANBANK, AFCONS, SYNCOMF, TEJASNET, DENTA, ENNATURE — **NO VERIFIED PRE-MOVE CATALYST / UNKNOWN**; this does not mean no cause existed.
- TTL, POLYSPIN, MPDL — **DATA-QUALITY-OR-MICROSTRUCTURE hypothesis** only; low turnover/trade counts make microstructure plausible, not verified.

## Run, artifact and hash ledger
- Run #427: 46765393447; job 143064638794; artifact 15550263239; head d06855b5238a13f42660b8e581556d66f5ffa8e9; 8m40s.
- Artifact ZIP SHA-256: 1058f903107e2932be367cf09835dd90463847f0488b0fda6f0c918587dc5f99 — downloaded independently and matched GitHub artifact digest.
- Processed dataset SHA-256: 36c58e5be21dffce91a756aa3036e2d130de5c9cdde122ad7582edd7cd67301a.
- Security master SHA-256: a69395cd91c1555b77ea4e61f4d5eb648eec3af1acb6812ef95782e46bfeebc4.
- Ranked candidates SHA-256: 97cc7010f41f15ddc94c4fda55774751daac15cfb09c984bd99a084eb971888b.
- Walk-forward metrics SHA-256: b604bf92ec8b22b6f64cb284a23641de86d5d8ade1aa6aa70013a1e8a3e5bb5c.
- QA JSON SHA-256: e2ab0c18f0368d12d0c412b57ab12976bcd9a16d09e6775faa39ca9f15599e4f.
- Live 1m status SHA-256: e5bd474e16912c5be753d0d92b907cec0903d994fae4be69d1490875ea48a907.
- Final-selection status SHA-256: eb6b8456479878b1be8978ef64a32b4d0d758a40db6000702d3c1f438e504b63.
- Market-context JSON SHA-256: cfbaa8fd29387cf5ecabad93baf3411a3c327a9fad5bc7cf013e2bd56e21044d.
- Run #414 / 46542984094; artifact 15438566065; ZIP SHA-256 2c7cda016a8f536080155ff2aa1fb9b9a5416d5e4b0622d09a932c5c28cb2f81 independently matched. Its 370-row ledger: T1 flags 351 (343 blank outcome dates); T3 326 (318 blank); T5 298 (290 blank). The 27-Nov cohort had 10/10 T1 flags but 0/10 outcome dates.
- Code/config SHA-256 and raw-source acquisition manifest: MISSING.

## Active learning register
| Lesson ID | Today's application | Result / next action |
|---|---|---|
| PW-LSN-20261121-001 / PW-LSN-20261123-001 | 200 labels checked against official holiday calendar and preceding-session rows | 13/13 holiday rows are exact duplicates; OPEN / FAIL |
| PW-LSN-20261125-001 | Rechecked maturity flags and outcome dates | Missing outcome dates; OPEN / NOT_ACCEPTED |
| PW-LSN-20261121-003 | Inspected Run #427 artifact inventory | Raw official EOD files/manifest absent; OPEN |
| PW-LSN-20261126-001 | Rechecked live feed and final gate | HTTP 403, zero quote rows; final selection blocked |
| PW-LSN-20261202-001 | Reconciled universe, ranked symbols and security master | 3,009 vs 2,640; 366 current EQ symbols unmapped; 3 movers lack ISIN; OPEN |

## Next bounded tests
1. calendar_aware_tracker_regression.json
2. point_in_time_decision_ledger_audit.json
3. universe_missed_winner_reconciliation.json
4. missed_winner_root_cause_audit.json
5. security_master_universe_reconciliation.json

Use only an explicitly permitted official NSE All Reports / CM-UDiFF route, retaining source URL, publication/retrieval timestamps, HTTP status, byte count and SHA-256. Do not run automated NSE scraping or broad workflow jobs.

## Today's learning → research integration → next verification
Success hypothesis: ICIL and KRONOX appeared in the 30-Nov raw lead cohort and showed archive-derived H+1 +2/+5 close hits. Verify cutoff-time price/volume/RS evidence out of sample; do not claim validated performance.
Failure learning: SHALPAINTS high-touch +4.36% but close +1.33%; keep high-touch, close-to-close and executable outcomes separate. RSDFIN, EBGNG, ORTINGLOBE and RMC did not achieve +2% close-to-close.
Data-quality learning: 13 holiday rows are duplicated sessions; maturity dates missing; security-master identity coverage incomplete; raw official source files/manifest absent.
Carry forward all five audit tests. A remains NOT_VALIDATED; B UNKNOWN/NOT_AUTHORIZED; C UNKNOWN/BLOCKED (Macro-Geo P0 6/8).

**Invariants unchanged:** Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0. ₹0; no paid services, synthetic data, forward-fill, guessed mapping, fabricated timestamp, look-ahead or production change. UNKNOWN is neither PASS nor FAIL.

## Official source links
- NSE 2026 Capital Market holiday circular: https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf
- NSE All Reports: https://www.nseindia.com/all-reports
- NSE bhavcopy dissemination circular: https://nsearchives.nseindia.com/content/circulars/MSD74764.pdf
- VMART Q2 filing: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_208780_03112026171227_iXBRL_WEB.html
- KFINTECH Q2 filing: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_204536_26102026222228_iXBRL_WEB.html
- KFINTECH SEBI-order disclosure: https://nsearchives.nseindia.com/corporate/KFINTECHNSE_25112026230044_Intimation.pdf
- UNIMECH Q1 filing: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_181882_03082026191827_iXBRL_WEB.html
- BSE Q2 filing: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_209743_04112026191426_iXBRL_WEB.html
- LAURUSLABS Q2 call transcript: https://nsearchives.nseindia.com/corporate/LAURUSLABS_03112026113343_Transcript03112026.pdf
- LAURUSLABS dividend filing: https://nsearchives.nseindia.com/corporate/LAURUSLABS_29102026151316_Dividend29102026.pdf
- RATNAVEER 21-Nov release: https://nsearchives.nseindia.com/corporate/RATNAVEER_21112026143326_Press_release_Final_signed.pdf
- MTARTECH 01-Dec clarification discovery (secondary): https://kalkinemedia.com/in/news/announcements/mtar-technologies-nsemtartech-denies-involvement-in-spacex-bloom-energy-ai-data-center-deal
- Reuters 02-Dec pre-market context: https://www.reuters.com/world/india/indian-shares-set-muted-start-higher-crude-us-yields-weigh-2026-12-02/
