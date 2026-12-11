# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.189 | 0.640 | 0.142 | 0.556 | 0.25 | 2/266 | 34.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19ap): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.06 | 0.19 |
| 0.1-0.2 | 57 | 0.13 | 0.30 |
| 0.2-0.3 | 9 | 0.24 | 0.33 |
| 0.3-0.4 | 3 | 0.35 | 0.00 |
| 0.4-0.5 | 2 | 0.42 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0264 [-0.0424, +0.1329]
- lineament_between_candidate_and_nearest_well: -0.0805 [-0.1265, +0.0009]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**np19ap minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0030 [-0.0408, +0.0405]
- lineament_between_candidate_and_nearest_well: -0.0410 [-0.0640, +0.0034]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
