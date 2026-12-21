# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.096 | 0.284 | 0.080 | 0.941 | 0.78 | 83/302 | 18.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik40): Brier 0.0404, ECE 0.0365, reservoir fraction 0.036.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 157 | 0.01 | 0.00 |
| 0.1-0.2 | 20 | 0.14 | 0.05 |
| 0.2-0.3 | 11 | 0.25 | 0.36 |
| 0.3-0.4 | 31 | 0.34 | 0.42 |
| 0.4-0.5 | 16 | 0.44 | 0.69 |
| 0.5-0.6 | 28 | 0.53 | 0.71 |
| 0.6-0.7 | 22 | 0.66 | 0.91 |
| 0.7-0.8 | 11 | 0.75 | 0.64 |
| 0.8-0.9 | 5 | 0.84 | 1.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0104 [-0.0626, +0.0361]
- lineament_between_candidate_and_nearest_well: -0.0253 [-0.0551, -0.0027] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik40 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0046 [-0.0440, +0.0480]
- lineament_between_candidate_and_nearest_well: +0.0272 [-0.0025, +0.0463]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
