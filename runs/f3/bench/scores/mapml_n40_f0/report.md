# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.092 | 1.139 | 0.094 | 0.906 | 0.75 | 87/338 | 16.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapml): Brier 0.0444, ECE 0.0451, reservoir fraction 0.037.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 243 | 0.00 | 0.03 |
| 0.1-0.2 | 3 | 0.15 | 0.67 |
| 0.2-0.3 | 2 | 0.25 | 0.50 |
| 0.3-0.4 | 3 | 0.33 | 0.67 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 3 | 0.50 | 0.33 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.8-0.9 | 2 | 0.84 | 1.00 |
| 0.9-1.0 | 80 | 1.00 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0649 [-0.0917, +0.0142]
- lineament_between_candidate_and_nearest_well: +0.0325 [+0.0026, +0.0661] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**ik_mapml minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0573 [-0.0784, +0.0728]
- lineament_between_candidate_and_nearest_well: +0.0176 [-0.0177, +0.0588]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
