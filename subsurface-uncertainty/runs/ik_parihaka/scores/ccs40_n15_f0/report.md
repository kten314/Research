# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.024 | 0.139 | 0.058 | 0.988 | 0.98 | 57/266 | 1.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs40): Brier 0.0458, ECE 0.0480, reservoir fraction 0.035.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 183 | 0.01 | 0.01 |
| 0.1-0.2 | 20 | 0.13 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 2 | 0.31 | 0.00 |
| 0.5-0.6 | 4 | 0.53 | 1.00 |
| 0.6-0.7 | 12 | 0.67 | 0.92 |
| 0.7-0.8 | 12 | 0.75 | 1.00 |
| 0.8-0.9 | 20 | 0.83 | 1.00 |
| 0.9-1.0 | 9 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0007 [-0.0142, +0.0368]
- lineament_between_candidate_and_nearest_well: -0.0105 [-0.0185, -0.0000] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**ccs40 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0238 [-0.0796, +0.2190]
- lineament_between_candidate_and_nearest_well: +0.0334 [-0.0050, +0.0870]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
