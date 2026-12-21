# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.101 | 0.348 | 0.059 | 0.928 | 0.85 | 135/330 | 24.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs40): Brier 0.0696, ECE 0.0544, reservoir fraction 0.101.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 144 | 0.01 | 0.01 |
| 0.1-0.2 | 18 | 0.15 | 0.06 |
| 0.2-0.3 | 6 | 0.25 | 0.17 |
| 0.3-0.4 | 27 | 0.33 | 0.22 |
| 0.4-0.5 | 15 | 0.44 | 0.27 |
| 0.5-0.6 | 22 | 0.53 | 0.27 |
| 0.6-0.7 | 28 | 0.66 | 0.71 |
| 0.7-0.8 | 26 | 0.75 | 0.81 |
| 0.8-0.9 | 37 | 0.84 | 0.86 |
| 0.9-1.0 | 7 | 0.95 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0549 [-0.1266, -0.0264] *
- lineament_between_candidate_and_nearest_well: +0.0209 [+0.0058, +0.0280] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**ccs40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0534 [-0.0975, -0.0024] *
- lineament_between_candidate_and_nearest_well: +0.0169 [-0.0186, +0.0251]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
