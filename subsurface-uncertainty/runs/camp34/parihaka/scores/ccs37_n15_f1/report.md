# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.134 | 0.432 | 0.151 | 0.886 | 0.81 | 68/290 | 22.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs37): Brier 0.0493, ECE 0.0570, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 18 | 0.05 | 0.00 |
| 0.1-0.2 | 63 | 0.16 | 0.03 |
| 0.2-0.3 | 55 | 0.25 | 0.07 |
| 0.3-0.4 | 86 | 0.34 | 0.20 |
| 0.4-0.5 | 31 | 0.44 | 0.52 |
| 0.5-0.6 | 31 | 0.53 | 0.81 |
| 0.6-0.7 | 6 | 0.66 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0129 [-0.0633, +0.0661]
- lineament_between_candidate_and_nearest_well: -0.0428 [-0.0802, -0.0003] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**ccs37 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0144 [-0.0654, +0.0618]
- lineament_between_candidate_and_nearest_well: -0.0499 [-0.0929, -0.0005] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
