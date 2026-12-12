# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.184 | 0.744 | 0.210 | 0.865 | 0.74 | 187/338 | 54.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs37): Brier 0.0492, ECE 0.0525, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 109 | 0.01 | 0.01 |
| 0.1-0.2 | 11 | 0.14 | 0.09 |
| 0.2-0.3 | 6 | 0.25 | 0.33 |
| 0.3-0.4 | 25 | 0.33 | 0.28 |
| 0.4-0.5 | 29 | 0.44 | 0.07 |
| 0.5-0.6 | 39 | 0.52 | 0.15 |
| 0.6-0.7 | 28 | 0.65 | 0.14 |
| 0.7-0.8 | 11 | 0.75 | 0.09 |
| 0.8-0.9 | 20 | 0.83 | 0.35 |
| 0.9-1.0 | 60 | 0.98 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1005 [+0.0331, +0.1820] *
- lineament_between_candidate_and_nearest_well: -0.0243 [-0.0592, +0.0060]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ccs37 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1150 [+0.0287, +0.2149] *
- lineament_between_candidate_and_nearest_well: -0.0250 [-0.0618, -0.0012] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
