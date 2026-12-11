# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.187 | 0.987 | 0.165 | 0.844 | 0.84 | 104/334 | 35.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapblk): Brier 0.0519, ECE 0.0530, reservoir fraction 0.058.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 111 | 0.00 | 0.03 |
| 0.1-0.2 | 9 | 0.14 | 0.22 |
| 0.2-0.3 | 36 | 0.25 | 0.28 |
| 0.3-0.4 | 74 | 0.31 | 0.19 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 0.00 |
| 0.8-0.9 | 6 | 0.84 | 0.00 |
| 0.9-1.0 | 92 | 0.99 | 0.63 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1049 [+0.0423, +0.1371] *
- lineament_between_candidate_and_nearest_well: -0.0956 [-0.1675, +0.0219]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**ik_mapblk minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0718 [+0.0148, +0.0974] *
- lineament_between_candidate_and_nearest_well: -0.0880 [-0.1545, +0.0224]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
