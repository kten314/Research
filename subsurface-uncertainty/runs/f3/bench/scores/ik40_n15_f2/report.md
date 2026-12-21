# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.046 | 0.229 | 0.076 | 0.969 | 1.00 | 86/348 | 6.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik40): Brier 0.0148, ECE 0.0110, reservoir fraction 0.056.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 223 | 0.02 | 0.03 |
| 0.1-0.2 | 34 | 0.14 | 0.03 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.34 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.29 |
| 0.5-0.6 | 20 | 0.55 | 1.00 |
| 0.6-0.7 | 13 | 0.66 | 1.00 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.85 | 1.00 |
| 0.9-1.0 | 21 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0050 [-0.0445, +0.0451]
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0096, +0.0295]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik40 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0103 [-0.0404, +0.0283]
- lineament_between_candidate_and_nearest_well: +0.0217 [-0.0005, +0.0333]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
