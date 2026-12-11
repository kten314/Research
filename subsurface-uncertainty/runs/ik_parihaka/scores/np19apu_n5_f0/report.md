# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.139 | 0.434 | 0.076 | 0.808 | 0.60 | 20/266 | 27.8 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19apu): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 46 | 0.07 | 0.02 |
| 0.1-0.2 | 98 | 0.15 | 0.10 |
| 0.2-0.3 | 66 | 0.24 | 0.21 |
| 0.3-0.4 | 36 | 0.34 | 0.50 |
| 0.4-0.5 | 16 | 0.45 | 0.75 |
| 0.5-0.6 | 4 | 0.54 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0680 [-0.1564, +0.0089]
- lineament_between_candidate_and_nearest_well: -0.0664 [-0.0813, +0.0118]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**np19apu minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0256 [+0.0023, +0.0532] *
- lineament_between_candidate_and_nearest_well: +0.0154 [-0.0042, +0.0187]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
