# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.156 | 0.476 | 0.220 | 0.966 | 1.00 | 184/330 | 35.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0870, ECE 0.0838, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 82 | 0.02 | 0.00 |
| 0.1-0.2 | 38 | 0.15 | 0.03 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 15 | 0.35 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.00 |
| 0.5-0.6 | 17 | 0.53 | 0.18 |
| 0.6-0.7 | 27 | 0.65 | 0.07 |
| 0.7-0.8 | 15 | 0.75 | 0.13 |
| 0.8-0.9 | 33 | 0.85 | 0.27 |
| 0.9-1.0 | 86 | 0.99 | 0.93 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0386 [-0.0836, +0.1372]
- lineament_between_candidate_and_nearest_well: +0.0252 [-0.0004, +0.0350]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0371 [-0.0972, +0.1589]
- lineament_between_candidate_and_nearest_well: +0.0212 [-0.0163, +0.0334]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
