# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.202 | 0.643 | 0.155 | 0.637 | 0.40 | 1/348 | 52.2 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19a): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 225 | 0.06 | 0.20 |
| 0.1-0.2 | 99 | 0.14 | 0.28 |
| 0.2-0.3 | 15 | 0.23 | 0.53 |
| 0.3-0.4 | 8 | 0.33 | 0.75 |
| 0.5-0.6 | 1 | 0.53 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0332 [-0.1022, +0.0870]
- lineament_between_candidate_and_nearest_well: +0.0083 [-0.0652, +0.0913]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**np19a minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0268 [-0.0670, +0.0043]
- lineament_between_candidate_and_nearest_well: +0.0084 [-0.0184, +0.0502]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
