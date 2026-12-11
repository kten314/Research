# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.213 | 0.678 | 0.134 | 0.471 | 0.24 | 5/348 | 54.8 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19ap): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 135 | 0.07 | 0.26 |
| 0.1-0.2 | 156 | 0.14 | 0.24 |
| 0.2-0.3 | 45 | 0.24 | 0.29 |
| 0.3-0.4 | 7 | 0.34 | 0.29 |
| 0.4-0.5 | 3 | 0.42 | 0.00 |
| 0.5-0.6 | 2 | 0.53 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0972 [-0.1518, -0.0002] *
- lineament_between_candidate_and_nearest_well: -0.0710 [-0.1326, +0.0254]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**np19ap minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0310 [-0.0512, -0.0018] *
- lineament_between_candidate_and_nearest_well: -0.0128 [-0.0273, +0.0058]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
