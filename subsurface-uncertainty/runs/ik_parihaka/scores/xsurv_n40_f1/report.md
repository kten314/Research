# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.156 | 0.474 | 0.115 | 0.800 | 0.55 | 120/290 | 38.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (xsurv): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 36 | 0.05 | 0.00 |
| 0.1-0.2 | 37 | 0.15 | 0.03 |
| 0.2-0.3 | 63 | 0.25 | 0.17 |
| 0.3-0.4 | 34 | 0.35 | 0.18 |
| 0.4-0.5 | 55 | 0.44 | 0.33 |
| 0.5-0.6 | 23 | 0.56 | 0.48 |
| 0.6-0.7 | 21 | 0.63 | 0.38 |
| 0.7-0.8 | 15 | 0.75 | 0.60 |
| 0.8-0.9 | 4 | 0.84 | 1.00 |
| 0.9-1.0 | 2 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0080 [-0.0564, +0.0643]
- lineament_between_candidate_and_nearest_well: -0.0325 [-0.0710, +0.0228]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**xsurv minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0079 [-0.0307, +0.0239]
- lineament_between_candidate_and_nearest_well: +0.0337 [-0.0038, +0.0538]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
