# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.082 | 0.261 | 0.079 | 0.950 | 0.76 | 92/273 | 12.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik40): Brier 0.0491, ECE 0.0540, reservoir fraction 0.035.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 130 | 0.01 | 0.00 |
| 0.1-0.2 | 23 | 0.16 | 0.00 |
| 0.2-0.3 | 10 | 0.25 | 0.00 |
| 0.3-0.4 | 18 | 0.34 | 0.11 |
| 0.4-0.5 | 11 | 0.44 | 0.55 |
| 0.5-0.6 | 25 | 0.55 | 0.68 |
| 0.6-0.7 | 24 | 0.66 | 0.58 |
| 0.7-0.8 | 11 | 0.75 | 1.00 |
| 0.8-0.9 | 15 | 0.84 | 0.80 |
| 0.9-1.0 | 6 | 0.95 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0406 [-0.0174, +0.0855]
- lineament_between_candidate_and_nearest_well: -0.0216 [-0.0368, +0.0172]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ik40 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0054 [-0.0103, +0.0694]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0104, +0.0273]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
