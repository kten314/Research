# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.117 | 1.266 | 0.114 | 0.904 | 0.71 | 92/273 | 16.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapml): Brier 0.0624, ECE 0.0659, reservoir fraction 0.035.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 179 | 0.00 | 0.03 |
| 0.1-0.2 | 1 | 0.12 | 0.00 |
| 0.3-0.4 | 1 | 0.38 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 7 | 0.54 | 0.43 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.84 | 0.71 |
| 0.9-1.0 | 72 | 0.99 | 0.69 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0674 [+0.0000, +0.1151]
- lineament_between_candidate_and_nearest_well: -0.0051 [-0.0353, +0.0069]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**ik_mapml minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0512 [-0.0031, +0.1039]
- lineament_between_candidate_and_nearest_well: +0.0015 [-0.0307, +0.0108]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
