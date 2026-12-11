# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.117 | 0.390 | 0.199 | 0.933 | 0.93 | 144/348 | 32.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapmlv): Brier 0.0381, ECE 0.0360, reservoir fraction 0.056.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 3 | 0.02 | 0.00 |
| 0.1-0.2 | 46 | 0.17 | 0.00 |
| 0.2-0.3 | 70 | 0.25 | 0.04 |
| 0.3-0.4 | 85 | 0.34 | 0.08 |
| 0.4-0.5 | 44 | 0.44 | 0.09 |
| 0.5-0.6 | 25 | 0.53 | 0.28 |
| 0.6-0.7 | 22 | 0.66 | 0.73 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.85 | 0.89 |
| 0.9-1.0 | 33 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0238 [+0.0003, +0.0440] *
- lineament_between_candidate_and_nearest_well: +0.0037 [-0.0108, +0.0255]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik_mapmlv minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0086 [-0.0109, +0.0415]
- lineament_between_candidate_and_nearest_well: +0.0249 [+0.0020, +0.0372] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
