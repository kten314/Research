# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 723 (dense).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_dense | 0.070 | 0.534 | 0.057 | 0.951 | 0.87 | 85/302 | 12.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.199 | 0.588 | 0.036 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.169 | 0.514 | 0.072 | 0.816 | 0.78 | 19/302 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_dense): Brier 0.0466, ECE 0.0470, reservoir fraction 0.036.

Reliability (ik_dense):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 193 | 0.00 | 0.01 |
| 0.1-0.2 | 3 | 0.17 | 0.33 |
| 0.2-0.3 | 2 | 0.25 | 0.50 |
| 0.3-0.4 | 19 | 0.35 | 0.37 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 8 | 0.54 | 0.75 |
| 0.6-0.7 | 13 | 0.65 | 0.85 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 9 | 0.84 | 1.00 |
| 0.9-1.0 | 49 | 0.99 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_dense** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0112 [-0.0431, +0.0429]
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0296, +0.0022]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0105, +0.0620]
- lineament_between_candidate_and_nearest_well: -0.0155 [-0.0335, +0.0137]

**ik_dense minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0066 [-0.0755, +0.0425]
- lineament_between_candidate_and_nearest_well: +0.0026 [-0.0168, +0.0234]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
