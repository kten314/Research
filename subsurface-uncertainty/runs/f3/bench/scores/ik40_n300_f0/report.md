# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.101 | 0.577 | 0.077 | 0.861 | 0.76 | 60/338 | 23.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik40): Brier 0.0229, ECE 0.0134, reservoir fraction 0.037.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 188 | 0.01 | 0.07 |
| 0.1-0.2 | 53 | 0.15 | 0.17 |
| 0.2-0.3 | 19 | 0.25 | 0.05 |
| 0.3-0.4 | 18 | 0.35 | 0.39 |
| 0.4-0.5 | 11 | 0.44 | 0.36 |
| 0.5-0.6 | 12 | 0.53 | 0.50 |
| 0.6-0.7 | 11 | 0.66 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 14 | 0.83 | 1.00 |
| 0.9-1.0 | 8 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0167 [-0.0513, +0.0314]
- lineament_between_candidate_and_nearest_well: +0.0344 [-0.0127, +0.0785]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik40 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0025 [-0.0301, +0.0438]
- lineament_between_candidate_and_nearest_well: +0.0191 [-0.0059, +0.0414]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
