# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.096 | 0.289 | 0.077 | 0.939 | 0.78 | 86/302 | 18.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik39): Brier 0.0427, ECE 0.0398, reservoir fraction 0.036.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 150 | 0.01 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.04 |
| 0.2-0.3 | 9 | 0.25 | 0.33 |
| 0.3-0.4 | 31 | 0.34 | 0.42 |
| 0.4-0.5 | 16 | 0.44 | 0.62 |
| 0.5-0.6 | 31 | 0.53 | 0.71 |
| 0.6-0.7 | 22 | 0.66 | 0.91 |
| 0.7-0.8 | 13 | 0.75 | 0.69 |
| 0.8-0.9 | 3 | 0.85 | 1.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0108 [-0.0639, +0.0356]
- lineament_between_candidate_and_nearest_well: -0.0248 [-0.0543, -0.0029] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik39 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0042 [-0.0454, +0.0479]
- lineament_between_candidate_and_nearest_well: +0.0278 [-0.0036, +0.0472]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
