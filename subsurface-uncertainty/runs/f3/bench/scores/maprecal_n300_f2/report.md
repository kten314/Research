# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.049 | 0.336 | 0.046 | 0.953 | 0.99 | 100/348 | 11.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_maprecal): Brier 0.0216, ECE 0.0121, reservoir fraction 0.056.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 226 | 0.00 | 0.03 |
| 0.1-0.2 | 9 | 0.14 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 10 | 0.34 | 0.10 |
| 0.4-0.5 | 6 | 0.44 | 0.00 |
| 0.5-0.6 | 19 | 0.51 | 0.58 |
| 0.6-0.7 | 9 | 0.65 | 0.56 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 4 | 0.88 | 1.00 |
| 0.9-1.0 | 61 | 1.00 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0347, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0152 [-0.0131, +0.0452]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**ik_maprecal minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0034 [-0.1078, +0.0436]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0452, +0.0478]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
