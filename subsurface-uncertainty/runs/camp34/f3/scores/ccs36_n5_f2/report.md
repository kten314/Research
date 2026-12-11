# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.477 | 2.076 | 0.580 | 0.914 | 0.94 | 344/348 | 102.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.308 | 0.811 | 0.349 | 0.929 | 0.93 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs36): Brier 0.0845, ECE 0.1002, reservoir fraction 0.056.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 1 | 0.06 | 0.00 |
| 0.1-0.2 | 1 | 0.12 | 0.00 |
| 0.3-0.4 | 2 | 0.34 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 22 | 0.54 | 0.00 |
| 0.6-0.7 | 66 | 0.66 | 0.02 |
| 0.7-0.8 | 33 | 0.75 | 0.03 |
| 0.8-0.9 | 67 | 0.85 | 0.06 |
| 0.9-1.0 | 155 | 0.98 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2646 [+0.0758, +0.3815] *
- lineament_between_candidate_and_nearest_well: -0.0246 [-0.0388, +0.1556]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0661 [+0.0000, +0.0856] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0067, +0.1025]

**ccs36 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1985 [+0.0668, +0.3815] *
- lineament_between_candidate_and_nearest_well: -0.0320 [-0.0381, +0.0566]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
