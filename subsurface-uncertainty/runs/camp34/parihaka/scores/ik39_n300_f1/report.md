# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.043 | 0.140 | 0.060 | 0.991 | 0.97 | 95/290 | 11.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 0.738 | 0.299 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.241 | 0.674 | 0.313 | 0.875 | 0.84 | 283/290 | 85.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik39): Brier 0.0373, ECE 0.0345, reservoir fraction 0.037.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 165 | 0.01 | 0.00 |
| 0.1-0.2 | 19 | 0.14 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.34 | 0.12 |
| 0.4-0.5 | 8 | 0.44 | 0.00 |
| 0.5-0.6 | 13 | 0.54 | 0.31 |
| 0.6-0.7 | 13 | 0.65 | 0.46 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.85 | 0.85 |
| 0.9-1.0 | 43 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0190 [-0.0000, +0.0259]
- lineament_between_candidate_and_nearest_well: -0.0371 [-0.0571, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0333 [+0.0267, +0.0373] *
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.0062, +0.0081]

**ik39 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0142 [-0.0340, -0.0095] *
- lineament_between_candidate_and_nearest_well: -0.0385 [-0.0558, -0.0012] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
