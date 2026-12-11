# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.248 | 2.229 | 0.227 | 0.515 | 0.27 | 2/302 | 48.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapmlv): Brier 0.0425, ECE 0.0493, reservoir fraction 0.036.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 235 | 0.02 | 0.26 |
| 0.1-0.2 | 56 | 0.15 | 0.34 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 7 | 0.35 | 0.14 |
| 0.5-0.6 | 2 | 0.56 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0487 [-0.1275, +0.0584]
- lineament_between_candidate_and_nearest_well: -0.1254 [-0.1955, -0.0017] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik_mapmlv minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0338 [-0.0873, +0.0191]
- lineament_between_candidate_and_nearest_well: -0.0728 [-0.0943, -0.0016] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
