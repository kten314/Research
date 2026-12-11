# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.449 | 1.250 | 0.501 | 0.568 | 0.37 | 338/348 | 102.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (xsurv): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 1 | 0.12 | 0.00 |
| 0.2-0.3 | 3 | 0.22 | 0.00 |
| 0.3-0.4 | 6 | 0.37 | 0.33 |
| 0.4-0.5 | 15 | 0.46 | 0.13 |
| 0.5-0.6 | 24 | 0.57 | 0.25 |
| 0.6-0.7 | 39 | 0.65 | 0.15 |
| 0.7-0.8 | 123 | 0.75 | 0.25 |
| 0.8-0.9 | 77 | 0.85 | 0.32 |
| 0.9-1.0 | 60 | 0.94 | 0.27 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0357 [-0.0841, +0.0300]
- lineament_between_candidate_and_nearest_well: +0.0627 [-0.0306, +0.0837]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**xsurv minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0510 [-0.1199, +0.0342]
- lineament_between_candidate_and_nearest_well: +0.0839 [-0.0378, +0.1094]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
