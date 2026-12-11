# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.036 | 0.121 | 0.039 | 0.991 | 0.99 | 98/348 | 9.0 | gb35: logit@10 |
| prior | 0.259 | 0.710 | 0.264 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.226 | 0.645 | 0.264 | 0.889 | 0.94 | 336/348 | 99.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (gb35): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 219 | 0.02 | 0.00 |
| 0.1-0.2 | 24 | 0.14 | 0.08 |
| 0.2-0.3 | 4 | 0.25 | 0.50 |
| 0.3-0.4 | 3 | 0.34 | 0.33 |
| 0.4-0.5 | 3 | 0.43 | 0.33 |
| 0.5-0.6 | 3 | 0.55 | 0.33 |
| 0.6-0.7 | 8 | 0.65 | 0.25 |
| 0.7-0.8 | 6 | 0.74 | 0.67 |
| 0.8-0.9 | 17 | 0.86 | 0.82 |
| 0.9-1.0 | 61 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0205 [-0.0405, -0.0051] *
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0188, +0.0481]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0293 [+0.0225, +0.0338] *
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0040, +0.0056]

**gb35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0498 [-0.0651, -0.0322] *
- lineament_between_candidate_and_nearest_well: +0.0105 [-0.0185, +0.0429]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
