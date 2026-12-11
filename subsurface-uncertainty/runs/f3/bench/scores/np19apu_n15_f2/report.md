# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.194 | 0.582 | 0.057 | 0.552 | 0.36 | 23/348 | 56.0 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19apu): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 37 | 0.07 | 0.16 |
| 0.1-0.2 | 114 | 0.15 | 0.25 |
| 0.2-0.3 | 120 | 0.25 | 0.24 |
| 0.3-0.4 | 54 | 0.34 | 0.35 |
| 0.4-0.5 | 18 | 0.44 | 0.22 |
| 0.5-0.6 | 4 | 0.52 | 0.50 |
| 0.6-0.7 | 1 | 0.65 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0267 [-0.0270, +0.0739]
- lineament_between_candidate_and_nearest_well: -0.0528 [-0.0607, +0.0339]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**np19apu minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0114 [-0.0229, +0.0430]
- lineament_between_candidate_and_nearest_well: -0.0317 [-0.0362, +0.0267]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
