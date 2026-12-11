# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.034 | 0.154 | 0.067 | 0.988 | 0.98 | 55/266 | 2.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs36): Brier 0.0511, ECE 0.0538, reservoir fraction 0.035.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 202 | 0.01 | 0.00 |
| 0.1-0.2 | 5 | 0.14 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.50 |
| 0.3-0.4 | 2 | 0.34 | 1.00 |
| 0.4-0.5 | 5 | 0.44 | 1.00 |
| 0.5-0.6 | 7 | 0.53 | 1.00 |
| 0.6-0.7 | 17 | 0.66 | 0.94 |
| 0.7-0.8 | 7 | 0.75 | 1.00 |
| 0.8-0.9 | 14 | 0.83 | 1.00 |
| 0.9-1.0 | 5 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0264, +0.0550]
- lineament_between_candidate_and_nearest_well: -0.0175 [-0.0367, +0.0000]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**ccs36 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0267 [-0.0625, +0.2054]
- lineament_between_candidate_and_nearest_well: +0.0264 [-0.0015, +0.0688]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
