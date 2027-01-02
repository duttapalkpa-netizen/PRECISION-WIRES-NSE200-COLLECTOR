# PART-111/84 — Early Momentum / Pre-breakout diagnostic
Date 2027-01-02; ₹0; offline retained Run #553 only.

Source integrity: retained ZIP 61,? bytes; source archive SHA verified in local QA artifact. Universe 259,326 rows; panel 510,916 rows; corrected label rows 259,326; 200 cutoffs. Last 30 cutoffs held out.

Pre-specified rules (as-of-cutoff only): PREBREAKOUT = RVOL20>=1.2, Close>EMA20>EMA50, close 0–3% below prior 20-session high, prior 5-session range/prior 20-session range<=0.65. VOLUME_COMPRESSION = RVOL20>=1.5 and compression<=0.65. EARLY_PRESSURE = RVOL20>=1.2, Close>EMA20>EMA50, close location>=0.65, close 0–5% below prior 20-session high. No threshold tuning; no outsider fill; top 30 within exact eligible family.

Eligibility on last 30 cutoffs: PREBREAKOUT 27/30 (min 17); VOLUME_COMPRESSION 30/30 (min 335); EARLY_PRESSURE 25/30 (min 16).

Primary +2/+5 matched cells: 18; positive deltas 1, negative 17, zero 0; mean precision delta -15.132 pp, median -17.570 pp. PREBREAKOUT and EARLY_PRESSURE were materially weaker than frozen baseline; VOLUME_COMPRESSION was near baseline with mixed small differences. No robust early-signal improvement established. Full detailed CSV/QA/manifest remain in the accompanying local artifact bundle.

Limitations: daily bars cannot establish intraday lead time; retrospective only; G0 BLOCKED; PIT identity NOT PROVEN; prospective detection NOT PROVEN. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2, and separate GCR unchanged.
