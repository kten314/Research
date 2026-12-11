# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.087 | 0.306 | 0.127 | 0.943 | 0.81 | 83/266 | 15.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (xsurv): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 68 | 0.05 | 0.01 |
| 0.1-0.2 | 42 | 0.14 | 0.02 |
| 0.2-0.3 | 53 | 0.24 | 0.02 |
| 0.3-0.4 | 20 | 0.35 | 0.10 |
| 0.4-0.5 | 19 | 0.44 | 0.16 |
| 0.5-0.6 | 14 | 0.56 | 0.57 |
| 0.6-0.7 | 13 | 0.64 | 0.77 |
| 0.7-0.8 | 13 | 0.75 | 0.69 |
| 0.8-0.9 | 10 | 0.85 | 0.90 |
| 0.9-1.0 | 14 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0141 [-0.0376, +0.0151]
- lineament_between_candidate_and_nearest_well: -0.0033 [-0.0330, +0.0280]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**xsurv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0375 [-0.0773, -0.0065] *
- lineament_between_candidate_and_nearest_well: +0.0361 [-0.0106, +0.0525]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
