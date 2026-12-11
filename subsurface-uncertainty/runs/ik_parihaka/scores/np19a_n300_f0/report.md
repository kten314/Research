# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.198 | 0.710 | 0.171 | 0.602 | 0.28 | 0/266 | 34.8 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19a): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 250 | 0.04 | 0.21 |
| 0.1-0.2 | 16 | 0.12 | 0.31 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0265 [-0.0472, +0.1486]
- lineament_between_candidate_and_nearest_well: -0.0832 [-0.1321, -0.0000] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**np19a minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0031 [-0.0463, +0.0562]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.0697, +0.0024]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
