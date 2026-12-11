# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.142 | 0.431 | 0.246 | 0.991 | 1.00 | 190/330 | 37.2 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27k): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 37 | 0.06 | 0.00 |
| 0.1-0.2 | 25 | 0.16 | 0.00 |
| 0.2-0.3 | 34 | 0.25 | 0.00 |
| 0.3-0.4 | 44 | 0.36 | 0.00 |
| 0.4-0.5 | 17 | 0.44 | 0.00 |
| 0.5-0.6 | 28 | 0.56 | 0.00 |
| 0.6-0.7 | 28 | 0.65 | 0.04 |
| 0.7-0.8 | 25 | 0.75 | 0.48 |
| 0.8-0.9 | 49 | 0.85 | 0.84 |
| 0.9-1.0 | 43 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0658 [+0.0052, +0.1313] *
- lineament_between_candidate_and_nearest_well: -0.0354 [-0.0425, +0.0068]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**tta27k minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1113 [-0.0244, +0.2295]
- lineament_between_candidate_and_nearest_well: -0.0434 [-0.0948, +0.0141]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
