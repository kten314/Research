# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.271 | 2.045 | 0.271 | 0.496 | 0.45 | 0/302 | 49.2 | gb35: hgb |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (gb35): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 302 | 0.00 | 0.27 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0374 [-0.0669, +0.0538]
- lineament_between_candidate_and_nearest_well: -0.1046 [-0.2053, -0.0000] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**gb35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0618 [-0.0852, +0.0254]
- lineament_between_candidate_and_nearest_well: -0.1011 [-0.1948, -0.0024] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
