# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.091 | 0.660 | 0.106 | 0.912 | 0.74 | 60/266 | 14.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapmlv): Brier 0.0331, ECE 0.0359, reservoir fraction 0.035.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 130 | 0.02 | 0.02 |
| 0.1-0.2 | 51 | 0.14 | 0.00 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 14 | 0.34 | 0.79 |
| 0.4-0.5 | 3 | 0.44 | 0.67 |
| 0.5-0.6 | 9 | 0.53 | 0.89 |
| 0.6-0.7 | 5 | 0.65 | 0.40 |
| 0.7-0.8 | 5 | 0.75 | 0.80 |
| 0.8-0.9 | 19 | 0.84 | 0.79 |
| 0.9-1.0 | 19 | 0.99 | 0.68 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0052 [-0.0272, +0.0779]
- lineament_between_candidate_and_nearest_well: -0.0281 [-0.0458, +0.0318]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**ik_mapmlv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0145 [-0.0302, +0.1143]
- lineament_between_candidate_and_nearest_well: -0.0044 [-0.0220, +0.0285]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
