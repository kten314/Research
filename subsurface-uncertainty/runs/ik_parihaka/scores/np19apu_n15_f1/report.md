# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.164 | 0.502 | 0.068 | 0.735 | 0.53 | 21/290 | 40.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19apu): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 84 | 0.07 | 0.08 |
| 0.1-0.2 | 109 | 0.14 | 0.18 |
| 0.2-0.3 | 51 | 0.25 | 0.37 |
| 0.3-0.4 | 25 | 0.35 | 0.56 |
| 0.4-0.5 | 12 | 0.45 | 0.33 |
| 0.5-0.6 | 6 | 0.54 | 0.67 |
| 0.6-0.7 | 3 | 0.63 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0010 [-0.0591, +0.0978]
- lineament_between_candidate_and_nearest_well: -0.0687 [-0.1430, +0.0086]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**np19apu minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0279 [+0.0006, +0.0669] *
- lineament_between_candidate_and_nearest_well: +0.0245 [-0.0080, +0.0557]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
