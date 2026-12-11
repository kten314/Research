# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.207 | 0.607 | 0.196 | 0.807 | 0.42 | 204/273 | 54.8 | gb35: logit@0.01 |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.3-0.4 | 69 | 0.38 | 0.00 |
| 0.4-0.5 | 179 | 0.46 | 0.31 |
| 0.5-0.6 | 25 | 0.51 | 0.48 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0040 [-0.0116, +0.0114]
- lineament_between_candidate_and_nearest_well: +0.0072 [-0.0037, +0.0143]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0134 [-0.0202, -0.0042] *
- lineament_between_candidate_and_nearest_well: +0.0060 [-0.0012, +0.0098]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
