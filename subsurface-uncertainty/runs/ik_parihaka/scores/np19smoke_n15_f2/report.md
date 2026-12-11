# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19smoke | 0.234 | 0.932 | 0.225 | 0.759 | 0.47 | 0/273 | 40.2 | np19smoke: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19smoke): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19smoke):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 273 | 0.02 | 0.25 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19smoke** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0910 [-0.0467, +0.2247]
- lineament_between_candidate_and_nearest_well: -0.0619 [-0.1044, -0.0000] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**np19smoke minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0559 [-0.0300, +0.1405]
- lineament_between_candidate_and_nearest_well: -0.0408 [-0.0698, -0.0006] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
