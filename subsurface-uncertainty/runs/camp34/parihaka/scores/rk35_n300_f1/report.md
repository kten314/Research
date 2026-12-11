# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.041 | 0.497 | 0.039 | 0.946 | 0.95 | 71/290 | 6.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 0.738 | 0.299 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.241 | 0.674 | 0.313 | 0.875 | 0.84 | 283/290 | 85.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (rk35): Brier 0.0439, ECE 0.0440, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 218 | 0.00 | 0.03 |
| 0.1-0.2 | 1 | 0.19 | 0.00 |
| 0.5-0.6 | 2 | 0.56 | 0.50 |
| 0.6-0.7 | 5 | 0.68 | 0.60 |
| 0.8-0.9 | 4 | 0.81 | 1.00 |
| 0.9-1.0 | 60 | 1.00 | 0.93 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0103 [+0.0000, +0.0216]
- lineament_between_candidate_and_nearest_well: -0.0333 [-0.0499, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0333 [+0.0267, +0.0373] *
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.0062, +0.0081]

**rk35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0230 [-0.0360, -0.0051] *
- lineament_between_candidate_and_nearest_well: -0.0348 [-0.0580, -0.0012] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
