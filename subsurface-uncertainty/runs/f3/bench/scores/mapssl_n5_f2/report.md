# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.395 | 4.563 | 0.398 | 0.687 | 0.83 | 212/348 | 64.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapssl): Brier 0.0950, ECE 0.0949, reservoir fraction 0.056.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 106 | 0.01 | 0.08 |
| 0.1-0.2 | 13 | 0.14 | 0.23 |
| 0.2-0.3 | 4 | 0.25 | 0.50 |
| 0.3-0.4 | 13 | 0.34 | 0.15 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 4 | 0.55 | 0.50 |
| 0.6-0.7 | 12 | 0.66 | 0.17 |
| 0.7-0.8 | 6 | 0.75 | 0.33 |
| 0.8-0.9 | 12 | 0.84 | 0.17 |
| 0.9-1.0 | 174 | 1.00 | 0.37 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1157 [-0.1411, +0.2548]
- lineament_between_candidate_and_nearest_well: +0.0048 [-0.0091, +0.0492]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**ik_mapssl minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2356 [-0.1315, +0.3235]
- lineament_between_candidate_and_nearest_well: +0.0035 [-0.0135, +0.0439]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
