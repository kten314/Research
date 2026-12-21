# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.192 | 0.786 | 0.147 | 0.742 | 0.45 | 15/302 | 43.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik39): Brier 0.0449, ECE 0.0481, reservoir fraction 0.036.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 165 | 0.02 | 0.15 |
| 0.1-0.2 | 64 | 0.16 | 0.38 |
| 0.2-0.3 | 33 | 0.25 | 0.39 |
| 0.3-0.4 | 25 | 0.34 | 0.36 |
| 0.4-0.5 | 4 | 0.44 | 1.00 |
| 0.5-0.6 | 9 | 0.51 | 0.67 |
| 0.6-0.7 | 2 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0990 [-0.0211, +0.2146]
- lineament_between_candidate_and_nearest_well: -0.0426 [-0.0659, +0.0078]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**ik39 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0828 [-0.0282, +0.1888]
- lineament_between_candidate_and_nearest_well: -0.0343 [-0.0641, +0.0097]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
