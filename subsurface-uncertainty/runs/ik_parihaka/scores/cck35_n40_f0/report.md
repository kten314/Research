# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.026 | 0.308 | 0.055 | 0.981 | 0.91 | 64/266 | 2.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (cck35): Brier 0.0485, ECE 0.0504, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 174 | 0.01 | 0.00 |
| 0.1-0.2 | 18 | 0.14 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.34 | 0.00 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 16 | 0.86 | 1.00 |
| 0.9-1.0 | 45 | 0.98 | 0.89 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0167 [+0.0005, +0.0962] *
- lineament_between_candidate_and_nearest_well: -0.0141 [-0.0207, +0.0007]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**cck35 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0260 [-0.0077, +0.1326]
- lineament_between_candidate_and_nearest_well: +0.0095 [-0.0079, +0.0145]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
