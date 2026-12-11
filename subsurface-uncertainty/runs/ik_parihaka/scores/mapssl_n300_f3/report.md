# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.090 | 0.411 | 0.089 | 0.939 | 0.83 | 72/302 | 19.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapssl): Brier 0.0577, ECE 0.0609, reservoir fraction 0.036.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 193 | 0.00 | 0.03 |
| 0.1-0.2 | 6 | 0.16 | 0.33 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 28 | 0.35 | 0.57 |
| 0.4-0.5 | 4 | 0.44 | 1.00 |
| 0.5-0.6 | 14 | 0.52 | 0.71 |
| 0.6-0.7 | 14 | 0.65 | 0.79 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |
| 0.8-0.9 | 17 | 0.85 | 1.00 |
| 0.9-1.0 | 20 | 0.97 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0041 [-0.0222, +0.0758]
- lineament_between_candidate_and_nearest_well: -0.0122 [-0.0530, +0.0185]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ik_mapssl minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0394, +0.0468]
- lineament_between_candidate_and_nearest_well: +0.0294 [-0.0002, +0.0538]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
