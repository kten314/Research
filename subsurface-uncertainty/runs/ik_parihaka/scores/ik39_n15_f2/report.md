# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.084 | 0.265 | 0.061 | 0.951 | 0.78 | 96/273 | 13.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik39): Brier 0.0520, ECE 0.0576, reservoir fraction 0.035.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.01 | 0.00 |
| 0.1-0.2 | 21 | 0.15 | 0.00 |
| 0.2-0.3 | 16 | 0.25 | 0.00 |
| 0.3-0.4 | 14 | 0.33 | 0.14 |
| 0.4-0.5 | 10 | 0.44 | 0.40 |
| 0.5-0.6 | 32 | 0.54 | 0.59 |
| 0.6-0.7 | 24 | 0.66 | 0.67 |
| 0.7-0.8 | 10 | 0.75 | 1.00 |
| 0.8-0.9 | 15 | 0.83 | 0.80 |
| 0.9-1.0 | 5 | 0.95 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0397 [-0.0185, +0.0840]
- lineament_between_candidate_and_nearest_well: -0.0230 [-0.0378, +0.0156]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0046 [-0.0110, +0.0667]
- lineament_between_candidate_and_nearest_well: -0.0019 [-0.0117, +0.0248]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
