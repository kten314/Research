# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.166 | 0.502 | 0.223 | 0.927 | 0.75 | 0/273 | 40.2 | gb35: logit@0.01 |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 143 | 0.18 | 0.00 |
| 0.2-0.3 | 125 | 0.24 | 0.52 |
| 0.3-0.4 | 5 | 0.31 | 0.40 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0014 [-0.0481, +0.0254]
- lineament_between_candidate_and_nearest_well: -0.0111 [-0.0464, +0.0152]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0148 [-0.0218, -0.0034] *
- lineament_between_candidate_and_nearest_well: -0.0045 [-0.0067, -0.0009] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
