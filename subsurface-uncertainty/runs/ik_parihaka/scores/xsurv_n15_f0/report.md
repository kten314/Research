# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.111 | 0.370 | 0.151 | 0.917 | 0.75 | 100/266 | 21.8 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (xsurv): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 43 | 0.06 | 0.02 |
| 0.1-0.2 | 40 | 0.15 | 0.03 |
| 0.2-0.3 | 56 | 0.24 | 0.02 |
| 0.3-0.4 | 27 | 0.34 | 0.07 |
| 0.4-0.5 | 32 | 0.45 | 0.22 |
| 0.5-0.6 | 20 | 0.56 | 0.45 |
| 0.6-0.7 | 13 | 0.65 | 0.54 |
| 0.7-0.8 | 11 | 0.75 | 0.64 |
| 0.8-0.9 | 15 | 0.85 | 0.93 |
| 0.9-1.0 | 9 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0014 [-0.0380, +0.0309]
- lineament_between_candidate_and_nearest_well: +0.0106 [+0.0045, +0.0195] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**xsurv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0217 [-0.0747, +0.1932]
- lineament_between_candidate_and_nearest_well: +0.0544 [+0.0044, +0.1211] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
