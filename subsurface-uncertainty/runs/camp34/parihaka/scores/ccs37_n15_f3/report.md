# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.169 | 0.509 | 0.035 | 0.742 | 0.48 | 53/302 | 41.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs37): Brier 0.0478, ECE 0.0553, reservoir fraction 0.036.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 15 | 0.05 | 0.00 |
| 0.1-0.2 | 78 | 0.16 | 0.08 |
| 0.2-0.3 | 59 | 0.25 | 0.24 |
| 0.3-0.4 | 97 | 0.34 | 0.34 |
| 0.4-0.5 | 23 | 0.44 | 0.48 |
| 0.5-0.6 | 23 | 0.52 | 0.52 |
| 0.6-0.7 | 6 | 0.64 | 0.83 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0420 [-0.0395, +0.1238]
- lineament_between_candidate_and_nearest_well: -0.0160 [-0.0256, +0.0147]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**ccs37 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0258 [-0.0466, +0.0980]
- lineament_between_candidate_and_nearest_well: -0.0077 [-0.0295, +0.0129]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
