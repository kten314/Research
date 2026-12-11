# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.151 | 0.484 | 0.072 | 0.766 | 0.59 | 27/290 | 31.8 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (np19a): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 132 | 0.06 | 0.09 |
| 0.1-0.2 | 70 | 0.15 | 0.19 |
| 0.2-0.3 | 40 | 0.24 | 0.38 |
| 0.3-0.4 | 21 | 0.34 | 0.43 |
| 0.4-0.5 | 15 | 0.44 | 0.73 |
| 0.5-0.6 | 5 | 0.54 | 0.60 |
| 0.6-0.7 | 4 | 0.66 | 1.00 |
| 0.7-0.8 | 3 | 0.72 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0283 [-0.0882, +0.0620]
- lineament_between_candidate_and_nearest_well: +0.0107 [-0.0054, +0.0305]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**np19a minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0330 [-0.0133, +0.0646]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0054, +0.0024]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
