# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.187 | 0.571 | 0.091 | 0.685 | 0.53 | 12/302 | 47.0 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19apu): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 76 | 0.07 | 0.20 |
| 0.1-0.2 | 122 | 0.15 | 0.17 |
| 0.2-0.3 | 58 | 0.24 | 0.33 |
| 0.3-0.4 | 34 | 0.35 | 0.59 |
| 0.4-0.5 | 9 | 0.43 | 0.56 |
| 0.5-0.6 | 1 | 0.53 | 1.00 |
| 0.6-0.7 | 2 | 0.61 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0147 [-0.1026, +0.0809]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0116, +0.0892]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**np19apu minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0235 [-0.0351, +0.0995]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0586, +0.0241]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
