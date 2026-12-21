# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.173 | 0.522 | 0.117 | 0.797 | 0.52 | 136/302 | 38.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik38): Brier 0.0530, ECE 0.0704, reservoir fraction 0.036.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.02 | 0.00 |
| 0.1-0.2 | 32 | 0.16 | 0.00 |
| 0.2-0.3 | 34 | 0.25 | 0.00 |
| 0.3-0.4 | 91 | 0.35 | 0.19 |
| 0.4-0.5 | 47 | 0.44 | 0.36 |
| 0.5-0.6 | 72 | 0.52 | 0.54 |
| 0.6-0.7 | 17 | 0.64 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0149 [-0.0355, +0.0668]
- lineament_between_candidate_and_nearest_well: -0.0172 [-0.0558, +0.0103]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**ik38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0012 [-0.0460, +0.0434]
- lineament_between_candidate_and_nearest_well: -0.0089 [-0.0552, +0.0172]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
