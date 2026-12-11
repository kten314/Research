# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.065 | 0.213 | 0.071 | 0.966 | 0.84 | 66/338 | 16.2 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (unetcwf_f3): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 239 | 0.03 | 0.01 |
| 0.1-0.2 | 14 | 0.14 | 0.64 |
| 0.2-0.3 | 11 | 0.26 | 0.64 |
| 0.3-0.4 | 8 | 0.35 | 0.25 |
| 0.4-0.5 | 12 | 0.45 | 0.58 |
| 0.5-0.6 | 5 | 0.56 | 0.40 |
| 0.6-0.7 | 6 | 0.65 | 0.83 |
| 0.7-0.8 | 9 | 0.75 | 1.00 |
| 0.8-0.9 | 9 | 0.85 | 1.00 |
| 0.9-1.0 | 25 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0215 [-0.0457, +0.0130]
- lineament_between_candidate_and_nearest_well: +0.0288 [-0.0029, +0.0644]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**unetcwf_f3 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0073 [-0.0273, +0.0449]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0162, +0.0305]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
