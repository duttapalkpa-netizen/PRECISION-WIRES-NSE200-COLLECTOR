# PRECISION-WIRES V11.3 — PART-110/77
## Engine A–E source-family and field-requirement inventory
As-of: 2026-12-30 (Asia/Kolkata)
Mode: evidence-first; documentation-only; ₹0.

## 1. Mandatory preflight
- Main Continuity Ledger fetched: blob SHA-1 5e877839892968a1bc45bb8e153ed35563fa5511.
- Research Continuity Ledger fetched: blob SHA-1 6f2f52e9c446418ab9a79e4e41757ca768bfd305.
- Main/Research divergence remains 36 ahead / 0 behind in the last reconciled evidence; no merge or synchronization performed.
- Part-110/76 artifact fetched and read back: blob SHA-1 316a543eec1033f68db959a06a43b9815f11479a.
- Library reviewed: Part-110/54 original architecture recovery, Part-110/46 engine evidence matrix, and Part-110/54 crosswalk search result. Previously accepted architecture evidence is reused; no PASS rerun.
- Part-110/54 source crosswalk has 3,360 engine/step/slot rows; all data_source_field_mapping_status values remain NOT_ESTABLISHED. The original archive report explicitly states that exact dataset identity, fields/units, sign conventions, timestamp semantics, cadence, coverage, lawful terms, PIT and ISIN continuity are not yet proven.

## 2. Purpose and boundary
This inventory translates recovered engine signal themes into source-family requirements and acceptance questions. It is NOT a source-to-field mapping, data-availability proof, permission grant, or G2 acceptance. No source family is promoted to PASS merely because a public institution publishes related information.

## 3. Engine-wise source-family inventory

### Engine A — 20% Pre-Explosion / Lead-Time
Contract themes visible in the recovered architecture include global macro shock, US policy/Fed and Japan carry shock, India macro stress, RBI/liquidity/monetary policy, inflation transmission, commodity/currency/credit/yield effects, sector and stock transmission, and geopolitical/sanctions/trade shock.
Candidate source families to inventory (official/free only, subject to terms and timestamp proof):
- RBI: policy rates, liquidity and monetary releases; exact series/report and observation vs release time still to be pinned.
- MOSPI: CPI/GDP and related macro releases; vintage/revision and publication-time controls required.
- Government/official market-statistics publishers: commodity, trade and shipping indicators only where an exact official series exists.
- Official central-bank/treasury sources: Fed policy, US yields, Japan rates and currency/carry inputs; exact series identifiers and timestamps required.
- NSE/BSE/company filings: India sector/stock reaction and issuer exposure; lawful access, PIT identity and event-time linkage required.
Acceptance fields still required: source identifier/URL, field name, unit, sign convention, frequency, observation time, publication time, first-known vintage, coverage window, symbol/ISIN join, terms, raw receipt and SHA-256. No A mapping accepted.

### Engine B — 10% Event / Repricing
Recovered lens items: freshness, materiality, surprise, information gap, price/volume/delivery reaction, earnings/estimate impact, institutional reaction, remaining repricing, risk and 5–10% path.
Candidate source families:
- NSE/BSE issuer announcements and corporate filings for event publication timestamps and issuer identity.
- Company annual/quarterly results and official investor disclosures for reported earnings and guidance.
- Official exchange price/volume/delivery records for market reaction, where the applicable product is lawfully available.
- Analyst estimate/research-action data is not presumed available from free official sources; if no lawful, reproducible source exists, that field remains NOT_ESTABLISHED.
Acceptance fields: event occurrence time distinct from publication time, issuer/entity identifier, symbol/ISIN effective-date join, event class, reported metric and comparable baseline, surprise calculation provenance, price/volume/delivery observation window, estimate vintage, source terms and raw integrity. No B mapping accepted.

### Engine C — 5% Ignition / Continuation
Recovered lens items: price acceleration, RVOL acceleration, volume persistence, delivery quality, VWAP position, higher-high/higher-low structure, breakout quality, sector and market confirmation, momentum health and remaining continuation path.
Candidate source families:
- Official exchange cash-market price/volume/bhavcopy and security-master reports, only after G0 scope and correct product terms are established.
- Official index/sector series for market and sector confirmation.
- Intraday VWAP and acceleration require an explicitly identified lawful intraday dataset; EOD data cannot be treated as an intraday substitute.
Acceptance fields: session calendar, exact bar cadence/timezone, OHLCV definitions, VWAP inputs, corporate-action adjustment policy, RVOL lookback, liquidity/circuit rules, symbol/series/ISIN PIT mapping, raw receipt/SHA/gzip/schema, and complete historical coverage. No C mapping accepted.

### Engine D — Stress-Divergence / Resilience
Recovered lens items: market/sector stress, stock response, relative strength, stress absorption, demand persistence, supply exhaustion, volume/delivery quality, fundamental resilience, alpha divergence and recovery/expansion potential.
Candidate source families:
- Official central-bank, treasury and statistical releases for macro/market stress.
- Official exchange index/sector/stock price and volume records for relative response and divergence.
- Company official financial statements/filings for the explicitly defined resilience fields.
- Flow or institutional-position datasets require their own official source, unit, publication-time and vintage evidence; no inferred proxy is accepted.
Acceptance fields: stress variable definition and direction/sign, unit, benchmark, vintage, publication/observation time, aligned sector/stock windows, PIT identity, source coverage and terms. No D mapping accepted.

### Engine E — Cross-Engine Opportunity Preservation / Anti-Miss
Recovered lens items: A–D status, agreement/conflict, dominant positive signal, secondary negative signal, unknown-vs-negative separation, duplicate-shock detection, hard invalidation and opportunity-preservation decision.
Candidate source families:
- Internally generated, immutable A–D candidate/feature/decision/rejection logs.
- Official dated market/sector/issuer records only as the independent matured-outcome evidence attached to each candidate.
Acceptance fields: immutable candidate ID, cutoff timestamp, engine/version identity, all eligible opportunities denominator, decision and reason, rejection/miss records, deduplication key, hard-invalidation event, outcome maturity timestamp and independently reconciled label. No E mapping accepted.

## 4. Common source acceptance checklist
Each candidate source family must pass all of the following before a field mapping can be accepted:
1. Official publisher and exact dataset/report identity verified.
2. Lawful use and retrieval terms verified for the exact research purpose and operation.
3. Exact field name, definition, unit, sign/direction and null semantics documented.
4. Observation, publication, event and retrieval timestamps distinguished; original vintage preserved.
5. Sampling cadence, historical coverage and universe coverage evidenced.
6. PIT symbol/ISIN/series and corporate-action continuity proven for each relevant date.
7. Original bytes, receipt/source URL, byte count, SHA-256, gzip integrity (if compressed), schema, row count and duplicate-key checks independently reproduced.
8. Engine-specific feature/label calculations and chronological leakage-negative tests accepted.
9. Fully matured H+1/H+3/H+5 denominators, misses and target-wise metrics independently reconciled.
10. H+3 State calibration only after at least 50 fully matured observations per State.

## 5. Acceptance status / numerator-denominator
| Acceptance unit | Canonical denominator | Accepted numerator | Status |
|---|---:|---:|---|
| Engine A G2 source coverage | 1 gate | 0 | NOT_ACCEPTED |
| Engine B G2 source coverage | 1 gate | 0 | NOT_ACCEPTED |
| Engine C G2 source coverage | 1 gate | 0 | NOT_ACCEPTED |
| Engine D G2 source coverage | 1 gate | 0 | NOT_ACCEPTED |
| Engine E G2 source coverage | 1 gate | 0 | NOT_ACCEPTED |
| Exact source-to-field rows | NULL | 0 accepted | NOT_ESTABLISHED |
| CORE-672 independently validated calculations | 672 | NULL | NOT_ESTABLISHED |
| H+1/H+3/H+5 predictive outcomes per Engine | NULL | NULL | NOT_ESTABLISHED |
| H+3 State samples | Per-State denominator not enumerated | UNKNOWN | Require ≥50 matured observations per State |

The 0/5 G2 result means no Engine's complete source-coverage gate has been accepted; it does not mean that no candidate source family exists. Candidate source families listed above are research leads, not evidence-backed mappings.

## 6. Dependency and permission boundary
- G0 remains HOLD / issuer approval provenance UNVERIFIED. Do not access restricted NSE datasets or infer that public catalogue visibility grants research permission.
- PIT accepted rows remain 0 in the last reconciled register; no new PIT row is admitted here.
- The earlier Part-110/54 MII receipt/origin/variant/population/cutoff gap remains unresolved; no MII payload was processed in this part.
- Backtest, simulation, replay, derived-output generation, persistence/export and external sharing are not authorized by this inventory.
- V11.4, V11.3 Replay, GCR and IPO-PLX remain separate.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and CORE-672 (56×12) unchanged.

## 7. Part-110/77 outcome and next action
- Completed: engine-specific source-family requirement inventory and a common evidence acceptance checklist.
- New G2 PASS: 0/5. No gate promoted.
- Next highest-impact action: recover the exact 672-row A-base inventory and 3,360-row crosswalk into an accessible controlled analysis context; classify only explicit source/field semantics already present in original text. Any unspecified field remains NOT_ESTABLISHED. Then pursue official/free source verification only where terms and G0 permit.
- Main/Research ledger divergence remains HOLD; no merge, no main-ledger write.
- No code edit, data download, raw processing, hash calculation, gzip/schema test, PIT join, unit test, workflow dispatch, simulation, backtest, external contact, export, merge or production change.
- Spend: INR 0.

Decision:
PART77_ENGINE_SOURCE_FAMILY_INVENTORY_COMPLETE__G2_0_OF_5__NO_FIELD_MAPPING_PROMOTED__PIT_0__G0_HOLD__NO_BACKTEST_NO_DATA_NO_PRODUCTION_CHANGE__INR0
