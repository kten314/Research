# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.035 | 0.117 | 0.044 | 0.992 | 0.98 | 66/290 | 7.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (cck35): Brier 0.0316, ECE 0.0299, reservoir fraction 0.037.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.01 | 0.00 |
| 0.1-0.2 | 12 | 0.13 | 0.25 |
| 0.2-0.3 | 12 | 0.25 | 0.25 |
| 0.3-0.4 | 5 | 0.34 | 0.60 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.54 | 0.60 |
| 0.6-0.7 | 11 | 0.66 | 0.91 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 17 | 0.84 | 1.00 |
| 0.9-1.0 | 26 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0050 [-0.0058, +0.0168]
- lineament_between_candidate_and_nearest_well: -0.0330 [-0.0603, +0.0001]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**cck35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0157 [-0.0567, +0.0058]
- lineament_between_candidate_and_nearest_well: +0.0108 [-0.0471, +0.0441]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
