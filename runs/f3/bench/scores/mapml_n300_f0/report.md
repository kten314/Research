# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.100 | 0.369 | 0.137 | 0.939 | 0.82 | 116/338 | 23.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapml): Brier 0.0340, ECE 0.0335, reservoir fraction 0.037.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 52 | 0.05 | 0.00 |
| 0.1-0.2 | 84 | 0.16 | 0.02 |
| 0.2-0.3 | 41 | 0.25 | 0.02 |
| 0.3-0.4 | 45 | 0.34 | 0.11 |
| 0.4-0.5 | 18 | 0.44 | 0.11 |
| 0.5-0.6 | 32 | 0.53 | 0.44 |
| 0.6-0.7 | 5 | 0.66 | 0.40 |
| 0.7-0.8 | 6 | 0.75 | 0.50 |
| 0.8-0.9 | 25 | 0.85 | 0.80 |
| 0.9-1.0 | 30 | 0.97 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0006 [-0.0087, +0.0184]
- lineament_between_candidate_and_nearest_well: +0.0193 [-0.0111, +0.0535]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik_mapml minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0149 [-0.0024, +0.0558]
- lineament_between_candidate_and_nearest_well: +0.0039 [-0.0246, +0.0209]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
