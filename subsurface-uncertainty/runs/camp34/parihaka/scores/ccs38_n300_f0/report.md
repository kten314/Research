# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.058 | 0.370 | 0.088 | 0.988 | 0.92 | 84/266 | 10.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.285 | 0.764 | 0.339 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.260 | 0.714 | 0.318 | 0.793 | 0.55 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs38): Brier 0.0451, ECE 0.0449, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 166 | 0.00 | 0.00 |
| 0.1-0.2 | 6 | 0.16 | 0.00 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.36 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 6 | 0.54 | 0.00 |
| 0.6-0.7 | 5 | 0.64 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 0.00 |
| 0.8-0.9 | 5 | 0.82 | 0.00 |
| 0.9-1.0 | 63 | 1.00 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0155 [-0.0674, +0.0108]
- lineament_between_candidate_and_nearest_well: -0.0038 [-0.0206, +0.0108]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0026, +0.0284]
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0067, +0.0040]

**ccs38 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0330 [-0.0642, -0.0068] *
- lineament_between_candidate_and_nearest_well: -0.0016 [-0.0145, +0.0167]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
