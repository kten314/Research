# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.170 | 0.522 | 0.091 | 0.729 | 0.52 | 14/290 | 38.6 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19apu): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 117 | 0.06 | 0.13 |
| 0.1-0.2 | 101 | 0.14 | 0.18 |
| 0.2-0.3 | 40 | 0.24 | 0.50 |
| 0.3-0.4 | 18 | 0.34 | 0.44 |
| 0.4-0.5 | 9 | 0.45 | 0.56 |
| 0.5-0.6 | 4 | 0.53 | 0.75 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0022 [-0.0439, +0.0290]
- lineament_between_candidate_and_nearest_well: -0.0487 [-0.1136, +0.0387]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**np19apu minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0230 [-0.0554, -0.0027] *
- lineament_between_candidate_and_nearest_well: -0.0049 [-0.0144, +0.0286]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
