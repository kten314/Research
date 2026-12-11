# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.135 | 0.417 | 0.074 | 0.843 | 0.62 | 13/266 | 28.0 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19apu): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 89 | 0.07 | 0.04 |
| 0.1-0.2 | 103 | 0.15 | 0.14 |
| 0.2-0.3 | 40 | 0.25 | 0.38 |
| 0.3-0.4 | 21 | 0.35 | 0.62 |
| 0.4-0.5 | 10 | 0.45 | 1.00 |
| 0.5-0.6 | 3 | 0.53 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0278 [-0.1113, +0.0043]
- lineament_between_candidate_and_nearest_well: -0.0512 [-0.0681, +0.0036]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**np19apu minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0185 [-0.0543, -0.0001] *
- lineament_between_candidate_and_nearest_well: -0.0276 [-0.0363, +0.0015]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
