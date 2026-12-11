# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.311 | 4.257 | 0.311 | 0.590 | 0.47 | 90/348 | 54.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapseisblk): Brier 0.0694, ECE 0.0693, reservoir fraction 0.056.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 257 | 0.00 | 0.21 |
| 0.3-0.4 | 1 | 0.38 | 1.00 |
| 0.5-0.6 | 3 | 0.52 | 0.33 |
| 0.9-1.0 | 87 | 1.00 | 0.38 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1805 [-0.2216, -0.0198] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0246, +0.0244]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**ik_mapseisblk minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0605 [-0.1608, -0.0039] *
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0255, +0.0195]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
