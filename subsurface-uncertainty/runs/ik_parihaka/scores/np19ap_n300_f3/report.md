# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.246 | 0.868 | 0.201 | 0.358 | 0.15 | 0/302 | 49.2 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19ap): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 212 | 0.06 | 0.32 |
| 0.1-0.2 | 72 | 0.14 | 0.17 |
| 0.2-0.3 | 14 | 0.23 | 0.14 |
| 0.3-0.4 | 4 | 0.31 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0391 [-0.0811, +0.0475]
- lineament_between_candidate_and_nearest_well: -0.0974 [-0.1834, -0.0022] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**np19ap minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0412 [-0.0887, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0558 [-0.0944, -0.0024] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
