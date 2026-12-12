# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.197 | 0.568 | 0.264 | 0.850 | 0.75 | 219/334 | 59.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs37): Brier 0.0458, ECE 0.0530, reservoir fraction 0.058.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.03 | 0.00 |
| 0.1-0.2 | 25 | 0.15 | 0.00 |
| 0.2-0.3 | 32 | 0.25 | 0.03 |
| 0.3-0.4 | 56 | 0.35 | 0.11 |
| 0.4-0.5 | 40 | 0.44 | 0.12 |
| 0.5-0.6 | 61 | 0.53 | 0.20 |
| 0.6-0.7 | 45 | 0.65 | 0.20 |
| 0.7-0.8 | 14 | 0.75 | 0.50 |
| 0.8-0.9 | 35 | 0.84 | 0.66 |
| 0.9-1.0 | 24 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0825 [+0.0439, +0.1115] *
- lineament_between_candidate_and_nearest_well: -0.0109 [-0.0302, +0.0685]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ccs37 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0749 [+0.0223, +0.1546] *
- lineament_between_candidate_and_nearest_well: -0.0248 [-0.0389, +0.0134]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
