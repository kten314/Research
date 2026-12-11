# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.118 | 0.369 | 0.087 | 0.911 | 0.78 | 44/290 | 22.6 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (unetcwf): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 90 | 0.05 | 0.00 |
| 0.1-0.2 | 95 | 0.15 | 0.14 |
| 0.2-0.3 | 32 | 0.25 | 0.22 |
| 0.3-0.4 | 29 | 0.33 | 0.45 |
| 0.4-0.5 | 25 | 0.45 | 0.84 |
| 0.5-0.6 | 10 | 0.56 | 0.70 |
| 0.6-0.7 | 8 | 0.65 | 1.00 |
| 0.7-0.8 | 1 | 0.77 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0259 [-0.0680, +0.0280]
- lineament_between_candidate_and_nearest_well: +0.0075 [-0.0005, +0.0235]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**unetcwf minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0354 [-0.0067, +0.0636]
- lineament_between_candidate_and_nearest_well: -0.0053 [-0.0122, -0.0001] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
