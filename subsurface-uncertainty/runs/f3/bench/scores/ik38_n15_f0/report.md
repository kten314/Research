# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.106 | 0.339 | 0.057 | 0.869 | 0.72 | 70/338 | 23.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik38): Brier 0.0273, ECE 0.0188, reservoir fraction 0.037.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.02 | 0.03 |
| 0.1-0.2 | 88 | 0.15 | 0.17 |
| 0.2-0.3 | 22 | 0.25 | 0.09 |
| 0.3-0.4 | 32 | 0.34 | 0.19 |
| 0.4-0.5 | 12 | 0.44 | 0.58 |
| 0.5-0.6 | 18 | 0.53 | 0.44 |
| 0.6-0.7 | 15 | 0.65 | 0.80 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.84 | 0.92 |
| 0.9-1.0 | 7 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0070 [-0.0373, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0255, +0.0245]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ik38 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0216 [-0.0147, +0.0637]
- lineament_between_candidate_and_nearest_well: -0.0007 [-0.0231, +0.0137]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
