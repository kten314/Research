# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.085 | 0.309 | 0.185 | 0.970 | 1.00 | 114/348 | 15.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapml): Brier 0.0242, ECE 0.0260, reservoir fraction 0.056.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 21 | 0.05 | 0.00 |
| 0.1-0.2 | 73 | 0.17 | 0.01 |
| 0.2-0.3 | 55 | 0.25 | 0.00 |
| 0.3-0.4 | 85 | 0.34 | 0.05 |
| 0.4-0.5 | 23 | 0.44 | 0.30 |
| 0.5-0.6 | 20 | 0.52 | 0.30 |
| 0.6-0.7 | 5 | 0.66 | 0.80 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 22 | 0.86 | 1.00 |
| 0.9-1.0 | 39 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0059 [-0.0295, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0065 [-0.0211, +0.0116]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**ik_mapml minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0721 [-0.0117, +0.1082]
- lineament_between_candidate_and_nearest_well: +0.0516 [-0.0322, +0.0938]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
