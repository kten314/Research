# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.047 | 0.154 | 0.087 | 0.996 | 1.00 | 61/290 | 5.4 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn21): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.01 | 0.00 |
| 0.1-0.2 | 11 | 0.14 | 0.18 |
| 0.2-0.3 | 10 | 0.25 | 0.50 |
| 0.3-0.4 | 7 | 0.37 | 0.29 |
| 0.4-0.5 | 7 | 0.45 | 1.00 |
| 0.5-0.6 | 10 | 0.56 | 1.00 |
| 0.6-0.7 | 19 | 0.64 | 1.00 |
| 0.7-0.8 | 12 | 0.75 | 1.00 |
| 0.8-0.9 | 4 | 0.87 | 1.00 |
| 0.9-1.0 | 9 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0132 [-0.0083, +0.0387]
- lineament_between_candidate_and_nearest_well: -0.0357 [-0.0753, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**pfn21 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0075 [-0.0283, +0.0074]
- lineament_between_candidate_and_nearest_well: +0.0081 [-0.0403, +0.0315]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
