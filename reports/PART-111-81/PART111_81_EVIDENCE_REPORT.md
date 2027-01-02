# PRECISION-WIRES V11.3 — PART-111/81
Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0
Workstream: Signal-family eligibility integrity and matched-budget re-audit

## 1. Preflight and hard gates
- Main Continuity Ledger `main` blob SHA-1: `92a3862099ed25c23267b5158388dfd802251fec`; latest reconciled entry remains PART-111/64. PART-111/65–80 remain unreconciled into `main`.
- G0 `config/permissions/nse_research_permission.json` blob SHA-1: `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`; approval provenance `UNVERIFIED`; no authorized entity, dataset, purpose, retrieval mode or workflow scope.
- Reused only retained Run #553 and corrected forward-label-v2. No new NSE retrieval, external contact, workflow dispatch, trade replay, production edit or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

## 2. New high-impact finding: family eligibility underfill
The PART-111/80 selector sorted all rows by a Boolean family-membership flag and then took 30 rows. Where fewer than 30 rows satisfied a family definition, non-members were silently added to fill the shortlist. That makes those observations not pure family candidates and contaminates training family selection.

Corrected eligibility census across 100 cutoff dates:
| Signal family | Cutoffs with fewer than 30 eligible names | Average eligible names |
|---|---:|---:|
| BREAKOUT_20D | 10/100 | 91.21 |
| PREBREAKOUT | 4/100 | 97.49 |
| TRIPLE_CONFIRMATION | 30/100 | 47.25 |
| Other four families | 0/100 | see CSV |

The corrected rule selects only actual family members, up to 30 per cutoff. If a family has fewer than 30 eligible names, it does not add non-members. The baseline is matched to the actual selected count per cutoff. This prevents a false fixed-30 claim where a family cannot supply 30 names.

## 3. Frozen training selection and holdout coverage
The first 70 chronological cutoffs were used to select one family per regime using mean precision delta over +2% and +5% at H+1/H+3/H+5. The last 30 cutoffs remained holdout-only.

| Regime | Selected family | Corrected training mean Δ precision |
|---|---|---:|
| BROAD_RISK_OFF | RVOL_SIGNAL | -0.178 pp |
| BROAD_RISK_ON | RVOL_SIGNAL | +0.449 pp |
| MIXED_BREADTH | TRIPLE_CONFIRMATION | +0.588 pp |

For the three selected families, holdout coverage was 30/30 cutoffs in each regime with at least 30 eligible names in every holdout cutoff. Average eligible counts: Risk-Off 682.31, Risk-On 886.70, Mixed 58.00. Thus the corrected eligibility rule did not underfill the selected family on the final 30-cutoff holdout, though it changes the mixed-regime training score and corrects training-set membership.

The previous PART-111/80 report recorded +0.819 pp for the Mixed regime training mean. The corrected value is +0.588 pp, a reduction of 0.231 percentage points (28.2% relative to the earlier reported uplift). This is a methodology correction, not a new predictive improvement.

## 4. Corrected holdout results — matched candidate budget
| Target | Horizon | Family precision | Matched baseline precision | Δ precision (pp) | Δ TP | Δ FP | Recovered matched-baseline misses |
|---|---|---:|---:|---:|---:|---:|---:|
| +2% | H+1 | 64.63% | 66.74% | -2.113 | -19 | +19 | 94 |
| +2% | H+3 | 78.29% | 79.40% | -1.105 | -13 | +9 | 124 |
| +2% | H+5 | 83.01% | 83.65% | -0.640 | -9 | +5 | 130 |
| +5% | H+1 | 23.36% | 24.69% | -1.335 | -12 | +12 | 30 |
| +5% | H+3 | 43.98% | 45.91% | -1.931 | -19 | +15 | 60 |
| +5% | H+5 | 52.21% | 54.11% | -1.907 | -19 | +15 | 71 |

Corrected eligibility leaves 0/6 positive precision deltas in the primary +2%/+5% holdout cells. Recovery counts do not imply net improvement: precision falls while false positives rise in each +5% horizon.

## 5. Acceptance
- Source integrity and exact joins: PASS_DIAGNOSTIC.
- Family eligibility correction and coverage census: PASS_DIAGNOSTIC.
- Matched-budget holdout calculation: PASS_DIAGNOSTIC.
- +2%–5% predictive improvement: NOT ACHIEVED / HOLD.
- Prospective detection capability: NOT PROVEN.
- PIT Identity: NOT PROVEN.
- G0: BLOCKED / approval provenance UNVERIFIED.
- Production: UNCHANGED.

## 6. Artifacts
See `PART111_81_HASH_MANIFEST.json` for byte counts and SHA-256 values. The Python audit script reproduces the CSV and QA outputs from the retained Run #553 ZIP and corrected label file.