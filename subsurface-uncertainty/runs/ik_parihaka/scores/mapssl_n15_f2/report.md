# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.079 | 0.278 | 0.075 | 0.954 | 0.76 | 75/273 | 12.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapssl): Brier 0.0586, ECE 0.0631, reservoir fraction 0.035.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 144 | 0.00 | 0.00 |
| 0.1-0.2 | 16 | 0.17 | 0.00 |
| 0.2-0.3 | 19 | 0.25 | 0.00 |
| 0.3-0.4 | 19 | 0.32 | 0.47 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 43 | 0.56 | 0.72 |
| 0.6-0.7 | 9 | 0.65 | 0.67 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.83 | 0.83 |
| 0.9-1.0 | 12 | 0.98 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0422 [-0.0149, +0.0856]
- lineament_between_candidate_and_nearest_well: -0.0287 [-0.0486, +0.0207]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik_mapssl minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0071 [-0.0084, +0.0762]
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0253, +0.0328]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
