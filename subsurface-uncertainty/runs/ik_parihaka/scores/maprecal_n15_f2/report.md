# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.093 | 0.279 | 0.088 | 0.944 | 0.76 | 72/273 | 14.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_maprecal): Brier 0.0502, ECE 0.0604, reservoir fraction 0.035.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 135 | 0.00 | 0.00 |
| 0.1-0.2 | 6 | 0.18 | 0.00 |
| 0.2-0.3 | 27 | 0.25 | 0.00 |
| 0.3-0.4 | 33 | 0.32 | 0.36 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.5-0.6 | 70 | 0.56 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0396 [-0.0208, +0.0845]
- lineament_between_candidate_and_nearest_well: -0.0335 [-0.0509, +0.0065]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik_maprecal minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0045 [-0.0068, +0.0414]
- lineament_between_candidate_and_nearest_well: -0.0124 [-0.0220, +0.0135]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
