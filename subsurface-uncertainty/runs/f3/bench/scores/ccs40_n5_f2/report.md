# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.143 | 0.454 | 0.110 | 0.802 | 0.71 | 77/348 | 33.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs40): Brier 0.0543, ECE 0.0478, reservoir fraction 0.056.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 27 | 0.02 | 0.04 |
| 0.1-0.2 | 90 | 0.16 | 0.12 |
| 0.2-0.3 | 53 | 0.25 | 0.11 |
| 0.3-0.4 | 101 | 0.34 | 0.20 |
| 0.4-0.5 | 28 | 0.44 | 0.36 |
| 0.5-0.6 | 27 | 0.53 | 0.67 |
| 0.6-0.7 | 13 | 0.64 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0023 [-0.0226, +0.0520]
- lineament_between_candidate_and_nearest_well: +0.0047 [-0.0001, +0.0124]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**ccs40 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1176 [+0.0180, +0.1451] *
- lineament_between_candidate_and_nearest_well: +0.0035 [-0.0076, +0.0069]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
