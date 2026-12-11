# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.033 | 0.321 | 0.037 | 0.969 | 0.97 | 70/290 | 6.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 0.738 | 0.299 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.241 | 0.674 | 0.313 | 0.875 | 0.84 | 283/290 | 85.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapblk): Brier 0.0376, ECE 0.0375, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 215 | 0.00 | 0.01 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.34 | 0.75 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.56 | 1.00 |
| 0.8-0.9 | 4 | 0.88 | 0.50 |
| 0.9-1.0 | 63 | 1.00 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0029 [-0.0072, +0.0102]
- lineament_between_candidate_and_nearest_well: -0.0276 [-0.0379, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0333 [+0.0267, +0.0373] *
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.0062, +0.0081]

**ik_mapblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0304 [-0.0443, -0.0165] *
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.0460, -0.0012] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
