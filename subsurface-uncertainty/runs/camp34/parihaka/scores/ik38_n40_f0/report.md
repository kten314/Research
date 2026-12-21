# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.182 | 0.547 | 0.252 | 0.893 | 0.64 | 164/266 | 42.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.298 | 0.790 | 0.357 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.286 | 0.765 | 0.346 | 0.783 | 0.74 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik38): Brier 0.0565, ECE 0.0654, reservoir fraction 0.035.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 3 | 0.04 | 0.00 |
| 0.1-0.2 | 14 | 0.17 | 0.00 |
| 0.2-0.3 | 23 | 0.25 | 0.00 |
| 0.3-0.4 | 62 | 0.34 | 0.00 |
| 0.4-0.5 | 28 | 0.44 | 0.04 |
| 0.5-0.6 | 71 | 0.53 | 0.25 |
| 0.6-0.7 | 39 | 0.65 | 0.49 |
| 0.7-0.8 | 19 | 0.75 | 0.74 |
| 0.8-0.9 | 7 | 0.81 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0324 [-0.0215, +0.0829]
- lineament_between_candidate_and_nearest_well: +0.0002 [-0.0380, +0.0236]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [+0.0095, +0.0335] *
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0001, +0.0231]

**ik38 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0133 [-0.0550, +0.0618]
- lineament_between_candidate_and_nearest_well: -0.0080 [-0.0439, +0.0093]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
