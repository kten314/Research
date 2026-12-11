# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.184 | 1.843 | 0.189 | 0.819 | 0.66 | 115/338 | 31.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (rk35): Brier 0.0486, ECE 0.0531, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.01 | 0.06 |
| 0.1-0.2 | 39 | 0.16 | 0.08 |
| 0.2-0.3 | 9 | 0.25 | 0.11 |
| 0.3-0.4 | 36 | 0.35 | 0.11 |
| 0.4-0.5 | 8 | 0.44 | 0.25 |
| 0.5-0.6 | 6 | 0.51 | 0.33 |
| 0.6-0.7 | 6 | 0.67 | 0.33 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 5 | 0.82 | 0.40 |
| 0.9-1.0 | 89 | 1.00 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1031 [+0.0011, +0.2133] *
- lineament_between_candidate_and_nearest_well: +0.0076 [-0.0599, +0.0750]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**rk35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1173 [+0.0061, +0.2389] *
- lineament_between_candidate_and_nearest_well: -0.0078 [-0.0532, +0.0379]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
