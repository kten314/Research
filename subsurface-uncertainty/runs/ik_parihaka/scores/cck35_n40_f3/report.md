# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.101 | 0.334 | 0.066 | 0.933 | 0.78 | 74/302 | 23.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (cck35): Brier 0.0462, ECE 0.0465, reservoir fraction 0.036.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 156 | 0.02 | 0.00 |
| 0.1-0.2 | 34 | 0.15 | 0.21 |
| 0.2-0.3 | 14 | 0.25 | 0.64 |
| 0.3-0.4 | 24 | 0.35 | 0.46 |
| 0.4-0.5 | 11 | 0.44 | 0.45 |
| 0.5-0.6 | 12 | 0.53 | 0.75 |
| 0.6-0.7 | 22 | 0.65 | 0.77 |
| 0.7-0.8 | 9 | 0.75 | 0.67 |
| 0.8-0.9 | 10 | 0.86 | 0.90 |
| 0.9-1.0 | 10 | 0.96 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0061 [-0.0747, +0.0533]
- lineament_between_candidate_and_nearest_well: -0.0075 [-0.0403, +0.0123]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**cck35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0089 [-0.0539, +0.0630]
- lineament_between_candidate_and_nearest_well: +0.0450 [-0.0001, +0.0622]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
