# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.190 | 0.571 | 0.076 | 0.603 | 0.34 | 24/348 | 57.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (np19apu): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 53 | 0.07 | 0.17 |
| 0.1-0.2 | 126 | 0.15 | 0.21 |
| 0.2-0.3 | 91 | 0.24 | 0.30 |
| 0.3-0.4 | 54 | 0.34 | 0.39 |
| 0.4-0.5 | 19 | 0.44 | 0.21 |
| 0.5-0.6 | 3 | 0.54 | 0.33 |
| 0.6-0.7 | 2 | 0.62 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0464 [-0.0814, +0.0191]
- lineament_between_candidate_and_nearest_well: -0.0599 [-0.1096, +0.0148]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**np19apu minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0198 [+0.0157, +0.0224] *
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0255, +0.0037]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
