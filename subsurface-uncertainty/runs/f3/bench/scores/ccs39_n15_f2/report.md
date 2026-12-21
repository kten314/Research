# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.054 | 0.291 | 0.073 | 0.951 | 0.97 | 99/348 | 11.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs39): Brier 0.0241, ECE 0.0297, reservoir fraction 0.056.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 169 | 0.03 | 0.04 |
| 0.1-0.2 | 55 | 0.14 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.14 |
| 0.3-0.4 | 18 | 0.34 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.14 |
| 0.5-0.6 | 18 | 0.54 | 0.50 |
| 0.6-0.7 | 8 | 0.66 | 0.62 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 19 | 0.84 | 1.00 |
| 0.9-1.0 | 41 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0230 [-0.0315, +0.0578]
- lineament_between_candidate_and_nearest_well: +0.0059 [-0.0040, +0.0305]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ccs39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0077 [-0.0406, +0.0605]
- lineament_between_candidate_and_nearest_well: +0.0271 [-0.0014, +0.0405]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
