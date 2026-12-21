# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.023 | 0.247 | 0.039 | 0.987 | 0.91 | 63/266 | 2.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs39): Brier 0.0455, ECE 0.0436, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 174 | 0.00 | 0.00 |
| 0.1-0.2 | 22 | 0.14 | 0.00 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.31 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.88 | 1.00 |
| 0.9-1.0 | 59 | 0.99 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0138 [-0.0023, +0.0901]
- lineament_between_candidate_and_nearest_well: -0.0127 [-0.0178, +0.0000]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**ccs39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0230 [-0.0082, +0.1265]
- lineament_between_candidate_and_nearest_well: +0.0110 [-0.0057, +0.0170]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
