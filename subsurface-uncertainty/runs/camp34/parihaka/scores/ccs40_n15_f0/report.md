# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.193 | 0.584 | 0.145 | 0.433 | 0.21 | 26/266 | 40.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs40): Brier 0.0421, ECE 0.0489, reservoir fraction 0.035.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 10 | 0.06 | 0.30 |
| 0.1-0.2 | 67 | 0.17 | 0.22 |
| 0.2-0.3 | 63 | 0.25 | 0.33 |
| 0.3-0.4 | 100 | 0.34 | 0.14 |
| 0.4-0.5 | 15 | 0.44 | 0.27 |
| 0.5-0.6 | 10 | 0.51 | 0.10 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0099 [-0.2105, +0.1098]
- lineament_between_candidate_and_nearest_well: -0.0863 [-0.1012, +0.0184]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**ccs40 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0309 [-0.4300, +0.1895]
- lineament_between_candidate_and_nearest_well: -0.1704 [-0.2001, +0.0180]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
