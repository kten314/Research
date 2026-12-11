# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.178 | 0.569 | 0.104 | 0.597 | 0.30 | 3/266 | 35.0 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19ap): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.05 | 0.19 |
| 0.1-0.2 | 97 | 0.14 | 0.22 |
| 0.2-0.3 | 30 | 0.23 | 0.30 |
| 0.3-0.4 | 10 | 0.35 | 0.30 |
| 0.4-0.5 | 2 | 0.48 | 0.50 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0244 [-0.2450, +0.0948]
- lineament_between_candidate_and_nearest_well: -0.0488 [-0.1175, +0.0008]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**np19ap minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0013 [-0.0198, +0.0060]
- lineament_between_candidate_and_nearest_well: -0.0049 [-0.0120, +0.0007]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
