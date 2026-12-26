# PRECISION-WIRES V11.3 — Research Verification 109 / Part-25
Date: 2026-12-26 (Asia/Kolkata)
Priority: 100/100 — minimum-cohort PIT Decision Ledger construction
Mode: HIGH-IMPACT EVIDENCE-FIRST; evidence-only; INR 0.

## Decision
PART25_MINIMUM_COHORT_EVIDENCE_LEDGER_CONSTRUCTED__FOUR_MII_PAYLOAD_HASHES_AND_EQ_IDENTITY_PRESENCE_REUSED_PASS__OFFICIAL_POPULATION_PROVENANCE_UNKNOWN__DATE_SERIES_CROSSWALK_UNRESOLVED__PIT_BLOCKED__NO_BACKTEST

## 1. Mandatory preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch main; visibility PUBLIC.
- Main Master Continuity Ledger read-back blob SHA-1 before Part-25: 5e25522dbf113d5e017d180e028d523c88b3d411.
- Latest main commit before Part-25: 8876e5533a0b436c21958923573b003049fb81af.
- Part-109/16 four-payload integrity and identity evidence, Part-109/22 minimum-cohort reconciliation, Part-109/23 policy gate and Part-108/24 official MII field-boundary evidence reused.
- No raw file download, decompression, rehash, reparse, scraping, endpoint probing, workflow dispatch, simulation or backtest performed. No previous PASS task repeated.

## 2. Minimum cohort and retained payload evidence
Two identity anchors are carried forward:
- SHUKRAMED — ISIN INE551C01044.
- BRAHMVIRAT — ISIN INE467D01017.

Four retained MII payload records are reused from Part-109/16 and Part-107/91. Their SHA-256 values below are historical verified evidence, not recomputed in Part-25.

| Date | Empirical payload | Bytes | Rows | SHA-256 | Integrity |
|---|---|---:|---:|---|---|
| 2026-11-19 | smaller | 1,284,829 | 38,487 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 | PASS_REUSED |
| 2026-11-19 | larger | 1,563,770 | 48,144 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def | PASS_REUSED |
| 2026-11-20 | smaller | 1,284,571 | 38,495 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d | PASS_REUSED |
| 2026-11-20 | larger | 1,564,844 | 48,153 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d | PASS_REUSED |

Part-109/16 records both cohort EQ+ISIN tuples as present in all four payloads:
- SHUKRAMED / INE551C01044 / EQ: PASS_REUSED 4/4.
- BRAHMVIRAT / INE467D01017 / EQ: PASS_REUSED 4/4; BE remains a separate series and is not coerced to EQ.

This is payload identity-tuple presence only. It does not establish the official MII report population, effective-date validity, active/eligible status, tradability, or PIT admission.

## 3. Decision Ledger matrix — 8 explicit evidence cells
Each payload is crossed with both cohort anchors. These eight rows are an evidence register, not eight admitted PIT rows.

| Date / payload | Cohort | MII EQ+ISIN presence | Official population receipt | Date/series crosswalk | PIT |
|---|---|---|---|---|---|
| 19-Nov smaller | SHUKRAMED / INE551C01044 | PASS_REUSED | UNKNOWN | UNKNOWN: CM symbol was SHUKRAPHAR; change effective 20-Nov | BLOCKED |
| 19-Nov smaller | BRAHMVIRAT / INE467D01017 | PASS_REUSED | UNKNOWN | UNKNOWN: CM series BE; MII EQ binding unresolved | BLOCKED |
| 19-Nov larger | SHUKRAMED / INE551C01044 | PASS_REUSED | UNKNOWN | UNKNOWN: CM symbol was SHUKRAPHAR; change effective 20-Nov | BLOCKED |
| 19-Nov larger | BRAHMVIRAT / INE467D01017 | PASS_REUSED | UNKNOWN | UNKNOWN: CM series BE; MII EQ binding unresolved | BLOCKED |
| 20-Nov smaller | SHUKRAMED / INE551C01044 | PASS_REUSED | UNKNOWN | CM symbol/ISIN EQ anchor corroborated; population-specific PIT still blocked | BLOCKED |
| 20-Nov smaller | BRAHMVIRAT / INE467D01017 | PASS_REUSED | UNKNOWN | UNKNOWN: CM series BE; MII EQ binding unresolved | BLOCKED |
| 20-Nov larger | SHUKRAMED / INE551C01044 | PASS_REUSED | UNKNOWN | CM symbol/ISIN EQ anchor corroborated; population-specific PIT still blocked | BLOCKED |
| 20-Nov larger | BRAHMVIRAT / INE467D01017 | PASS_REUSED | UNKNOWN | UNKNOWN: CM series BE; MII EQ binding unresolved | BLOCKED |

The official NSE report labels distinguish “NSE Listed securities” and “NSE Listed and BSE Exclusive securities”. The retained payloads have no contemporaneous report-card label receipt, response metadata or unique official download URL binding each payload to one of those populations. Smaller/larger payload size, row count or status distribution is not accepted as a population mapping.

## 4. Field and governance gates
- Official MII PrtdToTrad=2 BSE-exclusive/alternative-venue meaning: PASS_REUSED, narrow scope only.
- Generic MII PrtdToTrad 0/1: UNKNOWN.
- MII DelFlg Y/N: UNKNOWN.
- Effective-date semantics and complete MII status codebook: UNKNOWN.
- SHUKRAMED 19-Nov MII symbol vs CM pre-effective SHUKRAPHAR: cross-family date reconciliation UNKNOWN; do not silently normalize.
- BRAHMVIRAT MII EQ vs CM BE: series reconciliation UNKNOWN; no BE→EQ coercion.
- Official per-payload MII population provenance: UNKNOWN.
- Project-specific permission for systematic collection and simulation/backtest use: BLOCKED_NOT_ESTABLISHED, per Part-109/23.
- PIT active/eligible accepted rows: 0.
- Historical per-session ISIN continuity accepted: 0.
- G0: BLOCKED_NOT_ESTABLISHED.
- Backtest: NOT_RUN.

## 5. Acceptance summary
PASS / PASS_REUSED:
- Current repository and Master Ledger preflight.
- Prior four payload byte-integrity, GZIP/schema/composite-key QA (reused only).
- Two EQ+ISIN identity tuple presences across the four empirical payloads (reused only).
- Eight-cell evidence register constructed with explicit non-admission statuses.
- Evidence-family separation and fail-closed UNKNOWN/BLOCKED logic preserved.

UNKNOWN:
- Official MII population for each of four retained payloads.
- Date-valid SHUKRAMED cross-family symbol reconciliation on 19-Nov.
- BRAHMVIRAT MII-vs-CM series reconciliation.
- Generic PrtdToTrad 0/1 and MII DelFlg Y/N semantics.
- Effective-date/status codebook completeness.

BLOCKED:
- Date × population PIT admission for all eight evidence cells.
- Full-universe PIT and historical per-session ISIN admission.
- G0 and any NSE-dependent simulation/backtest.

## 6. Exact scope, no-repeat and invariants
This part constructs a decision register from existing verified evidence; it does not claim new raw-source acquisition or new raw-byte SHA-256 computation. Part-109/16 SHA-256 values are reused verbatim. No unverified file receipt, report variant, symbol mapping or status meaning is invented.

No NSE download, scraping, automated collection, raw processing, rehash, external contact, institutional application, simulation, backtest, workflow dispatch, production edit, merge or spend.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Next highest-impact action
Only if original retained contemporaneous All Reports receipts/response metadata already exist in the user's authorized records, reconcile each exact payload to its official population without downloading or reconstructing labels. Otherwise preserve population provenance UNKNOWN. Obtain independently admissible official MII-specific field/effective-date documentation before any PIT row admission. Do not run a backtest unless the user separately approves it and the data-use gate is independently resolved.
