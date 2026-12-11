# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.189 | 0.589 | 0.183 | 0.843 | 0.79 | 106/334 | 36.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapblk): Brier 0.0518, ECE 0.0477, reservoir fraction 0.058.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 81 | 0.03 | 0.00 |
| 0.1-0.2 | 15 | 0.14 | 0.00 |
| 0.2-0.3 | 20 | 0.25 | 0.35 |
| 0.3-0.4 | 112 | 0.31 | 0.20 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 2 | 0.69 | 0.00 |
| 0.7-0.8 | 4 | 0.75 | 0.00 |
| 0.8-0.9 | 4 | 0.83 | 0.00 |
| 0.9-1.0 | 95 | 0.96 | 0.61 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0618 [+0.0037, +0.1003] *
- lineament_between_candidate_and_nearest_well: -0.0370 [-0.0908, +0.0384]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**ik_mapblk minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0610 [-0.0029, +0.1015]
- lineament_between_candidate_and_nearest_well: -0.0353 [-0.0864, +0.0206]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
