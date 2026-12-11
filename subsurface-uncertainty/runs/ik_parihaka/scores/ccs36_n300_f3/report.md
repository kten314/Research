# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.088 | 0.440 | 0.073 | 0.935 | 0.83 | 74/302 | 16.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs36): Brier 0.0542, ECE 0.0549, reservoir fraction 0.036.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.00 | 0.03 |
| 0.1-0.2 | 14 | 0.14 | 0.21 |
| 0.2-0.3 | 8 | 0.25 | 0.62 |
| 0.3-0.4 | 11 | 0.34 | 0.55 |
| 0.4-0.5 | 5 | 0.44 | 0.80 |
| 0.5-0.6 | 8 | 0.53 | 0.88 |
| 0.6-0.7 | 11 | 0.67 | 0.82 |
| 0.7-0.8 | 6 | 0.75 | 0.83 |
| 0.8-0.9 | 15 | 0.86 | 0.73 |
| 0.9-1.0 | 29 | 0.97 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0053 [-0.0217, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0111 [-0.0609, +0.0199]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ccs36 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0031 [-0.0361, +0.0493]
- lineament_between_candidate_and_nearest_well: +0.0305 [-0.0002, +0.0602]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
