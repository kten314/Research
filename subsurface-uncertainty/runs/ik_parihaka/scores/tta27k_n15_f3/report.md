# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.169 | 0.521 | 0.141 | 0.826 | 0.62 | 19/302 | 37.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (tta27k): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 179 | 0.04 | 0.12 |
| 0.1-0.2 | 59 | 0.15 | 0.39 |
| 0.2-0.3 | 28 | 0.24 | 0.32 |
| 0.3-0.4 | 17 | 0.35 | 0.59 |
| 0.4-0.5 | 5 | 0.45 | 1.00 |
| 0.5-0.6 | 6 | 0.56 | 1.00 |
| 0.6-0.7 | 6 | 0.67 | 1.00 |
| 0.7-0.8 | 2 | 0.72 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0478 [+0.0020, +0.1787] *
- lineament_between_candidate_and_nearest_well: -0.0008 [-0.0683, +0.0402]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**tta27k minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0282 [+0.0005, +0.0988] *
- lineament_between_candidate_and_nearest_well: +0.0303 [-0.0074, +0.0612]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
