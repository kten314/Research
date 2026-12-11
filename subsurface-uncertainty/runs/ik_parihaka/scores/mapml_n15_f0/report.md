# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.077 | 0.427 | 0.090 | 0.941 | 0.81 | 66/266 | 11.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapml): Brier 0.0472, ECE 0.0504, reservoir fraction 0.035.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 140 | 0.03 | 0.01 |
| 0.1-0.2 | 47 | 0.15 | 0.04 |
| 0.2-0.3 | 8 | 0.25 | 0.12 |
| 0.3-0.4 | 5 | 0.34 | 0.80 |
| 0.4-0.5 | 4 | 0.44 | 0.75 |
| 0.5-0.6 | 10 | 0.52 | 0.50 |
| 0.6-0.7 | 14 | 0.66 | 0.93 |
| 0.7-0.8 | 8 | 0.75 | 0.88 |
| 0.8-0.9 | 14 | 0.84 | 0.86 |
| 0.9-1.0 | 16 | 0.97 | 0.62 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0196 [-0.0878, +0.0318]
- lineament_between_candidate_and_nearest_well: -0.0087 [-0.0416, +0.0222]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**ik_mapml minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0035 [-0.0737, +0.1453]
- lineament_between_candidate_and_nearest_well: +0.0352 [-0.0006, +0.0639]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
