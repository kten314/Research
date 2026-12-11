# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.100 | 0.517 | 0.079 | 0.917 | 0.82 | 75/302 | 20.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs36): Brier 0.0485, ECE 0.0485, reservoir fraction 0.036.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 194 | 0.01 | 0.04 |
| 0.1-0.2 | 15 | 0.15 | 0.33 |
| 0.2-0.3 | 8 | 0.25 | 0.38 |
| 0.3-0.4 | 10 | 0.34 | 0.70 |
| 0.4-0.5 | 7 | 0.44 | 0.71 |
| 0.5-0.6 | 13 | 0.53 | 0.62 |
| 0.6-0.7 | 11 | 0.65 | 0.82 |
| 0.7-0.8 | 7 | 0.75 | 0.86 |
| 0.8-0.9 | 17 | 0.85 | 0.88 |
| 0.9-1.0 | 20 | 0.97 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0152 [-0.1111, +0.0422]
- lineament_between_candidate_and_nearest_well: +0.0030 [-0.0305, +0.0278]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ccs36 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0003 [-0.0992, +0.0637]
- lineament_between_candidate_and_nearest_well: +0.0555 [+0.0000, +0.0719] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
