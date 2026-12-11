# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.361 | 0.980 | 0.411 | 0.607 | 0.31 | 319/348 | 94.4 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (xsurv): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.03 | 0.00 |
| 0.1-0.2 | 3 | 0.15 | 0.00 |
| 0.2-0.3 | 10 | 0.24 | 0.00 |
| 0.3-0.4 | 14 | 0.36 | 0.14 |
| 0.4-0.5 | 36 | 0.46 | 0.14 |
| 0.5-0.6 | 31 | 0.56 | 0.23 |
| 0.6-0.7 | 70 | 0.64 | 0.29 |
| 0.7-0.8 | 110 | 0.75 | 0.29 |
| 0.8-0.9 | 52 | 0.84 | 0.31 |
| 0.9-1.0 | 20 | 0.93 | 0.30 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1203 [+0.0225, +0.1459] *
- lineament_between_candidate_and_nearest_well: -0.0060 [-0.0149, +0.0332]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**xsurv minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2402 [-0.0148, +0.3093]
- lineament_between_candidate_and_nearest_well: -0.0072 [-0.0331, +0.0302]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
