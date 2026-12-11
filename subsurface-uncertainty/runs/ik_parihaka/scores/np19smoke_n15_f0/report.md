# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19smoke | 0.208 | 0.819 | 0.201 | 0.966 | 0.87 | 0/266 | 34.8 | np19smoke: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (np19smoke): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (np19smoke):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 266 | 0.02 | 0.22 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19smoke** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0393 [-0.3316, +0.1208]
- lineament_between_candidate_and_nearest_well: -0.0526 [-0.1294, -0.0000] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**np19smoke minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0163 [-0.0931, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0087 [-0.0239, -0.0001] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
