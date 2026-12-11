# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.090 | 0.325 | 0.184 | 0.975 | 0.91 | 82/290 | 8.8 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn23): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 50 | 0.08 | 0.00 |
| 0.1-0.2 | 66 | 0.14 | 0.00 |
| 0.2-0.3 | 59 | 0.25 | 0.03 |
| 0.3-0.4 | 32 | 0.34 | 0.06 |
| 0.4-0.5 | 26 | 0.45 | 0.50 |
| 0.5-0.6 | 29 | 0.55 | 0.90 |
| 0.6-0.7 | 17 | 0.64 | 0.94 |
| 0.7-0.8 | 5 | 0.74 | 1.00 |
| 0.8-0.9 | 6 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0126 [-0.0042, +0.0318]
- lineament_between_candidate_and_nearest_well: +0.0022 [-0.0040, +0.0119]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**pfn23 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0740 [+0.0151, +0.1282] *
- lineament_between_candidate_and_nearest_well: -0.0106 [-0.0278, -0.0017] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
