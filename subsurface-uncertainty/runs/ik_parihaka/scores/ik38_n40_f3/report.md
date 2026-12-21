# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.094 | 0.286 | 0.076 | 0.941 | 0.82 | 92/302 | 18.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik38): Brier 0.0406, ECE 0.0368, reservoir fraction 0.036.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 147 | 0.01 | 0.00 |
| 0.1-0.2 | 28 | 0.14 | 0.04 |
| 0.2-0.3 | 10 | 0.25 | 0.30 |
| 0.3-0.4 | 25 | 0.34 | 0.40 |
| 0.4-0.5 | 18 | 0.44 | 0.56 |
| 0.5-0.6 | 31 | 0.53 | 0.71 |
| 0.6-0.7 | 26 | 0.66 | 0.88 |
| 0.7-0.8 | 11 | 0.75 | 0.64 |
| 0.8-0.9 | 5 | 0.84 | 1.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0638, +0.0363]
- lineament_between_candidate_and_nearest_well: -0.0244 [-0.0541, -0.0029] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0051 [-0.0466, +0.0514]
- lineament_between_candidate_and_nearest_well: +0.0281 [-0.0035, +0.0474]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
