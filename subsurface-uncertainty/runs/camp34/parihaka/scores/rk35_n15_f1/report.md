# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.188 | 1.340 | 0.158 | 0.685 | 0.43 | 37/290 | 38.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (rk35): Brier 0.0563, ECE 0.0599, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 185 | 0.01 | 0.16 |
| 0.1-0.2 | 40 | 0.15 | 0.33 |
| 0.2-0.3 | 13 | 0.25 | 0.31 |
| 0.3-0.4 | 15 | 0.34 | 0.40 |
| 0.4-0.5 | 7 | 0.44 | 0.71 |
| 0.5-0.6 | 11 | 0.54 | 0.18 |
| 0.6-0.7 | 5 | 0.66 | 0.20 |
| 0.7-0.8 | 4 | 0.75 | 0.75 |
| 0.8-0.9 | 8 | 0.84 | 0.62 |
| 0.9-1.0 | 2 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0711 [-0.1649, +0.0551]
- lineament_between_candidate_and_nearest_well: -0.0947 [-0.1790, +0.0139]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**rk35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0725 [-0.1670, +0.0509]
- lineament_between_candidate_and_nearest_well: -0.1018 [-0.1916, +0.0145]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
