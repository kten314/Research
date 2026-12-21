# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.168 | 0.552 | 0.074 | 0.726 | 0.44 | 58/273 | 36.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.155 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.315 | 0.931 | 0.71 | 76/273 | 17.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs38): Brier 0.0515, ECE 0.0670, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 11 | 0.05 | 0.09 |
| 0.1-0.2 | 58 | 0.17 | 0.07 |
| 0.2-0.3 | 55 | 0.25 | 0.13 |
| 0.3-0.4 | 91 | 0.34 | 0.31 |
| 0.4-0.5 | 23 | 0.44 | 0.30 |
| 0.5-0.6 | 30 | 0.52 | 0.57 |
| 0.6-0.7 | 5 | 0.62 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0068 [-0.0581, +0.0600]
- lineament_between_candidate_and_nearest_well: +0.0165 [-0.0250, +0.0434]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0006 [-0.0403, +0.0270]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0076, +0.0136]

**ccs38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0074 [-0.0178, +0.0319]
- lineament_between_candidate_and_nearest_well: +0.0116 [-0.0174, +0.0431]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
