# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.104 | 0.522 | 0.072 | 0.863 | 0.75 | 57/338 | 24.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik38): Brier 0.0234, ECE 0.0144, reservoir fraction 0.037.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 178 | 0.01 | 0.07 |
| 0.1-0.2 | 57 | 0.16 | 0.18 |
| 0.2-0.3 | 19 | 0.25 | 0.05 |
| 0.3-0.4 | 27 | 0.35 | 0.37 |
| 0.4-0.5 | 11 | 0.44 | 0.36 |
| 0.5-0.6 | 14 | 0.53 | 0.64 |
| 0.6-0.7 | 10 | 0.66 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 11 | 0.85 | 1.00 |
| 0.9-1.0 | 5 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0152 [-0.0467, +0.0289]
- lineament_between_candidate_and_nearest_well: +0.0345 [-0.0096, +0.0756]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik38 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0009 [-0.0288, +0.0418]
- lineament_between_candidate_and_nearest_well: +0.0191 [-0.0028, +0.0385]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
