# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.106 | 0.522 | 0.103 | 0.931 | 0.71 | 115/273 | 19.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs38): Brier 0.0586, ECE 0.0631, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 133 | 0.00 | 0.00 |
| 0.1-0.2 | 8 | 0.16 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.36 | 0.00 |
| 0.4-0.5 | 11 | 0.44 | 0.09 |
| 0.5-0.6 | 13 | 0.54 | 0.23 |
| 0.6-0.7 | 25 | 0.66 | 0.56 |
| 0.7-0.8 | 13 | 0.75 | 0.85 |
| 0.8-0.9 | 25 | 0.82 | 0.76 |
| 0.9-1.0 | 28 | 0.96 | 0.68 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0520 [-0.0382, +0.1250]
- lineament_between_candidate_and_nearest_well: -0.0201 [-0.0329, +0.0261]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**ccs38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0169 [-0.0215, +0.0965]
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0053, +0.0351]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
