# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.169 | 1.898 | 0.167 | 0.781 | 0.72 | 63/302 | 29.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (rk35): Brier 0.0639, ECE 0.0658, reservoir fraction 0.036.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 227 | 0.00 | 0.13 |
| 0.1-0.2 | 3 | 0.17 | 0.33 |
| 0.2-0.3 | 6 | 0.25 | 0.67 |
| 0.3-0.4 | 3 | 0.31 | 0.67 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 6 | 0.53 | 0.83 |
| 0.6-0.7 | 11 | 0.66 | 0.82 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 40 | 1.00 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0550 [-0.1437, +0.0625]
- lineament_between_candidate_and_nearest_well: -0.0371 [-0.0963, +0.0095]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**rk35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0778 [-0.1711, +0.0504]
- lineament_between_candidate_and_nearest_well: -0.0328 [-0.0950, +0.0152]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
