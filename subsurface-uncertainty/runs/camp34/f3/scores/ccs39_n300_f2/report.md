# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.031 | 0.260 | 0.045 | 0.966 | 1.00 | 78/348 | 7.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.259 | 0.710 | 0.264 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.226 | 0.645 | 0.264 | 0.889 | 0.94 | 336/348 | 99.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs39): Brier 0.0136, ECE 0.0060, reservoir fraction 0.056.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 260 | 0.01 | 0.03 |
| 0.1-0.2 | 7 | 0.15 | 0.00 |
| 0.3-0.4 | 3 | 0.31 | 1.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 1 | 0.50 | 1.00 |
| 0.6-0.7 | 4 | 0.66 | 1.00 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 11 | 0.86 | 1.00 |
| 0.9-1.0 | 54 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0105 [-0.0223, +0.0002]
- lineament_between_candidate_and_nearest_well: +0.0067 [-0.0209, +0.0393]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0293 [+0.0225, +0.0338] *
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0040, +0.0056]

**ccs39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0397 [-0.0451, -0.0270] *
- lineament_between_candidate_and_nearest_well: +0.0062 [-0.0206, +0.0341]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
