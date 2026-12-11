# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.229 | 0.651 | 0.293 | 0.838 | 0.67 | 262/348 | 71.6 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (xsurv): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.07 | 0.00 |
| 0.1-0.2 | 9 | 0.15 | 0.00 |
| 0.2-0.3 | 32 | 0.25 | 0.00 |
| 0.3-0.4 | 36 | 0.35 | 0.06 |
| 0.4-0.5 | 61 | 0.46 | 0.10 |
| 0.5-0.6 | 49 | 0.56 | 0.14 |
| 0.6-0.7 | 53 | 0.64 | 0.30 |
| 0.7-0.8 | 63 | 0.75 | 0.46 |
| 0.8-0.9 | 26 | 0.84 | 0.77 |
| 0.9-1.0 | 10 | 0.94 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0333 [-0.0222, +0.0545]
- lineament_between_candidate_and_nearest_well: +0.0175 [-0.0163, +0.0333]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**xsurv minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0398 [-0.0976, +0.0897]
- lineament_between_candidate_and_nearest_well: +0.0176 [-0.0540, +0.0827]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
