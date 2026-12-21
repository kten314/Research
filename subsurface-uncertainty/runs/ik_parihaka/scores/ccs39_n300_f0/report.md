# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.026 | 0.251 | 0.033 | 0.986 | 0.92 | 67/266 | 3.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs39): Brier 0.0264, ECE 0.0263, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 181 | 0.00 | 0.00 |
| 0.1-0.2 | 11 | 0.15 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 1 | 0.38 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.53 | 0.00 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |
| 0.8-0.9 | 7 | 0.86 | 0.86 |
| 0.9-1.0 | 56 | 0.98 | 0.93 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0044 [-0.0082, +0.0289]
- lineament_between_candidate_and_nearest_well: -0.0012 [-0.0110, +0.0148]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**ccs39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0190 [-0.0725, +0.0141]
- lineament_between_candidate_and_nearest_well: +0.0382 [-0.0082, +0.0702]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
