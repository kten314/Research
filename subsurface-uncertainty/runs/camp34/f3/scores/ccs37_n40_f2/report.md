# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.075 | 0.284 | 0.159 | 0.965 | 0.96 | 109/348 | 12.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs37): Brier 0.0253, ECE 0.0238, reservoir fraction 0.056.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 45 | 0.05 | 0.02 |
| 0.1-0.2 | 77 | 0.16 | 0.03 |
| 0.2-0.3 | 54 | 0.25 | 0.00 |
| 0.3-0.4 | 63 | 0.34 | 0.02 |
| 0.4-0.5 | 14 | 0.44 | 0.14 |
| 0.5-0.6 | 9 | 0.52 | 0.33 |
| 0.6-0.7 | 9 | 0.66 | 0.67 |
| 0.7-0.8 | 11 | 0.75 | 0.82 |
| 0.8-0.9 | 28 | 0.84 | 0.93 |
| 0.9-1.0 | 38 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0193 [-0.0429, +0.0003]
- lineament_between_candidate_and_nearest_well: -0.0085 [-0.0284, +0.0081]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**ccs37 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0321 [-0.0456, -0.0147] *
- lineament_between_candidate_and_nearest_well: -0.0121 [-0.0322, +0.0068]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
