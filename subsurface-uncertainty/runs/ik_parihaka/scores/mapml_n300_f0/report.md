# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.077 | 0.423 | 0.083 | 0.945 | 0.79 | 62/266 | 10.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapml): Brier 0.0316, ECE 0.0350, reservoir fraction 0.035.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 132 | 0.03 | 0.01 |
| 0.1-0.2 | 49 | 0.15 | 0.04 |
| 0.2-0.3 | 14 | 0.25 | 0.14 |
| 0.3-0.4 | 9 | 0.36 | 0.44 |
| 0.4-0.5 | 5 | 0.44 | 0.60 |
| 0.5-0.6 | 8 | 0.55 | 1.00 |
| 0.6-0.7 | 13 | 0.66 | 0.77 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 15 | 0.85 | 0.80 |
| 0.9-1.0 | 18 | 0.98 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0097 [-0.0294, +0.0047]
- lineament_between_candidate_and_nearest_well: -0.0126 [-0.0319, +0.0150]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**ik_mapml minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0331 [-0.0987, -0.0040] *
- lineament_between_candidate_and_nearest_well: +0.0268 [+0.0002, +0.0552] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
