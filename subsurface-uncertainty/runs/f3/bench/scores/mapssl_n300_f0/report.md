# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.125 | 0.958 | 0.117 | 0.867 | 0.76 | 101/338 | 27.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapssl): Brier 0.0311, ECE 0.0360, reservoir fraction 0.037.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 165 | 0.00 | 0.05 |
| 0.1-0.2 | 36 | 0.16 | 0.17 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 26 | 0.34 | 0.12 |
| 0.4-0.5 | 17 | 0.44 | 0.12 |
| 0.5-0.6 | 9 | 0.51 | 0.44 |
| 0.6-0.7 | 5 | 0.68 | 0.20 |
| 0.8-0.9 | 3 | 0.85 | 0.33 |
| 0.9-1.0 | 67 | 1.00 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0762 [+0.0129, +0.1414] *
- lineament_between_candidate_and_nearest_well: -0.0002 [-0.0530, +0.0525]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik_mapssl minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0904 [+0.0159, +0.1745] *
- lineament_between_candidate_and_nearest_well: -0.0156 [-0.0523, +0.0184]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
