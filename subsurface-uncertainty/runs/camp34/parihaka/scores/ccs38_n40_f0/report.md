# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.247 | 0.686 | 0.321 | 0.771 | 0.55 | 218/266 | 66.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.298 | 0.790 | 0.357 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.286 | 0.765 | 0.346 | 0.783 | 0.74 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs38): Brier 0.0633, ECE 0.0726, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.00 | 0.00 |
| 0.1-0.2 | 3 | 0.17 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 35 | 0.35 | 0.06 |
| 0.4-0.5 | 31 | 0.44 | 0.13 |
| 0.5-0.6 | 89 | 0.53 | 0.16 |
| 0.6-0.7 | 68 | 0.65 | 0.26 |
| 0.7-0.8 | 16 | 0.75 | 0.56 |
| 0.8-0.9 | 13 | 0.83 | 0.77 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0157 [-0.0170, +0.0451]
- lineament_between_candidate_and_nearest_well: +0.0309 [-0.0133, +0.0403]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [+0.0095, +0.0335] *
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0001, +0.0231]

**ccs38 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0034 [-0.0291, +0.0312]
- lineament_between_candidate_and_nearest_well: +0.0228 [-0.0160, +0.0347]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
