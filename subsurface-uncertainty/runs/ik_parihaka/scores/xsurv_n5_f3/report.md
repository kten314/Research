# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.229 | 0.689 | 0.133 | 0.456 | 0.25 | 57/302 | 57.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (xsurv): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 37 | 0.06 | 0.38 |
| 0.1-0.2 | 69 | 0.14 | 0.25 |
| 0.2-0.3 | 98 | 0.24 | 0.28 |
| 0.3-0.4 | 41 | 0.35 | 0.22 |
| 0.4-0.5 | 43 | 0.45 | 0.28 |
| 0.5-0.6 | 8 | 0.56 | 0.38 |
| 0.6-0.7 | 4 | 0.64 | 0.00 |
| 0.7-0.8 | 2 | 0.77 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0294 [-0.1058, +0.0662]
- lineament_between_candidate_and_nearest_well: +0.0155 [-0.0088, +0.0696]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**xsurv minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0088 [-0.0446, +0.0963]
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0718, +0.0280]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
