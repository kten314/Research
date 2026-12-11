# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_map | 0.101 | 0.312 | 0.131 | 0.952 | 0.82 | 72/302 | 18.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_map): Brier 0.0378, ECE 0.0365, reservoir fraction 0.036.

Reliability (ik_map):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 129 | 0.03 | 0.00 |
| 0.1-0.2 | 55 | 0.16 | 0.02 |
| 0.2-0.3 | 16 | 0.25 | 0.31 |
| 0.3-0.4 | 30 | 0.35 | 0.53 |
| 0.4-0.5 | 22 | 0.44 | 0.77 |
| 0.5-0.6 | 20 | 0.53 | 1.00 |
| 0.6-0.7 | 15 | 0.65 | 0.80 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 9 | 0.81 | 0.67 |
| 0.9-1.0 | 4 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_map** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0122 [-0.0042, +0.0779]
- lineament_between_candidate_and_nearest_well: -0.0271 [-0.0634, +0.0056]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ik_map minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0100 [-0.0228, +0.0424]
- lineament_between_candidate_and_nearest_well: +0.0146 [+0.0006, +0.0265] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
