# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.038 | 0.127 | 0.039 | 0.990 | 0.97 | 81/290 | 7.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik39): Brier 0.0264, ECE 0.0211, reservoir fraction 0.037.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 177 | 0.01 | 0.00 |
| 0.1-0.2 | 22 | 0.15 | 0.05 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 6 | 0.35 | 0.17 |
| 0.4-0.5 | 5 | 0.44 | 0.40 |
| 0.5-0.6 | 7 | 0.53 | 0.29 |
| 0.6-0.7 | 10 | 0.64 | 0.60 |
| 0.7-0.8 | 11 | 0.75 | 0.91 |
| 0.8-0.9 | 19 | 0.84 | 0.95 |
| 0.9-1.0 | 29 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0020 [-0.0072, +0.0059]
- lineament_between_candidate_and_nearest_well: -0.0359 [-0.0420, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**ik39 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0188 [-0.0685, +0.0069]
- lineament_between_candidate_and_nearest_well: +0.0079 [-0.0513, +0.0654]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
