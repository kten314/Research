# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.087 | 0.346 | 0.106 | 0.955 | 0.97 | 42/290 | 17.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik39): Brier 0.0335, ECE 0.0263, reservoir fraction 0.037.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 151 | 0.02 | 0.02 |
| 0.1-0.2 | 56 | 0.16 | 0.05 |
| 0.2-0.3 | 21 | 0.25 | 0.33 |
| 0.3-0.4 | 20 | 0.33 | 0.80 |
| 0.4-0.5 | 8 | 0.44 | 0.88 |
| 0.5-0.6 | 10 | 0.53 | 1.00 |
| 0.6-0.7 | 10 | 0.65 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.83 | 1.00 |
| 0.9-1.0 | 4 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0491 [-0.0215, +0.1113]
- lineament_between_candidate_and_nearest_well: -0.0441 [-0.0663, -0.0030] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**ik39 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [-0.0060, +0.0764]
- lineament_between_candidate_and_nearest_well: +0.0220 [-0.0080, +0.0445]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
