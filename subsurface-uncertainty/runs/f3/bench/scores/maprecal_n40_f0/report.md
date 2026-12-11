# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.307 | 3.103 | 0.294 | 0.715 | 0.43 | 195/338 | 62.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_maprecal): Brier 0.0604, ECE 0.0643, reservoir fraction 0.037.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 99 | 0.00 | 0.02 |
| 0.1-0.2 | 5 | 0.19 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 38 | 0.36 | 0.37 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 43 | 0.51 | 0.14 |
| 0.6-0.7 | 40 | 0.63 | 0.38 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 1 | 0.88 | 0.00 |
| 0.9-1.0 | 109 | 1.00 | 0.38 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1619 [+0.0562, +0.3457] *
- lineament_between_candidate_and_nearest_well: -0.0201 [-0.1133, +0.0051]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**ik_maprecal minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1695 [+0.0698, +0.4242] *
- lineament_between_candidate_and_nearest_well: -0.0350 [-0.1259, -0.0072] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
