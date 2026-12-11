# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.206 | 0.610 | 0.054 | 0.587 | 0.41 | 17/330 | 57.0 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19apu): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 17 | 0.07 | 0.24 |
| 0.1-0.2 | 99 | 0.15 | 0.24 |
| 0.2-0.3 | 123 | 0.25 | 0.29 |
| 0.3-0.4 | 74 | 0.34 | 0.34 |
| 0.4-0.5 | 13 | 0.46 | 0.46 |
| 0.5-0.6 | 4 | 0.52 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1226 [-0.1472, +0.0138]
- lineament_between_candidate_and_nearest_well: -0.0126 [-0.0723, +0.0307]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**np19apu minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0402 [+0.0037, +0.0525] *
- lineament_between_candidate_and_nearest_well: +0.0016 [-0.0045, +0.0139]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
