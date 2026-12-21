# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.093 | 0.288 | 0.122 | 0.960 | 1.00 | 139/330 | 23.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs39): Brier 0.0768, ECE 0.0714, reservoir fraction 0.101.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 97 | 0.03 | 0.00 |
| 0.1-0.2 | 44 | 0.15 | 0.00 |
| 0.2-0.3 | 14 | 0.25 | 0.21 |
| 0.3-0.4 | 36 | 0.35 | 0.11 |
| 0.4-0.5 | 13 | 0.44 | 0.23 |
| 0.5-0.6 | 19 | 0.52 | 0.21 |
| 0.6-0.7 | 16 | 0.65 | 0.31 |
| 0.7-0.8 | 7 | 0.75 | 0.14 |
| 0.8-0.9 | 16 | 0.84 | 0.62 |
| 0.9-1.0 | 68 | 0.98 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0465 [-0.1119, +0.0038]
- lineament_between_candidate_and_nearest_well: +0.0179 [-0.0012, +0.0271]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**ccs39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0450 [-0.0873, +0.0290]
- lineament_between_candidate_and_nearest_well: +0.0138 [-0.0219, +0.0241]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
