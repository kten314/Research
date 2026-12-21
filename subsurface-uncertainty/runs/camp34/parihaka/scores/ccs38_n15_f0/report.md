# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.389 | 1.028 | 0.465 | 0.584 | 0.30 | 261/266 | 81.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs38): Brier 0.0700, ECE 0.0797, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.34 | 0.00 |
| 0.4-0.5 | 11 | 0.44 | 0.00 |
| 0.5-0.6 | 41 | 0.53 | 0.15 |
| 0.6-0.7 | 91 | 0.65 | 0.25 |
| 0.7-0.8 | 57 | 0.75 | 0.23 |
| 0.8-0.9 | 55 | 0.84 | 0.25 |
| 0.9-1.0 | 6 | 0.94 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0105 [-0.0281, +0.1746]
- lineament_between_candidate_and_nearest_well: +0.0662 [-0.0351, +0.0765]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**ccs38 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0106 [-0.0449, +0.0583]
- lineament_between_candidate_and_nearest_well: -0.0179 [-0.0349, +0.0060]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
