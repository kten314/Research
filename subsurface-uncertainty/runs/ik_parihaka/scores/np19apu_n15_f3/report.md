# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.183 | 0.561 | 0.054 | 0.672 | 0.50 | 34/302 | 43.8 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19apu): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 58 | 0.07 | 0.21 |
| 0.1-0.2 | 98 | 0.15 | 0.15 |
| 0.2-0.3 | 71 | 0.25 | 0.27 |
| 0.3-0.4 | 41 | 0.34 | 0.41 |
| 0.4-0.5 | 26 | 0.45 | 0.58 |
| 0.5-0.6 | 6 | 0.53 | 0.50 |
| 0.6-0.7 | 2 | 0.65 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [-0.0124, +0.1008]
- lineament_between_candidate_and_nearest_well: -0.0207 [-0.0888, +0.0338]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**np19apu minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0088 [-0.0001, +0.0322]
- lineament_between_candidate_and_nearest_well: +0.0104 [-0.0211, +0.0341]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
