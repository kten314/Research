# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.252 | 2.599 | 0.242 | 0.520 | 0.23 | 3/302 | 47.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapmlv): Brier 0.0374, ECE 0.0388, reservoir fraction 0.036.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 260 | 0.02 | 0.26 |
| 0.1-0.2 | 33 | 0.14 | 0.33 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.31 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0349 [-0.0853, +0.0805]
- lineament_between_candidate_and_nearest_well: -0.1052 [-0.2044, -0.0024] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ik_mapmlv minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0370 [-0.0815, -0.0012] *
- lineament_between_candidate_and_nearest_well: -0.0636 [-0.1155, -0.0028] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
