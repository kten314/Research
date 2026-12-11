# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.057 | 0.195 | 0.069 | 0.982 | 0.95 | 97/330 | 11.0 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (unetcwf_f3): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 185 | 0.03 | 0.00 |
| 0.1-0.2 | 20 | 0.14 | 0.05 |
| 0.2-0.3 | 10 | 0.25 | 0.30 |
| 0.3-0.4 | 18 | 0.35 | 0.39 |
| 0.4-0.5 | 7 | 0.45 | 0.71 |
| 0.5-0.6 | 16 | 0.55 | 0.75 |
| 0.6-0.7 | 16 | 0.66 | 0.75 |
| 0.7-0.8 | 18 | 0.75 | 0.94 |
| 0.8-0.9 | 25 | 0.83 | 1.00 |
| 0.9-1.0 | 15 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0072 [-0.0321, +0.0525]
- lineament_between_candidate_and_nearest_well: +0.0026 [-0.0282, +0.0389]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**unetcwf_f3 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0140 [-0.0649, +0.0628]
- lineament_between_candidate_and_nearest_well: -0.0120 [-0.0651, +0.0493]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
