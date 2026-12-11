# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.193 | 0.568 | 0.198 | 0.841 | 0.54 | 159/338 | 42.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_maprecal): Brier 0.0587, ECE 0.0609, reservoir fraction 0.037.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 95 | 0.00 | 0.02 |
| 0.1-0.2 | 34 | 0.17 | 0.00 |
| 0.2-0.3 | 15 | 0.25 | 0.00 |
| 0.3-0.4 | 35 | 0.36 | 0.23 |
| 0.4-0.5 | 15 | 0.44 | 0.27 |
| 0.5-0.6 | 33 | 0.53 | 0.52 |
| 0.6-0.7 | 25 | 0.65 | 0.24 |
| 0.7-0.8 | 13 | 0.75 | 0.15 |
| 0.8-0.9 | 17 | 0.87 | 0.18 |
| 0.9-1.0 | 56 | 0.98 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1174 [-0.0293, +0.2020]
- lineament_between_candidate_and_nearest_well: -0.0153 [-0.0562, +0.0243]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ik_maprecal minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1319 [-0.0112, +0.2501]
- lineament_between_candidate_and_nearest_well: -0.0160 [-0.0580, +0.0149]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
