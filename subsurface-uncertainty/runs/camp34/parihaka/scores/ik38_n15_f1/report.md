# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.205 | 0.590 | 0.186 | 0.678 | 0.47 | 186/290 | 56.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik38): Brier 0.0551, ECE 0.0665, reservoir fraction 0.037.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 6 | 0.04 | 0.00 |
| 0.1-0.2 | 38 | 0.16 | 0.00 |
| 0.2-0.3 | 18 | 0.25 | 0.00 |
| 0.3-0.4 | 42 | 0.35 | 0.24 |
| 0.4-0.5 | 49 | 0.44 | 0.29 |
| 0.5-0.6 | 100 | 0.53 | 0.33 |
| 0.6-0.7 | 34 | 0.65 | 0.35 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 1 | 0.81 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0470 [-0.0062, +0.0997]
- lineament_between_candidate_and_nearest_well: -0.0253 [-0.0569, +0.0214]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**ik38 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0455 [-0.0020, +0.0946]
- lineament_between_candidate_and_nearest_well: -0.0324 [-0.0695, +0.0143]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
