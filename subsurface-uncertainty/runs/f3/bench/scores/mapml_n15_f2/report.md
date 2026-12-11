# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.095 | 0.338 | 0.215 | 0.969 | 1.00 | 127/348 | 19.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapml): Brier 0.0337, ECE 0.0326, reservoir fraction 0.056.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.06 | 0.00 |
| 0.1-0.2 | 66 | 0.17 | 0.02 |
| 0.2-0.3 | 54 | 0.25 | 0.02 |
| 0.3-0.4 | 92 | 0.34 | 0.02 |
| 0.4-0.5 | 20 | 0.44 | 0.10 |
| 0.5-0.6 | 27 | 0.52 | 0.22 |
| 0.6-0.7 | 18 | 0.64 | 0.78 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 20 | 0.86 | 1.00 |
| 0.9-1.0 | 35 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0089 [-0.0063, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0044 [-0.0035, +0.0091]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik_mapml minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0063 [-0.0212, +0.0323]
- lineament_between_candidate_and_nearest_well: +0.0256 [-0.0014, +0.0357]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
