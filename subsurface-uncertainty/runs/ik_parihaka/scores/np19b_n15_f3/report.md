# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.194 | 0.583 | 0.149 | 0.757 | 0.53 | 145/302 | 41.2 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19b): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 65 | 0.04 | 0.06 |
| 0.1-0.2 | 35 | 0.15 | 0.06 |
| 0.2-0.3 | 30 | 0.24 | 0.20 |
| 0.3-0.4 | 27 | 0.36 | 0.15 |
| 0.4-0.5 | 26 | 0.45 | 0.31 |
| 0.5-0.6 | 29 | 0.56 | 0.62 |
| 0.6-0.7 | 38 | 0.66 | 0.32 |
| 0.7-0.8 | 24 | 0.75 | 0.62 |
| 0.8-0.9 | 18 | 0.86 | 0.39 |
| 0.9-1.0 | 10 | 0.94 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0588 [+0.0295, +0.0878] *
- lineament_between_candidate_and_nearest_well: -0.0220 [-0.0371, -0.0041] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**np19b minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [-0.0087, +0.0799]
- lineament_between_candidate_and_nearest_well: +0.0092 [-0.0556, +0.0590]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
