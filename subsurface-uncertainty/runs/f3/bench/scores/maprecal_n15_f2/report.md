# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.208 | 0.771 | 0.316 | 0.866 | 0.83 | 237/348 | 65.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_maprecal): Brier 0.0519, ECE 0.0549, reservoir fraction 0.056.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 31 | 0.02 | 0.19 |
| 0.1-0.2 | 19 | 0.17 | 0.00 |
| 0.2-0.3 | 23 | 0.25 | 0.00 |
| 0.3-0.4 | 38 | 0.33 | 0.00 |
| 0.4-0.5 | 35 | 0.44 | 0.00 |
| 0.5-0.6 | 51 | 0.53 | 0.14 |
| 0.6-0.7 | 60 | 0.66 | 0.28 |
| 0.7-0.8 | 34 | 0.75 | 0.06 |
| 0.8-0.9 | 3 | 0.81 | 1.00 |
| 0.9-1.0 | 54 | 1.00 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0655 [+0.0210, +0.0876] *
- lineament_between_candidate_and_nearest_well: +0.0419 [+0.0137, +0.0576] *

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik_maprecal minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0503 [-0.0065, +0.0802]
- lineament_between_candidate_and_nearest_well: +0.0631 [+0.0075, +0.0820] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
