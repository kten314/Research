# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.159 | 0.490 | 0.126 | 0.832 | 0.57 | 5/266 | 32.8 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19ap): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 190 | 0.05 | 0.11 |
| 0.1-0.2 | 47 | 0.14 | 0.38 |
| 0.2-0.3 | 19 | 0.25 | 0.63 |
| 0.3-0.4 | 5 | 0.34 | 0.60 |
| 0.4-0.5 | 4 | 0.43 | 0.75 |
| 0.7-0.8 | 1 | 0.74 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1025 [-0.2335, +0.0028]
- lineament_between_candidate_and_nearest_well: -0.0962 [-0.1185, +0.0021]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**np19ap minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0089 [-0.0240, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0144 [-0.0185, +0.0020]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
