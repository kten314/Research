# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.187 | 0.577 | 0.090 | 0.525 | 0.28 | 4/338 | 48.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19apu): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 61 | 0.08 | 0.20 |
| 0.1-0.2 | 184 | 0.15 | 0.21 |
| 0.2-0.3 | 78 | 0.24 | 0.33 |
| 0.3-0.4 | 11 | 0.34 | 0.09 |
| 0.4-0.5 | 4 | 0.46 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0639 [-0.1612, -0.0185] *
- lineament_between_candidate_and_nearest_well: +0.0298 [-0.0069, +0.0680]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**np19apu minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0497 [-0.1093, -0.0185] *
- lineament_between_candidate_and_nearest_well: +0.0145 [-0.0001, +0.0396]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
