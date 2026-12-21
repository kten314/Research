# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.083 | 0.334 | 0.049 | 0.928 | 0.75 | 73/273 | 13.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik38): Brier 0.0435, ECE 0.0415, reservoir fraction 0.035.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 156 | 0.01 | 0.01 |
| 0.1-0.2 | 26 | 0.15 | 0.04 |
| 0.2-0.3 | 11 | 0.25 | 0.36 |
| 0.3-0.4 | 7 | 0.32 | 0.57 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 6 | 0.55 | 1.00 |
| 0.6-0.7 | 16 | 0.67 | 0.69 |
| 0.7-0.8 | 23 | 0.75 | 0.74 |
| 0.8-0.9 | 22 | 0.83 | 0.73 |
| 0.9-1.0 | 3 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [-0.0351, +0.0882]
- lineament_between_candidate_and_nearest_well: +0.0103 [-0.0059, +0.0284]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**ik38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0067 [-0.0011, +0.0653]
- lineament_between_candidate_and_nearest_well: +0.0169 [+0.0001, +0.0358] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
