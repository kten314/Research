# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.142 | 0.476 | 0.153 | 0.931 | 0.78 | 15/290 | 33.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs36): Brier 0.0582, ECE 0.0617, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.02 | 0.04 |
| 0.1-0.2 | 47 | 0.15 | 0.53 |
| 0.2-0.3 | 13 | 0.25 | 0.69 |
| 0.3-0.4 | 14 | 0.34 | 0.93 |
| 0.4-0.5 | 7 | 0.44 | 1.00 |
| 0.5-0.6 | 7 | 0.54 | 1.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0695 [-0.1481, +0.0388]
- lineament_between_candidate_and_nearest_well: -0.0962 [-0.1737, -0.0008] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**ccs36 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0709 [-0.1502, +0.0345]
- lineament_between_candidate_and_nearest_well: -0.1033 [-0.1863, -0.0001] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
