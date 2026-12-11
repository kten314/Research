# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.089 | 0.433 | 0.082 | 0.926 | 0.77 | 79/302 | 20.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_maprecal): Brier 0.0629, ECE 0.0658, reservoir fraction 0.036.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 196 | 0.00 | 0.03 |
| 0.1-0.2 | 6 | 0.16 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 18 | 0.35 | 0.89 |
| 0.4-0.5 | 10 | 0.44 | 0.60 |
| 0.5-0.6 | 15 | 0.52 | 0.73 |
| 0.6-0.7 | 19 | 0.63 | 0.63 |
| 0.7-0.8 | 5 | 0.75 | 0.60 |
| 0.8-0.9 | 9 | 0.83 | 1.00 |
| 0.9-1.0 | 21 | 0.99 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0119 [-0.0965, +0.0407]
- lineament_between_candidate_and_nearest_well: -0.0029 [-0.0356, +0.0197]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik_maprecal minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0031 [-0.0868, +0.0663]
- lineament_between_candidate_and_nearest_well: +0.0497 [-0.0059, +0.0662]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
