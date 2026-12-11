# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.194 | 0.616 | 0.135 | 0.628 | 0.36 | 0/273 | 40.2 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19ap): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 143 | 0.06 | 0.20 |
| 0.1-0.2 | 101 | 0.14 | 0.27 |
| 0.2-0.3 | 22 | 0.23 | 0.27 |
| 0.3-0.4 | 7 | 0.35 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0699 [-0.0475, +0.1753]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0796, +0.0137]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**np19ap minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0348 [-0.0333, +0.0911]
- lineament_between_candidate_and_nearest_well: -0.0184 [-0.0449, +0.0243]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
