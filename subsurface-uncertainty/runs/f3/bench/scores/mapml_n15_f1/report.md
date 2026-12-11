# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.188 | 1.758 | 0.197 | 0.860 | 0.67 | 162/334 | 37.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapml): Brier 0.0632, ECE 0.0647, reservoir fraction 0.058.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.00 | 0.02 |
| 0.1-0.2 | 7 | 0.18 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.22 |
| 0.3-0.4 | 17 | 0.37 | 0.12 |
| 0.4-0.5 | 19 | 0.44 | 0.05 |
| 0.5-0.6 | 9 | 0.53 | 0.22 |
| 0.6-0.7 | 12 | 0.65 | 0.33 |
| 0.7-0.8 | 15 | 0.75 | 0.53 |
| 0.8-0.9 | 11 | 0.84 | 0.64 |
| 0.9-1.0 | 96 | 1.00 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0255 [-0.1040, +0.0828]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0763, +0.0444]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ik_mapml minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0222 [-0.0940, +0.0661]
- lineament_between_candidate_and_nearest_well: -0.0178 [-0.0813, +0.0321]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
