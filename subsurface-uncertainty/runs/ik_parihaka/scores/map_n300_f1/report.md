# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_map | 0.121 | 0.376 | 0.065 | 0.866 | 0.67 | 39/290 | 25.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_map): Brier 0.0376, ECE 0.0351, reservoir fraction 0.037.

Reliability (ik_map):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 95 | 0.04 | 0.00 |
| 0.1-0.2 | 62 | 0.16 | 0.16 |
| 0.2-0.3 | 39 | 0.25 | 0.31 |
| 0.3-0.4 | 55 | 0.33 | 0.29 |
| 0.4-0.5 | 10 | 0.44 | 0.40 |
| 0.5-0.6 | 14 | 0.53 | 0.93 |
| 0.6-0.7 | 11 | 0.66 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_map** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0342 [-0.0213, +0.0925]
- lineament_between_candidate_and_nearest_well: -0.0420 [-0.0948, +0.0048]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**ik_map minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0134 [-0.0108, +0.0371]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0187, +0.0109]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
