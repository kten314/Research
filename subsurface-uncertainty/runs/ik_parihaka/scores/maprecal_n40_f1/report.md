# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.058 | 0.216 | 0.047 | 0.973 | 0.84 | 79/290 | 8.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_maprecal): Brier 0.0420, ECE 0.0422, reservoir fraction 0.037.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 185 | 0.01 | 0.00 |
| 0.1-0.2 | 14 | 0.16 | 0.14 |
| 0.2-0.3 | 6 | 0.25 | 0.17 |
| 0.3-0.4 | 6 | 0.33 | 0.33 |
| 0.4-0.5 | 5 | 0.44 | 0.40 |
| 0.5-0.6 | 19 | 0.52 | 0.89 |
| 0.6-0.7 | 4 | 0.66 | 0.75 |
| 0.7-0.8 | 5 | 0.75 | 0.60 |
| 0.8-0.9 | 23 | 0.86 | 0.78 |
| 0.9-1.0 | 23 | 1.00 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0214 [-0.0546, +0.0519]
- lineament_between_candidate_and_nearest_well: -0.0307 [-0.0743, +0.0126]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**ik_maprecal minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0055 [-0.0282, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0354 [-0.0552, +0.0877]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
