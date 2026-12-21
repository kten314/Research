# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.187 | 0.571 | 0.288 | 0.929 | 0.98 | 206/330 | 45.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik38): Brier 0.0878, ECE 0.0917, reservoir fraction 0.101.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.03 | 0.00 |
| 0.1-0.2 | 15 | 0.17 | 0.00 |
| 0.2-0.3 | 37 | 0.25 | 0.03 |
| 0.3-0.4 | 70 | 0.34 | 0.01 |
| 0.4-0.5 | 24 | 0.44 | 0.17 |
| 0.5-0.6 | 33 | 0.54 | 0.21 |
| 0.6-0.7 | 36 | 0.64 | 0.14 |
| 0.7-0.8 | 17 | 0.75 | 0.12 |
| 0.8-0.9 | 15 | 0.83 | 0.00 |
| 0.9-1.0 | 81 | 0.99 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0573 [-0.0958, +0.0829]
- lineament_between_candidate_and_nearest_well: +0.0205 [-0.0103, +0.0361]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**ik38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0558 [-0.1139, +0.1046]
- lineament_between_candidate_and_nearest_well: +0.0165 [-0.0183, +0.0341]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
