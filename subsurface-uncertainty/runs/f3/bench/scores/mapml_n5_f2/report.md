# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.060 | 0.247 | 0.180 | 0.987 | 1.00 | 102/348 | 8.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapml): Brier 0.0233, ECE 0.0293, reservoir fraction 0.056.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 27 | 0.06 | 0.00 |
| 0.1-0.2 | 105 | 0.16 | 0.01 |
| 0.2-0.3 | 60 | 0.25 | 0.00 |
| 0.3-0.4 | 54 | 0.32 | 0.04 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 11 | 0.51 | 0.18 |
| 0.6-0.7 | 15 | 0.67 | 0.93 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 22 | 0.84 | 1.00 |
| 0.9-1.0 | 41 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0199 [+0.0033, +0.0375] *
- lineament_between_candidate_and_nearest_well: +0.0002 [-0.0023, +0.0053]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**ik_mapml minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1398 [-0.0035, +0.1828]
- lineament_between_candidate_and_nearest_well: -0.0011 [-0.0185, +0.0051]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
