# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.087 | 0.322 | 0.073 | 0.941 | 0.78 | 78/302 | 21.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapseisblk): Brier 0.0642, ECE 0.0693, reservoir fraction 0.036.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 183 | 0.00 | 0.01 |
| 0.1-0.2 | 10 | 0.17 | 0.20 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 28 | 0.35 | 0.68 |
| 0.4-0.5 | 9 | 0.44 | 0.44 |
| 0.5-0.6 | 13 | 0.53 | 0.77 |
| 0.6-0.7 | 17 | 0.62 | 0.71 |
| 0.7-0.8 | 7 | 0.75 | 0.57 |
| 0.8-0.9 | 11 | 0.86 | 1.00 |
| 0.9-1.0 | 21 | 0.98 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0097 [-0.0882, +0.0446]
- lineament_between_candidate_and_nearest_well: -0.0038 [-0.0369, +0.0157]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik_mapseisblk minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0053 [-0.0767, +0.0676]
- lineament_between_candidate_and_nearest_well: +0.0487 [-0.0008, +0.0648]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
