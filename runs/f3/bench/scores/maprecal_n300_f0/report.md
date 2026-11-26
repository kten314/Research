# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.197 | 1.384 | 0.185 | 0.838 | 0.66 | 148/338 | 39.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_maprecal): Brier 0.0447, ECE 0.0447, reservoir fraction 0.037.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 127 | 0.00 | 0.02 |
| 0.1-0.2 | 25 | 0.16 | 0.12 |
| 0.2-0.3 | 11 | 0.25 | 0.09 |
| 0.3-0.4 | 27 | 0.36 | 0.15 |
| 0.4-0.5 | 19 | 0.44 | 0.32 |
| 0.5-0.6 | 21 | 0.53 | 0.43 |
| 0.6-0.7 | 18 | 0.65 | 0.39 |
| 0.7-0.8 | 4 | 0.75 | 0.00 |
| 0.8-0.9 | 8 | 0.85 | 0.00 |
| 0.9-1.0 | 78 | 0.99 | 0.58 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1134 [-0.0022, +0.2119]
- lineament_between_candidate_and_nearest_well: +0.0041 [-0.0707, +0.0770]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik_maprecal minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1276 [+0.0008, +0.2375] *
- lineament_between_candidate_and_nearest_well: -0.0112 [-0.0639, +0.0399]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
