# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.090 | 0.586 | 0.102 | 0.924 | 0.82 | 72/302 | 17.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_maprecal): Brier 0.0502, ECE 0.0508, reservoir fraction 0.036.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 210 | 0.00 | 0.04 |
| 0.1-0.2 | 3 | 0.17 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.67 |
| 0.3-0.4 | 14 | 0.36 | 0.79 |
| 0.4-0.5 | 6 | 0.44 | 1.00 |
| 0.5-0.6 | 11 | 0.52 | 0.82 |
| 0.6-0.7 | 16 | 0.65 | 0.88 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 10 | 0.84 | 0.70 |
| 0.9-1.0 | 28 | 0.99 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0016 [-0.0303, +0.0727]
- lineament_between_candidate_and_nearest_well: -0.0098 [-0.0476, +0.0252]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ik_maprecal minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0005 [-0.0531, +0.0524]
- lineament_between_candidate_and_nearest_well: +0.0318 [-0.0002, +0.0526]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
