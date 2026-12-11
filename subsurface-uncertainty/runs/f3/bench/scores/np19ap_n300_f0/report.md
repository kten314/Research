# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.200 | 0.664 | 0.119 | 0.392 | 0.19 | 2/338 | 46.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19ap): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 133 | 0.07 | 0.32 |
| 0.1-0.2 | 165 | 0.14 | 0.17 |
| 0.2-0.3 | 33 | 0.24 | 0.21 |
| 0.3-0.4 | 5 | 0.34 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0659 [-0.1624, -0.0294] *
- lineament_between_candidate_and_nearest_well: +0.0344 [-0.0070, +0.0830]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**np19ap minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0517 [-0.1105, -0.0293] *
- lineament_between_candidate_and_nearest_well: +0.0190 [-0.0002, +0.0459]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
