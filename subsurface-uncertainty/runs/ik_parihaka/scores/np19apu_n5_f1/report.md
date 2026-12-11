# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.158 | 0.483 | 0.059 | 0.752 | 0.55 | 31/290 | 39.4 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19apu): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.07 | 0.04 |
| 0.1-0.2 | 101 | 0.15 | 0.15 |
| 0.2-0.3 | 63 | 0.25 | 0.21 |
| 0.3-0.4 | 41 | 0.34 | 0.61 |
| 0.4-0.5 | 16 | 0.45 | 0.44 |
| 0.5-0.6 | 11 | 0.54 | 0.45 |
| 0.6-0.7 | 4 | 0.65 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0482 [-0.1092, +0.0155]
- lineament_between_candidate_and_nearest_well: -0.0034 [-0.0199, +0.0262]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**np19apu minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0131 [-0.0124, +0.0243]
- lineament_between_candidate_and_nearest_well: -0.0162 [-0.0263, -0.0064] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
