# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.205 | 0.606 | 0.160 | 0.728 | 0.44 | 123/273 | 42.4 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (xsurv): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 31 | 0.05 | 0.03 |
| 0.1-0.2 | 43 | 0.14 | 0.05 |
| 0.2-0.3 | 44 | 0.25 | 0.20 |
| 0.3-0.4 | 32 | 0.35 | 0.25 |
| 0.4-0.5 | 32 | 0.46 | 0.31 |
| 0.5-0.6 | 15 | 0.56 | 0.20 |
| 0.6-0.7 | 20 | 0.64 | 0.50 |
| 0.7-0.8 | 31 | 0.75 | 0.42 |
| 0.8-0.9 | 17 | 0.85 | 0.47 |
| 0.9-1.0 | 8 | 0.93 | 0.38 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0561 [-0.0241, +0.1164]
- lineament_between_candidate_and_nearest_well: -0.0153 [-0.0542, +0.0116]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**xsurv minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0312, +0.1127]
- lineament_between_candidate_and_nearest_well: +0.0213 [-0.0341, +0.0480]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
