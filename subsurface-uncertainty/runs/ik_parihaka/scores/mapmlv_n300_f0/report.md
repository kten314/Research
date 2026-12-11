# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.084 | 0.622 | 0.080 | 0.924 | 0.75 | 56/266 | 15.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapmlv): Brier 0.0321, ECE 0.0349, reservoir fraction 0.035.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 173 | 0.01 | 0.02 |
| 0.1-0.2 | 20 | 0.13 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.50 |
| 0.3-0.4 | 11 | 0.34 | 0.91 |
| 0.4-0.5 | 3 | 0.44 | 0.67 |
| 0.5-0.6 | 9 | 0.52 | 0.67 |
| 0.6-0.7 | 5 | 0.64 | 0.80 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.84 | 0.77 |
| 0.9-1.0 | 23 | 0.99 | 0.74 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0037 [-0.0253, +0.0239]
- lineament_between_candidate_and_nearest_well: -0.0192 [-0.0489, +0.0213]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**ik_mapmlv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0271 [-0.0768, -0.0043] *
- lineament_between_candidate_and_nearest_well: +0.0202 [-0.0004, +0.0428]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
