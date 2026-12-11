# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.144 | 0.617 | 0.082 | 0.836 | 0.64 | 90/290 | 29.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (cck35): Brier 0.0678, ECE 0.0718, reservoir fraction 0.037.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 124 | 0.01 | 0.03 |
| 0.1-0.2 | 32 | 0.16 | 0.19 |
| 0.2-0.3 | 14 | 0.25 | 0.14 |
| 0.3-0.4 | 30 | 0.34 | 0.30 |
| 0.4-0.5 | 12 | 0.44 | 0.50 |
| 0.5-0.6 | 17 | 0.52 | 0.29 |
| 0.6-0.7 | 16 | 0.64 | 0.69 |
| 0.7-0.8 | 9 | 0.75 | 0.67 |
| 0.8-0.9 | 18 | 0.85 | 0.44 |
| 0.9-1.0 | 18 | 0.98 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0136 [-0.0611, +0.0937]
- lineament_between_candidate_and_nearest_well: -0.0363 [-0.0839, +0.0282]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**cck35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0122 [-0.0559, +0.0890]
- lineament_between_candidate_and_nearest_well: -0.0434 [-0.0965, +0.0280]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
