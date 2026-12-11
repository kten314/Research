# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.141 | 0.433 | 0.081 | 0.820 | 0.58 | 10/266 | 30.8 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19apu): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 90 | 0.07 | 0.04 |
| 0.1-0.2 | 100 | 0.14 | 0.13 |
| 0.2-0.3 | 42 | 0.25 | 0.45 |
| 0.3-0.4 | 24 | 0.34 | 0.58 |
| 0.4-0.5 | 7 | 0.44 | 0.86 |
| 0.5-0.6 | 3 | 0.52 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0161 [-0.1637, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0363 [-0.0862, +0.0030]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**np19apu minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0070 [-0.0277, +0.0709]
- lineament_between_candidate_and_nearest_well: +0.0076 [+0.0013, +0.0193] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
