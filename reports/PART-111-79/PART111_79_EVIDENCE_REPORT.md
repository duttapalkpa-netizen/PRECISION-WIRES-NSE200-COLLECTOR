# PRECISION-WIRES V11.3 — PART-111/79
Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0
## Objective
Regime-stratified candidate recovery and false-positive / missed-winner audit using retained Run #553 and corrected forward-label-v2. No new NSE retrieval.

## Preflight and hard gates
- Main Continuity Ledger main blob: `92a3862099ed25c23267b5158388dfd802251fec`; latest recorded PART remains 111/64, so PART-111/65–78 are not reconciled into main.
- G0 `config/permissions/nse_research_permission.json`: `BLOCKED`; blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`; approval provenance `UNVERIFIED`; authorized scopes empty.
- Run #553 artifact #17138800063 was re-downloaded read-only; no external collection, workflow dispatch, production edit, trade replay or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2 and GCR unchanged.

## Source integrity and joins
- Run #553 ZIP: 63733200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP member test PASS.
- Daily panel: 510,916 rows; universe: 259,326 cutoff-symbol rows; corrected labels: 259,326; cutoffs: 100.
- Universe/label keys one-to-one; baseline and VPS each select exactly 30 candidates per cutoff (3,000 total).
- Corrected labels are high-touch historical outcomes, not executable P&L; PIT identity remains NOT PROVEN.

## Regime definition and no-lookahead controls
- Regime is a descriptive cross-sectional breadth proxy computed from each cutoff-day EQ panel: BROAD_RISK_ON ≥55% advancers; BROAD_RISK_OFF ≤45%; otherwise MIXED_BREADTH.
- All candidate features use data available through cutoff only. Volume and 20-session-high reference windows are shifted to exclude the cutoff bar; no future label enters VPS score.
- VPS score retains the Part-78 weights: 30% volume percentile, 35% average of 5/20-session return percentiles, 35% close/prior-20-session-high percentile. Fixed Top-30 per cutoff.
- The 55%/45% breadth bands are explicit diagnostic conventions, not trained or validated market-state boundaries.

## Regime census
| REGIME         |   cutoffs |   mean_advance_share |   min_advance_share |   max_advance_share |   universe_rows |   baseline_candidates |   VPS_candidates |
|:---------------|----------:|---------------------:|--------------------:|--------------------:|----------------:|----------------------:|-----------------:|
| BROAD_RISK_OFF |        51 |             0.323121 |            0.104812 |            0.44859  |          132523 |                  1530 |             1530 |
| BROAD_RISK_ON  |        29 |             0.637273 |            0.551292 |            0.794816 |           75547 |                   870 |              870 |
| MIXED_BREADTH  |        20 |             0.48986  |            0.451855 |            0.538102 |           51256 |                   600 |              600 |

## Fixed-budget candidate overlap
| regime         |   baseline_candidates |   VPS_candidates |   overlap |   overlap_pct |
|:---------------|----------------------:|-----------------:|----------:|--------------:|
| BROAD_RISK_OFF |                  1530 |             1530 |         0 |             0 |
| BROAD_RISK_ON  |                   870 |              870 |         0 |             0 |
| MIXED_BREADTH  |                   600 |              600 |         0 |             0 |

## Recovery deltas: +2% and +5%
| regime         |   target_pct | horizon   |   baseline_TP |   VPS_TP |   delta_TP |   baseline_FP |   VPS_FP |   delta_FP |   delta_precision_pp |   baseline_missed_winners |   recovered_baseline_misses |   recovered_share_pct |
|:---------------|-------------:|:----------|--------------:|---------:|-----------:|--------------:|---------:|-----------:|---------------------:|--------------------------:|----------------------------:|----------------------:|
| BROAD_RISK_OFF |            2 | H+1       |          1005 |      961 |        -44 |           524 |      561 |         37 |           -2.58863   |                     52177 |                         961 |               1.84181 |
| BROAD_RISK_OFF |            5 | H+1       |           377 |      452 |         75 |          1152 |     1070 |        -82 |            5.04113   |                     11089 |                         452 |               4.07611 |
| BROAD_RISK_OFF |            2 | H+3       |          1168 |     1110 |        -58 |           351 |      349 |         -2 |           -0.813186  |                     77323 |                        1110 |               1.43554 |
| BROAD_RISK_OFF |            5 | H+3       |           655 |      676 |         21 |           864 |      783 |        -81 |            3.21263   |                     28254 |                         676 |               2.39258 |
| BROAD_RISK_OFF |            2 | H+5       |          1246 |     1103 |       -143 |           268 |      292 |         24 |           -3.23045   |                     86894 |                        1103 |               1.26936 |
| BROAD_RISK_OFF |            5 | H+5       |           787 |      724 |        -63 |           727 |      671 |        -56 |           -0.0818644 |                     39231 |                         724 |               1.84548 |
| BROAD_RISK_ON  |            2 | H+1       |           551 |      519 |        -32 |           318 |      344 |         26 |           -3.26716   |                     30761 |                         519 |               1.6872  |
| BROAD_RISK_ON  |            5 | H+1       |           182 |      238 |         56 |           687 |      625 |        -62 |            6.6346    |                      7209 |                         238 |               3.30143 |
| BROAD_RISK_ON  |            2 | H+3       |           666 |      618 |        -48 |           196 |      214 |         18 |           -2.98333   |                     45496 |                         618 |               1.35836 |
| BROAD_RISK_ON  |            5 | H+3       |           343 |      367 |         24 |           519 |      465 |        -54 |            4.31939   |                     18935 |                         367 |               1.93821 |
| BROAD_RISK_ON  |            2 | H+5       |           700 |      634 |        -66 |           158 |      170 |         12 |           -2.72936   |                     51603 |                         634 |               1.22861 |
| BROAD_RISK_ON  |            5 | H+5       |           416 |      411 |         -5 |           442 |      393 |        -49 |            2.63455   |                     26119 |                         411 |               1.57357 |
| MIXED_BREADTH  |            2 | H+1       |           386 |      420 |         34 |           213 |      176 |        -37 |            6.02906   |                     19672 |                         420 |               2.13501 |
| MIXED_BREADTH  |            5 | H+1       |           136 |      191 |         55 |           463 |      405 |        -58 |            9.34247   |                      4274 |                         191 |               4.46888 |
| MIXED_BREADTH  |            2 | H+3       |           455 |      455 |          0 |           142 |      109 |        -33 |            4.45935   |                     29084 |                         455 |               1.56443 |
| MIXED_BREADTH  |            5 | H+3       |           231 |      286 |         55 |           366 |      278 |        -88 |           12.0158    |                     10853 |                         286 |               2.63522 |
| MIXED_BREADTH  |            2 | H+5       |           483 |      454 |        -29 |           113 |       89 |        -24 |            2.56931   |                     32693 |                         454 |               1.38868 |
| MIXED_BREADTH  |            5 | H+5       |           284 |      301 |         17 |           312 |      242 |        -70 |            7.78177   |                     14946 |                         301 |               2.01392 |

## Signal-family by regime and temporal period fixed-30 results
| regime         | period   | signal_family            |   target_pct | horizon   |   TP |   FP |   precision_pct |   delta_TP |   delta_precision_pp |   recovered_baseline_misses |
|:---------------|:---------|:-------------------------|-------------:|:----------|-----:|-----:|----------------:|-----------:|---------------------:|----------------------------:|
| BROAD_RISK_OFF | FIRST70  | RVOL_SIGNAL              |            2 | H+1       |  685 |  365 |        65.2381  |          0 |            0         |                          31 |
| BROAD_RISK_OFF | FIRST70  | RVOL_SIGNAL              |            5 | H+1       |  254 |  796 |        24.1905  |         -4 |           -0.380952  |                           7 |
| BROAD_RISK_OFF | FIRST70  | RVOL_SIGNAL              |            2 | H+3       |  798 |  247 |        76.3636  |          2 |            0.118426  |                          37 |
| BROAD_RISK_OFF | FIRST70  | RVOL_SIGNAL              |            5 | H+3       |  427 |  618 |        40.8612  |         -1 |           -0.134925  |                          18 |
| BROAD_RISK_OFF | FIRST70  | RVOL_SIGNAL              |            2 | H+5       |  855 |  186 |        82.1326  |          0 |            0         |                          39 |
| BROAD_RISK_OFF | FIRST70  | RVOL_SIGNAL              |            5 | H+5       |  522 |  519 |        50.1441  |         -7 |           -0.67243   |                          18 |
| BROAD_RISK_OFF | LAST30   | RVOL_SIGNAL              |            2 | H+1       |  322 |  157 |        67.2234  |          2 |            0.417537  |                          18 |
| BROAD_RISK_OFF | LAST30   | RVOL_SIGNAL              |            5 | H+1       |  117 |  362 |        24.4259  |         -2 |           -0.417537  |                           7 |
| BROAD_RISK_OFF | LAST30   | RVOL_SIGNAL              |            2 | H+3       |  372 |  103 |        78.3158  |          0 |            0         |                          20 |
| BROAD_RISK_OFF | LAST30   | RVOL_SIGNAL              |            5 | H+3       |  221 |  254 |        46.5263  |         -6 |           -1.26316   |                          11 |
| BROAD_RISK_OFF | LAST30   | RVOL_SIGNAL              |            2 | H+5       |  392 |   81 |        82.8753  |          1 |            0.211416  |                          21 |
| BROAD_RISK_OFF | LAST30   | RVOL_SIGNAL              |            5 | H+5       |  254 |  219 |        53.6998  |         -4 |           -0.845666  |                          13 |
| BROAD_RISK_ON  | FIRST70  | RVOL_SIGNAL              |            2 | H+1       |  354 |  214 |        62.3239  |          3 |            0.636773  |                          31 |
| BROAD_RISK_ON  | FIRST70  | RVOL_SIGNAL              |            5 | H+1       |  109 |  459 |        19.1901  |          0 |            0.0337261 |                           8 |
| BROAD_RISK_ON  | FIRST70  | RVOL_SIGNAL              |            2 | H+3       |  428 |  135 |        76.0213  |          2 |            0.489399  |                          39 |
| BROAD_RISK_ON  | FIRST70  | RVOL_SIGNAL              |            5 | H+3       |  217 |  346 |        38.5435  |          3 |            0.600254  |                          18 |
| BROAD_RISK_ON  | FIRST70  | RVOL_SIGNAL              |            2 | H+5       |  450 |  112 |        80.0712  |          2 |            0.497462  |                          40 |
| BROAD_RISK_ON  | FIRST70  | RVOL_SIGNAL              |            5 | H+5       |  259 |  303 |        46.0854  |          2 |            0.437097  |                          23 |
| BROAD_RISK_ON  | LAST30   | RVOL_SIGNAL              |            2 | H+1       |  198 |  102 |        66       |         -2 |           -0.666667  |                          15 |
| BROAD_RISK_ON  | LAST30   | RVOL_SIGNAL              |            5 | H+1       |   74 |  226 |        24.6667  |          1 |            0.333333  |                           4 |
| BROAD_RISK_ON  | LAST30   | RVOL_SIGNAL              |            2 | H+3       |  237 |   61 |        79.5302  |         -3 |           -1.00671   |                          17 |
| BROAD_RISK_ON  | LAST30   | RVOL_SIGNAL              |            5 | H+3       |  128 |  170 |        42.953   |         -1 |           -0.33557   |                           7 |
| BROAD_RISK_ON  | LAST30   | RVOL_SIGNAL              |            2 | H+5       |  252 |   44 |        85.1351  |          0 |           -0.288594  |                          20 |
| BROAD_RISK_ON  | LAST30   | RVOL_SIGNAL              |            5 | H+5       |  159 |  137 |        53.7162  |          0 |           -0.182089  |                          10 |
| MIXED_BREADTH  | FIRST70  | RVOL_SIGNAL              |            2 | H+1       |  303 |  176 |        63.2568  |         -3 |           -0.626305  |                          17 |
| MIXED_BREADTH  | FIRST70  | RVOL_SIGNAL              |            5 | H+1       |  105 |  374 |        21.9207  |         -1 |           -0.208768  |                           5 |
| MIXED_BREADTH  | FIRST70  | RVOL_SIGNAL              |            2 | H+3       |  358 |  119 |        75.0524  |          0 |            0         |                          20 |
| MIXED_BREADTH  | FIRST70  | RVOL_SIGNAL              |            5 | H+3       |  174 |  303 |        36.478   |         -3 |           -0.628931  |                          10 |
| MIXED_BREADTH  | FIRST70  | RVOL_SIGNAL              |            2 | H+5       |  386 |   91 |        80.9224  |          2 |            0.419287  |                          24 |
| MIXED_BREADTH  | FIRST70  | RVOL_SIGNAL              |            5 | H+5       |  223 |  254 |        46.7505  |          2 |            0.419287  |                          15 |
| MIXED_BREADTH  | LAST30   | RVOL_SIGNAL              |            2 | H+1       |   81 |   39 |        67.5     |          1 |            0.833333  |                           3 |
| MIXED_BREADTH  | LAST30   | RVOL_SIGNAL              |            5 | H+1       |   29 |   91 |        24.1667  |         -1 |           -0.833333  |                           0 |
| MIXED_BREADTH  | LAST30   | RVOL_SIGNAL              |            2 | H+3       |   98 |   22 |        81.6667  |          1 |            0.833333  |                           3 |
| MIXED_BREADTH  | LAST30   | RVOL_SIGNAL              |            5 | H+3       |   53 |   67 |        44.1667  |         -1 |           -0.833333  |                           0 |
| MIXED_BREADTH  | LAST30   | RVOL_SIGNAL              |            2 | H+5       |  100 |   19 |        84.0336  |          1 |            0.840336  |                           3 |
| MIXED_BREADTH  | LAST30   | RVOL_SIGNAL              |            5 | H+5       |   62 |   57 |        52.1008  |         -1 |           -0.840336  |                           1 |
| BROAD_RISK_OFF | FIRST70  | PRICE_STRUCTURE          |            2 | H+1       |  635 |  410 |        60.7656  |        -50 |           -4.47254   |                         613 |
| BROAD_RISK_OFF | FIRST70  | PRICE_STRUCTURE          |            5 | H+1       |  184 |  861 |        17.6077  |        -74 |           -6.96377   |                         174 |
| BROAD_RISK_OFF | FIRST70  | PRICE_STRUCTURE          |            2 | H+3       |  779 |  262 |        74.8319  |        -17 |           -1.41332   |                         754 |
| BROAD_RISK_OFF | FIRST70  | PRICE_STRUCTURE          |            5 | H+3       |  366 |  675 |        35.1585  |        -62 |           -5.83767   |                         354 |
| BROAD_RISK_OFF | FIRST70  | PRICE_STRUCTURE          |            2 | H+5       |  820 |  214 |        79.3037  |        -35 |           -2.82889   |                         795 |
| BROAD_RISK_OFF | FIRST70  | PRICE_STRUCTURE          |            5 | H+5       |  452 |  582 |        43.7137  |        -77 |           -7.10279   |                         436 |
| BROAD_RISK_OFF | LAST30   | PRICE_STRUCTURE          |            2 | H+1       |  273 |  202 |        57.4737  |        -47 |           -9.33216   |                         270 |
| BROAD_RISK_OFF | LAST30   | PRICE_STRUCTURE          |            5 | H+1       |   71 |  404 |        14.9474  |        -48 |           -9.89606   |                          68 |
| BROAD_RISK_OFF | LAST30   | PRICE_STRUCTURE          |            2 | H+3       |  357 |  113 |        75.9574  |        -15 |           -2.35834   |                         354 |
| BROAD_RISK_OFF | LAST30   | PRICE_STRUCTURE          |            5 | H+3       |  153 |  317 |        32.5532  |        -74 |          -15.2363    |                         150 |
| BROAD_RISK_OFF | LAST30   | PRICE_STRUCTURE          |            2 | H+5       |  373 |   94 |        79.8715  |        -18 |           -2.79233   |                         370 |
| BROAD_RISK_OFF | LAST30   | PRICE_STRUCTURE          |            5 | H+5       |  190 |  277 |        40.6852  |        -68 |          -13.8602    |                         187 |
| BROAD_RISK_ON  | FIRST70  | PRICE_STRUCTURE          |            2 | H+1       |  300 |  266 |        53.0035  |        -51 |           -8.68364   |                         291 |
| BROAD_RISK_ON  | FIRST70  | PRICE_STRUCTURE          |            5 | H+1       |   89 |  477 |        15.7244  |        -20 |           -3.43203   |                          86 |
| BROAD_RISK_ON  | FIRST70  | PRICE_STRUCTURE          |            2 | H+3       |  392 |  170 |        69.7509  |        -34 |           -5.78103   |                         380 |
| BROAD_RISK_ON  | FIRST70  | PRICE_STRUCTURE          |            5 | H+3       |  197 |  365 |        35.0534  |        -17 |           -2.88988   |                         193 |
| BROAD_RISK_ON  | FIRST70  | PRICE_STRUCTURE          |            2 | H+5       |  419 |  139 |        75.0896  |        -29 |           -4.48411   |                         407 |
| BROAD_RISK_ON  | FIRST70  | PRICE_STRUCTURE          |            5 | H+5       |  242 |  316 |        43.3692  |        -15 |           -2.27914   |                         237 |
| BROAD_RISK_ON  | LAST30   | PRICE_STRUCTURE          |            2 | H+1       |  170 |  126 |        57.4324  |        -30 |           -9.23423   |                         162 |
| BROAD_RISK_ON  | LAST30   | PRICE_STRUCTURE          |            5 | H+1       |   47 |  249 |        15.8784  |        -26 |           -8.45495   |                          43 |
| BROAD_RISK_ON  | LAST30   | PRICE_STRUCTURE          |            2 | H+3       |  215 |   81 |        72.6351  |        -25 |           -7.90178   |                         206 |
| BROAD_RISK_ON  | LAST30   | PRICE_STRUCTURE          |            5 | H+3       |   99 |  197 |        33.4459  |        -30 |           -9.84264   |                          95 |
| BROAD_RISK_ON  | LAST30   | PRICE_STRUCTURE          |            2 | H+5       |  227 |   68 |        76.9492  |        -25 |           -8.47458   |                         218 |
| BROAD_RISK_ON  | LAST30   | PRICE_STRUCTURE          |            5 | H+5       |  117 |  178 |        39.661   |        -42 |          -14.2373    |                         113 |
| MIXED_BREADTH  | FIRST70  | PRICE_STRUCTURE          |            2 | H+1       |  293 |  183 |        61.5546  |        -13 |           -2.32847   |                         279 |
| MIXED_BREADTH  | FIRST70  | PRICE_STRUCTURE          |            5 | H+1       |  102 |  374 |        21.4286  |         -4 |           -0.700865  |                          96 |
| MIXED_BREADTH  | FIRST70  | PRICE_STRUCTURE          |            2 | H+3       |  348 |  121 |        74.2004  |        -10 |           -0.851984  |                         333 |
| MIXED_BREADTH  | FIRST70  | PRICE_STRUCTURE          |            5 | H+3       |  193 |  276 |        41.1514  |         16 |            4.04447   |                         183 |
| MIXED_BREADTH  | FIRST70  | PRICE_STRUCTURE          |            2 | H+5       |  366 |   98 |        78.8793  |        -18 |           -1.62383   |                         351 |
| MIXED_BREADTH  | FIRST70  | PRICE_STRUCTURE          |            5 | H+5       |  220 |  244 |        47.4138  |         -1 |            1.08256   |                         210 |
| MIXED_BREADTH  | LAST30   | PRICE_STRUCTURE          |            2 | H+1       |   65 |   54 |        54.6218  |        -15 |          -12.0448    |                          65 |
| MIXED_BREADTH  | LAST30   | PRICE_STRUCTURE          |            5 | H+1       |   18 |  101 |        15.1261  |        -12 |           -9.87395   |                          18 |
| MIXED_BREADTH  | LAST30   | PRICE_STRUCTURE          |            2 | H+3       |   83 |   36 |        69.7479  |        -14 |          -11.0854    |                          83 |
| MIXED_BREADTH  | LAST30   | PRICE_STRUCTURE          |            5 | H+3       |   42 |   77 |        35.2941  |        -12 |           -9.70588   |                          42 |
| MIXED_BREADTH  | LAST30   | PRICE_STRUCTURE          |            2 | H+5       |   91 |   28 |        76.4706  |         -8 |           -6.72269   |                          91 |
| MIXED_BREADTH  | LAST30   | PRICE_STRUCTURE          |            5 | H+5       |   52 |   67 |        43.6975  |        -11 |           -9.2437    |                          52 |
| BROAD_RISK_OFF | FIRST70  | BREAKOUT_20D             |            2 | H+1       |  623 |  425 |        59.4466  |        -62 |           -5.79153   |                         538 |
| BROAD_RISK_OFF | FIRST70  | BREAKOUT_20D             |            5 | H+1       |  268 |  780 |        25.5725  |         10 |            1.00109   |                         233 |
| BROAD_RISK_OFF | FIRST70  | BREAKOUT_20D             |            2 | H+3       |  732 |  290 |        71.6243  |        -64 |           -4.62094   |                         630 |
| BROAD_RISK_OFF | FIRST70  | BREAKOUT_20D             |            5 | H+3       |  414 |  608 |        40.5088  |        -14 |           -0.487362  |                         354 |
| BROAD_RISK_OFF | FIRST70  | BREAKOUT_20D             |            2 | H+5       |  737 |  257 |        74.1449  |       -118 |           -7.9877    |                         629 |
| BROAD_RISK_OFF | FIRST70  | BREAKOUT_20D             |            5 | H+5       |  472 |  522 |        47.4849  |        -57 |           -3.33161   |                         400 |
| BROAD_RISK_OFF | LAST30   | BREAKOUT_20D             |            2 | H+1       |  234 |  245 |        48.8518  |        -86 |          -17.9541    |                         192 |
| BROAD_RISK_OFF | LAST30   | BREAKOUT_20D             |            5 | H+1       |   94 |  385 |        19.6242  |        -25 |           -5.21921   |                          80 |
| BROAD_RISK_OFF | LAST30   | BREAKOUT_20D             |            2 | H+3       |  320 |  153 |        67.6533  |        -52 |          -10.6625    |                         271 |
| BROAD_RISK_OFF | LAST30   | BREAKOUT_20D             |            5 | H+3       |  172 |  301 |        36.3636  |        -55 |          -11.4258    |                         143 |
| BROAD_RISK_OFF | LAST30   | BREAKOUT_20D             |            2 | H+5       |  333 |  133 |        71.4592  |        -58 |          -11.2046    |                         284 |
| BROAD_RISK_OFF | LAST30   | BREAKOUT_20D             |            5 | H+5       |  193 |  273 |        41.4163  |        -65 |          -13.1291    |                         163 |
| BROAD_RISK_ON  | FIRST70  | BREAKOUT_20D             |            2 | H+1       |  302 |  267 |        53.0756  |        -49 |           -8.6116    |                         293 |
| BROAD_RISK_ON  | FIRST70  | BREAKOUT_20D             |            5 | H+1       |  109 |  460 |        19.1564  |          0 |            0         |                         107 |
| BROAD_RISK_ON  | FIRST70  | BREAKOUT_20D             |            2 | H+3       |  380 |  180 |        67.8571  |        -46 |           -7.67477   |                         370 |
| BROAD_RISK_ON  | FIRST70  | BREAKOUT_20D             |            5 | H+3       |  199 |  361 |        35.5357  |        -15 |           -2.40755   |                         193 |
| BROAD_RISK_ON  | FIRST70  | BREAKOUT_20D             |            2 | H+5       |  399 |  152 |        72.4138  |        -49 |           -7.15992   |                         389 |
| BROAD_RISK_ON  | FIRST70  | BREAKOUT_20D             |            5 | H+5       |  243 |  308 |        44.1016  |        -14 |           -1.54668   |                         237 |
| BROAD_RISK_ON  | LAST30   | BREAKOUT_20D             |            2 | H+1       |  139 |  158 |        46.8013  |        -61 |          -19.8653    |                         139 |
| BROAD_RISK_ON  | LAST30   | BREAKOUT_20D             |            5 | H+1       |   42 |  255 |        14.1414  |        -31 |          -10.1919    |                          42 |
| BROAD_RISK_ON  | LAST30   | BREAKOUT_20D             |            2 | H+3       |  193 |  102 |        65.4237  |        -47 |          -15.1132    |                         193 |
| BROAD_RISK_ON  | LAST30   | BREAKOUT_20D             |            5 | H+3       |   91 |  204 |        30.8475  |        -38 |          -12.4411    |                          91 |
| BROAD_RISK_ON  | LAST30   | BREAKOUT_20D             |            2 | H+5       |  207 |   85 |        70.8904  |        -45 |          -14.5333    |                         207 |
| BROAD_RISK_ON  | LAST30   | BREAKOUT_20D             |            5 | H+5       |  119 |  173 |        40.7534  |        -40 |          -13.1449    |                         119 |
| MIXED_BREADTH  | FIRST70  | BREAKOUT_20D             |            2 | H+1       |  286 |  193 |        59.7077  |        -20 |           -4.17537   |                         286 |
| MIXED_BREADTH  | FIRST70  | BREAKOUT_20D             |            5 | H+1       |  116 |  363 |        24.2171  |         10 |            2.08768   |                         116 |
| MIXED_BREADTH  | FIRST70  | BREAKOUT_20D             |            2 | H+3       |  336 |  135 |        71.3376  |        -22 |           -3.71483   |                         336 |
| MIXED_BREADTH  | FIRST70  | BREAKOUT_20D             |            5 | H+3       |  194 |  277 |        41.189   |         17 |            4.08204   |                         194 |
| MIXED_BREADTH  | FIRST70  | BREAKOUT_20D             |            2 | H+5       |  347 |  114 |        75.2711  |        -37 |           -5.23199   |                         347 |
| MIXED_BREADTH  | FIRST70  | BREAKOUT_20D             |            5 | H+5       |  214 |  247 |        46.4208  |         -7 |            0.0895874 |                         214 |
| MIXED_BREADTH  | LAST30   | BREAKOUT_20D             |            2 | H+1       |   62 |   58 |        51.6667  |        -18 |          -15         |                          62 |
| MIXED_BREADTH  | LAST30   | BREAKOUT_20D             |            5 | H+1       |   19 |  101 |        15.8333  |        -11 |           -9.16667   |                          19 |
| MIXED_BREADTH  | LAST30   | BREAKOUT_20D             |            2 | H+3       |   90 |   29 |        75.6303  |         -7 |           -5.20308   |                          90 |
| MIXED_BREADTH  | LAST30   | BREAKOUT_20D             |            5 | H+3       |   39 |   80 |        32.7731  |        -15 |          -12.2269    |                          39 |
| MIXED_BREADTH  | LAST30   | BREAKOUT_20D             |            2 | H+5       |   89 |   28 |        76.0684  |        -10 |           -7.1249    |                          89 |
| MIXED_BREADTH  | LAST30   | BREAKOUT_20D             |            5 | H+5       |   44 |   73 |        37.6068  |        -19 |          -15.3343    |                          44 |
| BROAD_RISK_OFF | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+1       |  581 |  464 |        55.5981  |       -104 |           -9.64001   |                         561 |
| BROAD_RISK_OFF | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+1       |  208 |  837 |        19.9043  |        -50 |           -4.66712   |                         199 |
| BROAD_RISK_OFF | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+3       |  731 |  305 |        70.5598  |        -65 |           -5.68537   |                         708 |
| BROAD_RISK_OFF | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+3       |  369 |  667 |        35.6178  |        -59 |           -5.37841   |                         359 |
| BROAD_RISK_OFF | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+5       |  777 |  249 |        75.731   |        -78 |           -6.40157   |                         754 |
| BROAD_RISK_OFF | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+5       |  446 |  580 |        43.4698  |        -83 |           -7.34674   |                         432 |
| BROAD_RISK_OFF | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+1       |  254 |  220 |        53.5865  |        -66 |          -13.2193    |                         251 |
| BROAD_RISK_OFF | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+1       |   81 |  393 |        17.0886  |        -38 |           -7.75482   |                          78 |
| BROAD_RISK_OFF | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+3       |  340 |  130 |        72.3404  |        -32 |           -5.97536   |                         337 |
| BROAD_RISK_OFF | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+3       |  150 |  320 |        31.9149  |        -77 |          -15.8746    |                         147 |
| BROAD_RISK_OFF | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+5       |  357 |  111 |        76.2821  |        -34 |           -6.3818    |                         354 |
| BROAD_RISK_OFF | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+5       |  181 |  287 |        38.6752  |        -77 |          -15.8702    |                         178 |
| BROAD_RISK_ON  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+1       |  303 |  264 |        53.4392  |        -48 |           -8.24802   |                         296 |
| BROAD_RISK_ON  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+1       |   94 |  473 |        16.5785  |        -15 |           -2.57793   |                          92 |
| BROAD_RISK_ON  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+3       |  386 |  179 |        68.3186  |        -40 |           -7.21333   |                         377 |
| BROAD_RISK_ON  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+3       |  192 |  373 |        33.9823  |        -22 |           -3.96096   |                         189 |
| BROAD_RISK_ON  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+5       |  410 |  150 |        73.2143  |        -38 |           -6.35943   |                         401 |
| BROAD_RISK_ON  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+5       |  231 |  329 |        41.25    |        -26 |           -4.39831   |                         227 |
| BROAD_RISK_ON  | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+1       |  165 |  132 |        55.5556  |        -35 |          -11.1111    |                         158 |
| BROAD_RISK_ON  | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+1       |   48 |  249 |        16.1616  |        -25 |           -8.17172   |                          45 |
| BROAD_RISK_ON  | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+3       |  214 |   83 |        72.0539  |        -26 |           -8.48304   |                         206 |
| BROAD_RISK_ON  | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+3       |   96 |  201 |        32.3232  |        -33 |          -10.9654    |                          93 |
| BROAD_RISK_ON  | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+5       |  231 |   66 |        77.7778  |        -21 |           -7.64595   |                         223 |
| BROAD_RISK_ON  | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+5       |  122 |  175 |        41.0774  |        -37 |          -12.8209    |                         119 |
| MIXED_BREADTH  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+1       |  295 |  181 |        61.9748  |        -11 |           -1.9083    |                         285 |
| MIXED_BREADTH  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+1       |  114 |  362 |        23.9496  |          8 |            1.82014   |                         110 |
| MIXED_BREADTH  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+3       |  333 |  139 |        70.5508  |        -25 |           -4.50156   |                         322 |
| MIXED_BREADTH  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+3       |  185 |  287 |        39.1949  |          8 |            2.088     |                         178 |
| MIXED_BREADTH  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            2 | H+5       |  357 |  113 |        75.9574  |        -27 |           -4.5457    |                         346 |
| MIXED_BREADTH  | FIRST70  | VOLUME_PLUS_STRUCTURE    |            5 | H+5       |  214 |  256 |        45.5319  |         -7 |           -0.799322  |                         207 |
| MIXED_BREADTH  | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+1       |   49 |   70 |        41.1765  |        -31 |          -25.4902    |                          49 |
| MIXED_BREADTH  | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+1       |   18 |  101 |        15.1261  |        -12 |           -9.87395   |                          18 |
| MIXED_BREADTH  | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+3       |   70 |   48 |        59.322   |        -27 |          -21.5113    |                          70 |
| MIXED_BREADTH  | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+3       |   32 |   86 |        27.1186  |        -22 |          -17.8814    |                          32 |
| MIXED_BREADTH  | LAST30   | VOLUME_PLUS_STRUCTURE    |            2 | H+5       |   78 |   40 |        66.1017  |        -21 |          -17.0916    |                          78 |
| MIXED_BREADTH  | LAST30   | VOLUME_PLUS_STRUCTURE    |            5 | H+5       |   40 |   78 |        33.8983  |        -23 |          -19.0429    |                          40 |
| BROAD_RISK_OFF | FIRST70  | PREBREAKOUT              |            2 | H+1       |  443 |  604 |        42.3114  |       -242 |          -22.9267    |                         439 |
| BROAD_RISK_OFF | FIRST70  | PREBREAKOUT              |            5 | H+1       |  140 |  907 |        13.3715  |       -118 |          -11.1999    |                         138 |
| BROAD_RISK_OFF | FIRST70  | PREBREAKOUT              |            2 | H+3       |  605 |  433 |        58.2852  |       -191 |          -17.96      |                         600 |
| BROAD_RISK_OFF | FIRST70  | PREBREAKOUT              |            5 | H+3       |  275 |  763 |        26.4933  |       -153 |          -14.5029    |                         271 |
| BROAD_RISK_OFF | FIRST70  | PREBREAKOUT              |            2 | H+5       |  670 |  358 |        65.1751  |       -185 |          -16.9575    |                         665 |
| BROAD_RISK_OFF | FIRST70  | PREBREAKOUT              |            5 | H+5       |  355 |  673 |        34.5331  |       -174 |          -16.2834    |                         350 |
| BROAD_RISK_OFF | LAST30   | PREBREAKOUT              |            2 | H+1       |  175 |  304 |        36.5344  |       -145 |          -30.2714    |                         175 |
| BROAD_RISK_OFF | LAST30   | PREBREAKOUT              |            5 | H+1       |   40 |  439 |         8.35073 |        -79 |          -16.4927    |                          40 |
| BROAD_RISK_OFF | LAST30   | PREBREAKOUT              |            2 | H+3       |  269 |  207 |        56.5126  |       -103 |          -21.8032    |                         269 |
| BROAD_RISK_OFF | LAST30   | PREBREAKOUT              |            5 | H+3       |   90 |  386 |        18.9076  |       -137 |          -28.8819    |                          90 |
| BROAD_RISK_OFF | LAST30   | PREBREAKOUT              |            2 | H+5       |  314 |  159 |        66.3848  |        -77 |          -16.2791    |                         314 |
| BROAD_RISK_OFF | LAST30   | PREBREAKOUT              |            5 | H+5       |  125 |  348 |        26.4271  |       -133 |          -28.1184    |                         125 |
| BROAD_RISK_ON  | FIRST70  | PREBREAKOUT              |            2 | H+1       |  245 |  324 |        43.058   |       -106 |          -18.6292    |                         233 |
| BROAD_RISK_ON  | FIRST70  | PREBREAKOUT              |            5 | H+1       |   68 |  501 |        11.9508  |        -41 |           -7.20562   |                          65 |
| BROAD_RISK_ON  | FIRST70  | PREBREAKOUT              |            2 | H+3       |  337 |  231 |        59.331   |        -89 |          -16.2009    |                         321 |
| BROAD_RISK_ON  | FIRST70  | PREBREAKOUT              |            5 | H+3       |  161 |  407 |        28.3451  |        -53 |           -9.59819   |                         152 |
| BROAD_RISK_ON  | FIRST70  | PREBREAKOUT              |            2 | H+5       |  377 |  191 |        66.3732  |        -71 |          -13.2005    |                         361 |
| BROAD_RISK_ON  | FIRST70  | PREBREAKOUT              |            5 | H+5       |  204 |  364 |        35.9155  |        -53 |           -9.73282   |                         193 |
| BROAD_RISK_ON  | LAST30   | PREBREAKOUT              |            2 | H+1       |  121 |  178 |        40.4682  |        -79 |          -26.1984    |                         120 |
| BROAD_RISK_ON  | LAST30   | PREBREAKOUT              |            5 | H+1       |   23 |  276 |         7.69231 |        -50 |          -16.641     |                          23 |
| BROAD_RISK_ON  | LAST30   | PREBREAKOUT              |            2 | H+3       |  178 |  121 |        59.5318  |        -62 |          -21.0051    |                         177 |
| BROAD_RISK_ON  | LAST30   | PREBREAKOUT              |            5 | H+3       |   55 |  244 |        18.3946  |        -74 |          -24.8939    |                          55 |
| BROAD_RISK_ON  | LAST30   | PREBREAKOUT              |            2 | H+5       |  200 |   98 |        67.1141  |        -52 |          -18.3096    |                         199 |
| BROAD_RISK_ON  | LAST30   | PREBREAKOUT              |            5 | H+5       |   87 |  211 |        29.1946  |        -72 |          -24.7037    |                          87 |
| MIXED_BREADTH  | FIRST70  | PREBREAKOUT              |            2 | H+1       |  216 |  262 |        45.1883  |        -90 |          -18.6948    |                         216 |
| MIXED_BREADTH  | FIRST70  | PREBREAKOUT              |            5 | H+1       |   53 |  425 |        11.0879  |        -53 |          -11.0416    |                          53 |
| MIXED_BREADTH  | FIRST70  | PREBREAKOUT              |            2 | H+3       |  281 |  196 |        58.9099  |        -77 |          -16.1426    |                         281 |
| MIXED_BREADTH  | FIRST70  | PREBREAKOUT              |            5 | H+3       |  119 |  358 |        24.9476  |        -58 |          -12.1593    |                         119 |
| MIXED_BREADTH  | FIRST70  | PREBREAKOUT              |            2 | H+5       |  316 |  159 |        66.5263  |        -68 |          -13.9768    |                         316 |
| MIXED_BREADTH  | FIRST70  | PREBREAKOUT              |            5 | H+5       |  156 |  319 |        32.8421  |        -65 |          -13.4891    |                         156 |
| MIXED_BREADTH  | LAST30   | PREBREAKOUT              |            2 | H+1       |   36 |   84 |        30       |        -44 |          -36.6667    |                          36 |
| MIXED_BREADTH  | LAST30   | PREBREAKOUT              |            5 | H+1       |    5 |  115 |         4.16667 |        -25 |          -20.8333    |                           5 |
| MIXED_BREADTH  | LAST30   | PREBREAKOUT              |            2 | H+3       |   63 |   56 |        52.9412  |        -34 |          -27.8922    |                          63 |
| MIXED_BREADTH  | LAST30   | PREBREAKOUT              |            5 | H+3       |   22 |   97 |        18.4874  |        -32 |          -26.5126    |                          22 |
| MIXED_BREADTH  | LAST30   | PREBREAKOUT              |            2 | H+5       |   75 |   44 |        63.0252  |        -24 |          -20.1681    |                          75 |
| MIXED_BREADTH  | LAST30   | PREBREAKOUT              |            5 | H+5       |   25 |   94 |        21.0084  |        -38 |          -31.9328    |                          25 |
| BROAD_RISK_OFF | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+1       |  630 |  417 |        60.1719  |        -55 |           -5.06618   |                         478 |
| BROAD_RISK_OFF | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+1       |  270 |  777 |        25.788   |         12 |            1.21654   |                         194 |
| BROAD_RISK_OFF | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+3       |  737 |  282 |        72.3258  |        -59 |           -3.9194    |                         558 |
| BROAD_RISK_OFF | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+3       |  423 |  596 |        41.5113  |         -5 |            0.515117  |                         307 |
| BROAD_RISK_OFF | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+5       |  753 |  237 |        76.0606  |       -102 |           -6.07196   |                         561 |
| BROAD_RISK_OFF | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+5       |  492 |  498 |        49.697   |        -37 |           -1.11955   |                         353 |
| BROAD_RISK_OFF | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+1       |  227 |  251 |        47.4895  |        -93 |          -19.3163    |                         173 |
| BROAD_RISK_OFF | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+1       |   77 |  401 |        16.1088  |        -42 |           -8.73464   |                          59 |
| BROAD_RISK_OFF | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+3       |  325 |  143 |        69.4444  |        -47 |           -8.87135   |                         262 |
| BROAD_RISK_OFF | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+3       |  152 |  316 |        32.4786  |        -75 |          -15.3108    |                         114 |
| BROAD_RISK_OFF | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+5       |  338 |  122 |        73.4783  |        -53 |           -9.18559   |                         274 |
| BROAD_RISK_OFF | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+5       |  183 |  277 |        39.7826  |        -75 |          -14.7628    |                         140 |
| BROAD_RISK_ON  | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+1       |  313 |  257 |        54.9123  |        -38 |           -6.77489   |                         267 |
| BROAD_RISK_ON  | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+1       |  119 |  451 |        20.8772  |         10 |            1.72078   |                         102 |
| BROAD_RISK_ON  | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+3       |  392 |  167 |        70.1252  |        -34 |           -5.40669   |                         337 |
| BROAD_RISK_ON  | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+3       |  198 |  361 |        35.4204  |        -16 |           -2.52287   |                         165 |
| BROAD_RISK_ON  | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+5       |  402 |  144 |        73.6264  |        -46 |           -5.94734   |                         344 |
| BROAD_RISK_ON  | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+5       |  237 |  309 |        43.4066  |        -20 |           -2.24172   |                         200 |
| BROAD_RISK_ON  | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+1       |  145 |  153 |        48.6577  |        -55 |          -18.0089    |                         132 |
| BROAD_RISK_ON  | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+1       |   42 |  256 |        14.094   |        -31 |          -10.2394    |                          34 |
| BROAD_RISK_ON  | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+3       |  206 |   89 |        69.8305  |        -34 |          -10.7064    |                         182 |
| BROAD_RISK_ON  | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+3       |   98 |  197 |        33.2203  |        -31 |          -10.0683    |                          80 |
| BROAD_RISK_ON  | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+5       |  225 |   64 |        77.8547  |        -27 |           -7.56906   |                         201 |
| BROAD_RISK_ON  | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+5       |  129 |  160 |        44.6367  |        -30 |           -9.26163   |                         110 |
| MIXED_BREADTH  | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+1       |  296 |  182 |        61.9247  |        -10 |           -1.9584    |                         268 |
| MIXED_BREADTH  | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+1       |  120 |  358 |        25.1046  |         14 |            2.97517   |                         110 |
| MIXED_BREADTH  | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+3       |  345 |  121 |        74.0343  |        -13 |           -1.01808   |                         316 |
| MIXED_BREADTH  | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+3       |  199 |  267 |        42.7039  |         22 |            5.59694   |                         182 |
| MIXED_BREADTH  | FIRST70  | TRIPLE_CONFIRMATION      |            2 | H+5       |  351 |  104 |        77.1429  |        -33 |           -3.36029   |                         319 |
| MIXED_BREADTH  | FIRST70  | TRIPLE_CONFIRMATION      |            5 | H+5       |  223 |  232 |        49.011   |          2 |            2.67975   |                         200 |
| MIXED_BREADTH  | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+1       |   61 |   59 |        50.8333  |        -19 |          -15.8333    |                          61 |
| MIXED_BREADTH  | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+1       |   19 |  101 |        15.8333  |        -11 |           -9.16667   |                          19 |
| MIXED_BREADTH  | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+3       |   87 |   29 |        75       |        -10 |           -5.83333   |                          87 |
| MIXED_BREADTH  | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+3       |   42 |   74 |        36.2069  |        -12 |           -8.7931    |                          42 |
| MIXED_BREADTH  | LAST30   | TRIPLE_CONFIRMATION      |            2 | H+5       |   89 |   25 |        78.0702  |        -10 |           -5.1231    |                          89 |
| MIXED_BREADTH  | LAST30   | TRIPLE_CONFIRMATION      |            5 | H+5       |   48 |   66 |        42.1053  |        -15 |          -10.8359    |                          48 |
| BROAD_RISK_OFF | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+1       |  579 |  465 |        55.4598  |       -106 |           -9.77833   |                         559 |
| BROAD_RISK_OFF | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+1       |  206 |  838 |        19.7318  |        -52 |           -4.83963   |                         197 |
| BROAD_RISK_OFF | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+3       |  729 |  305 |        70.5029  |        -67 |           -5.74231   |                         706 |
| BROAD_RISK_OFF | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+3       |  359 |  675 |        34.7195  |        -69 |           -6.27663   |                         349 |
| BROAD_RISK_OFF | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+5       |  775 |  249 |        75.6836  |        -80 |           -6.44897   |                         752 |
| BROAD_RISK_OFF | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+5       |  437 |  587 |        42.6758  |        -92 |           -8.14074   |                         423 |
| BROAD_RISK_OFF | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+1       |  258 |  216 |        54.4304  |        -62 |          -12.3755    |                         255 |
| BROAD_RISK_OFF | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+1       |   81 |  393 |        17.0886  |        -38 |           -7.75482   |                          78 |
| BROAD_RISK_OFF | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+3       |  341 |  129 |        72.5532  |        -31 |           -5.7626    |                         338 |
| BROAD_RISK_OFF | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+3       |  150 |  320 |        31.9149  |        -77 |          -15.8746    |                         147 |
| BROAD_RISK_OFF | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+5       |  357 |  110 |        76.4454  |        -34 |           -6.21845   |                         354 |
| BROAD_RISK_OFF | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+5       |  180 |  287 |        38.5439  |        -78 |          -16.0016    |                         177 |
| BROAD_RISK_ON  | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+1       |  303 |  264 |        53.4392  |        -48 |           -8.24802   |                         296 |
| BROAD_RISK_ON  | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+1       |   94 |  473 |        16.5785  |        -15 |           -2.57793   |                          92 |
| BROAD_RISK_ON  | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+3       |  392 |  173 |        69.3805  |        -34 |           -6.15138   |                         383 |
| BROAD_RISK_ON  | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+3       |  195 |  370 |        34.5133  |        -19 |           -3.42999   |                         192 |
| BROAD_RISK_ON  | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+5       |  418 |  143 |        74.5098  |        -30 |           -5.06391   |                         409 |
| BROAD_RISK_ON  | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+5       |  233 |  328 |        41.533   |        -24 |           -4.11534   |                         229 |
| BROAD_RISK_ON  | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+1       |  169 |  130 |        56.5217  |        -31 |          -10.1449    |                         162 |
| BROAD_RISK_ON  | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+1       |   50 |  249 |        16.7224  |        -23 |           -7.61093   |                          47 |
| BROAD_RISK_ON  | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+3       |  216 |   83 |        72.2408  |        -24 |           -8.29611   |                         208 |
| BROAD_RISK_ON  | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+3       |   96 |  203 |        32.107   |        -33 |          -11.1816    |                          93 |
| BROAD_RISK_ON  | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+5       |  235 |   64 |        78.5953  |        -17 |           -6.82841   |                         227 |
| BROAD_RISK_ON  | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+5       |  122 |  177 |        40.8027  |        -37 |          -13.0956    |                         119 |
| MIXED_BREADTH  | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+1       |  294 |  182 |        61.7647  |        -12 |           -2.11838   |                         284 |
| MIXED_BREADTH  | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+1       |  110 |  366 |        23.1092  |          4 |            0.979807  |                         106 |
| MIXED_BREADTH  | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+3       |  336 |  137 |        71.0359  |        -22 |           -4.01647   |                         325 |
| MIXED_BREADTH  | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+3       |  183 |  290 |        38.6892  |          6 |            1.5823    |                         176 |
| MIXED_BREADTH  | FIRST70  | EARLY_ACCUMULATION_PROXY |            2 | H+5       |  359 |  112 |        76.2208  |        -25 |           -4.28234   |                         348 |
| MIXED_BREADTH  | FIRST70  | EARLY_ACCUMULATION_PROXY |            5 | H+5       |  213 |  258 |        45.2229  |         -8 |           -1.10831   |                         206 |
| MIXED_BREADTH  | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+1       |   48 |   71 |        40.3361  |        -32 |          -26.3305    |                          48 |
| MIXED_BREADTH  | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+1       |   15 |  104 |        12.605   |        -15 |          -12.395     |                          15 |
| MIXED_BREADTH  | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+3       |   69 |   50 |        57.9832  |        -28 |          -22.8501    |                          69 |
| MIXED_BREADTH  | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+3       |   31 |   88 |        26.0504  |        -23 |          -18.9496    |                          31 |
| MIXED_BREADTH  | LAST30   | EARLY_ACCUMULATION_PROXY |            2 | H+5       |   77 |   42 |        64.7059  |        -22 |          -18.4874    |                          77 |
| MIXED_BREADTH  | LAST30   | EARLY_ACCUMULATION_PROXY |            5 | H+5       |   39 |   80 |        32.7731  |        -24 |          -20.1681    |                          39 |

## VPS temporal stability by regime
| regime         |   target_pct | horizon   |   FIRST70 |      LAST30 | positive_both_periods   | sign_reversal   |
|:---------------|-------------:|:----------|----------:|------------:|:------------------------|:----------------|
| BROAD_RISK_OFF |            2 | H+1       | -0.774494 |  -6.5548    | False                   | False           |
| BROAD_RISK_OFF |            2 | H+3       |  0.917767 |  -4.55235   | False                   | True            |
| BROAD_RISK_OFF |            2 | H+5       | -2.13256  |  -5.55274   | False                   | False           |
| BROAD_RISK_OFF |            5 | H+1       |  7.80405  |  -0.994051  | False                   | True            |
| BROAD_RISK_OFF |            5 | H+3       |  8.199    |  -7.57442   | False                   | True            |
| BROAD_RISK_OFF |            5 | H+5       |  3.89247  |  -8.54545   | False                   | True            |
| BROAD_RISK_OFF |           10 | H+1       |  6.73673  |   0.430202  | True                    | False           |
| BROAD_RISK_OFF |           10 | H+3       | 10.0072   |   2.00566   | True                    | False           |
| BROAD_RISK_OFF |           10 | H+5       |  6.70845  |  -2.44257   | False                   | True            |
| BROAD_RISK_ON  |            2 | H+1       |  0.393958 | -10.2477    | False                   | True            |
| BROAD_RISK_ON  |            2 | H+3       |  1.49014  | -11.4397    | False                   | True            |
| BROAD_RISK_ON  |            2 | H+5       |  0.80724  |  -9.43807   | False                   | True            |
| BROAD_RISK_ON  |            5 | H+1       | 11.1787   |  -2.03604   | False                   | True            |
| BROAD_RISK_ON  |            5 | H+3       |  9.48321  |  -5.44137   | False                   | True            |
| BROAD_RISK_ON  |            5 | H+5       |  8.6374   |  -8.73701   | False                   | True            |
| BROAD_RISK_ON  |           10 | H+1       |  4.95439  |   0.0765766 | True                    | False           |
| BROAD_RISK_ON  |           10 | H+3       |  6.66588  |   3.55611   | True                    | False           |
| BROAD_RISK_ON  |           10 | H+5       |  3.71513  |   1.44706   | True                    | False           |
| MIXED_BREADTH  |            2 | H+1       |  8.5959   |  -4.16667   | False                   | True            |
| MIXED_BREADTH  |            2 | H+3       |  7.16981  |  -6.27193   | False                   | True            |
| MIXED_BREADTH  |            2 | H+5       |  4.91352  |  -6.6167    | False                   | True            |
| MIXED_BREADTH  |            5 | H+1       | 12.3243   |  -2.5       | False                   | True            |
| MIXED_BREADTH  |            5 | H+3       | 16.0042   |  -3.77193   | False                   | True            |
| MIXED_BREADTH  |            5 | H+5       | 12.0021   |  -8.79703   | False                   | True            |
| MIXED_BREADTH  |           10 | H+1       |  7.79548  |   4.16667   | True                    | False           |
| MIXED_BREADTH  |           10 | H+3       | 13.8407   |   0.877193  | True                    | False           |
| MIXED_BREADTH  |           10 | H+5       | 12.5917   |  -3.70959   | False                   | True            |

- VPS delta precision positive in both first70 and last30: 7/27 regime/target/horizon cells; sign reversals: 18.
- Signal-family delta precision positive in both periods: 4/189 regime/family/target/horizon cells; sign reversals: 48.

## Interpretation
- Results are regime-conditional retrospective diagnostics. Positive aggregate or regime-specific deltas do not establish a stable prospective edge.
- A regime with small cutoff count or sparse target winners has high uncertainty; do not promote a regime-specific rule from this audit alone.
- G0 BLOCKED and PIT identity NOT PROVEN prevent prospective production ranking, new collection, or claims of authorized detection capability.

## Acceptance
- Retained ZIP integrity and exact source joins: PASS_DIAGNOSTIC.
- Regime classification, seven-family fixed-30 stratification and exact QA invariants: PASS_DIAGNOSTIC.
- Robust regime-specific improvement and prospective 2–5% detection: NOT ESTABLISHED.
- G0: BLOCKED; PIT identity: NOT PROVEN; production: UNCHANGED.

## Artifacts
- `PART111_79_REGIME_METRICS.csv` — 7839 bytes; SHA-256 `355ee1e15e1a1eaeab3d70ce7faf0e93d99368c9dd4dcbcff6825b47bec67257`
- `PART111_79_REGIME_RECOVERY_DELTAS.csv` — 4593 bytes; SHA-256 `f60c9ca3ef3df5ef8e3cbbbf4d892b3db2b1ad944709d5d24f1fab1d82f399f6`
- `PART111_79_REGIME_CENSUS.csv` — 297 bytes; SHA-256 `d438ba8ff44642179c210014780a017058db1b452c6baed321705d326998fcd6`
- `PART111_79_REGIME_OVERLAP.csv` — 164 bytes; SHA-256 `a6a12bef993fc0992893dbde589724fe789fdbb82a5cef4953bbe4cdb20f218a`
- `PART111_79_SIGNAL_FAMILY_REGIME_METRICS.csv` — 45885 bytes; SHA-256 `3366487ab852d83ba1ff0da02cb3f885813d214e9918abd0587618ae2d0fd468`
- `PART111_79_SIGNAL_FAMILY_COVERAGE.csv` — 2527 bytes; SHA-256 `f1cebe113d60f384d5921b713f2e30c2c3c78efa7b9456fb5475c1ce0fb675b4`
- `PART111_79_PERIOD_REGIME_DELTAS.csv` — 4414 bytes; SHA-256 `5f9beb45352b3dbfd3a7e0bf4da806826129649befdb118690f1c1679eba9c62`
- `PART111_79_VPS_TEMPORAL_STABILITY.csv` — 1451 bytes; SHA-256 `37690cd7b260af10ca2847f1bd454372e3edc85812556cc3f3b696147a294ecd`
- `PART111_79_SIGNAL_FAMILY_TEMPORAL_STABILITY.csv` — 13264 bytes; SHA-256 `129e5a09aa75d87b17e3c386165a8c67400f3c367e4dc6d3af96a470880fa6fc`
- `PART111_79_CANDIDATE_MEMBERSHIP.csv` — 24460468 bytes; SHA-256 `f49f2d5b65cb85c4a4221b5ad3de7d6e4884b84593b4732eae35941715eade41`
- `PART111_79_QA.json` — 14227 bytes; SHA-256 `c392dbd1d493f78fa8c447b67b20f37ebe4722a46bf73719aff09bc4d09bc6b1`