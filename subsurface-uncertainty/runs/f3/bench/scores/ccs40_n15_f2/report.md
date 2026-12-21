# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.049 | 0.303 | 0.071 | 0.953 | 0.99 | 94/348 | 9.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs40): Brier 0.0200, ECE 0.0214, reservoir fraction 0.056.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 194 | 0.02 | 0.03 |
| 0.1-0.2 | 39 | 0.15 | 0.03 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.35 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.14 |
| 0.5-0.6 | 17 | 0.54 | 0.65 |
| 0.6-0.7 | 7 | 0.66 | 0.86 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.84 | 1.00 |
| 0.9-1.0 | 40 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0171 [-0.0331, +0.0494]
- lineament_between_candidate_and_nearest_well: +0.0052 [-0.0051, +0.0315]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ccs40 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0018 [-0.0424, +0.0521]
- lineament_between_candidate_and_nearest_well: +0.0264 [-0.0014, +0.0399]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
