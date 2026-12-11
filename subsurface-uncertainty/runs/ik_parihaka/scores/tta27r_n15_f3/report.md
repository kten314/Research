# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.177 | 0.548 | 0.139 | 0.778 | 0.55 | 22/302 | 38.0 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (tta27r): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.05 | 0.12 |
| 0.1-0.2 | 86 | 0.14 | 0.35 |
| 0.2-0.3 | 22 | 0.24 | 0.27 |
| 0.3-0.4 | 10 | 0.34 | 0.60 |
| 0.4-0.5 | 11 | 0.45 | 0.82 |
| 0.5-0.6 | 3 | 0.55 | 1.00 |
| 0.6-0.7 | 7 | 0.64 | 1.00 |
| 0.7-0.8 | 1 | 0.77 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0482 [+0.0021, +0.1820] *
- lineament_between_candidate_and_nearest_well: +0.0002 [-0.0671, +0.0442]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**tta27r minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0286 [+0.0001, +0.1017] *
- lineament_between_candidate_and_nearest_well: +0.0314 [-0.0034, +0.0585]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
