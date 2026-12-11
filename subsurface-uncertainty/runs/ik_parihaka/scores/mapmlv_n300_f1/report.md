# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.199 | 1.444 | 0.166 | 0.706 | 0.47 | 73/290 | 38.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapmlv): Brier 0.0422, ECE 0.0396, reservoir fraction 0.037.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.01 | 0.14 |
| 0.1-0.2 | 24 | 0.13 | 0.21 |
| 0.2-0.3 | 14 | 0.25 | 0.43 |
| 0.3-0.4 | 17 | 0.36 | 0.24 |
| 0.4-0.5 | 13 | 0.44 | 0.31 |
| 0.5-0.6 | 6 | 0.54 | 0.50 |
| 0.6-0.7 | 12 | 0.67 | 0.33 |
| 0.7-0.8 | 7 | 0.75 | 0.43 |
| 0.8-0.9 | 14 | 0.85 | 0.50 |
| 0.9-1.0 | 21 | 0.98 | 0.57 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0981 [-0.0229, +0.1936]
- lineament_between_candidate_and_nearest_well: -0.0196 [-0.1211, +0.0866]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**ik_mapmlv minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0774 [-0.0169, +0.1449]
- lineament_between_candidate_and_nearest_well: +0.0243 [-0.0596, +0.0959]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
