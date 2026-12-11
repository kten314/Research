# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.028 | 0.331 | 0.029 | 0.957 | 0.99 | 86/348 | 6.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (rk35): Brier 0.0189, ECE 0.0197, reservoir fraction 0.056.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 260 | 0.00 | 0.03 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.5-0.6 | 5 | 0.56 | 0.20 |
| 0.9-1.0 | 81 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0177 [-0.0306, +0.0002]
- lineament_between_candidate_and_nearest_well: +0.0078 [-0.0223, +0.0396]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**rk35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0113 [-0.0997, +0.0320]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0531, +0.0409]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
