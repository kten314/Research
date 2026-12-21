# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.176 | 0.594 | 0.232 | 0.915 | 0.82 | 199/330 | 41.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs38): Brier 0.0819, ECE 0.0799, reservoir fraction 0.101.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 45 | 0.03 | 0.00 |
| 0.1-0.2 | 44 | 0.15 | 0.00 |
| 0.2-0.3 | 13 | 0.25 | 0.00 |
| 0.3-0.4 | 29 | 0.34 | 0.03 |
| 0.4-0.5 | 18 | 0.44 | 0.06 |
| 0.5-0.6 | 23 | 0.54 | 0.04 |
| 0.6-0.7 | 26 | 0.65 | 0.15 |
| 0.7-0.8 | 18 | 0.75 | 0.61 |
| 0.8-0.9 | 66 | 0.84 | 0.65 |
| 0.9-1.0 | 48 | 0.96 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0560 [-0.0952, +0.1078]
- lineament_between_candidate_and_nearest_well: +0.0249 [-0.0081, +0.0404]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**ccs38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0545 [-0.1077, +0.1295]
- lineament_between_candidate_and_nearest_well: +0.0209 [-0.0173, +0.0379]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
