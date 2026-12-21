# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.251 | 0.696 | 0.261 | 0.631 | 0.43 | 275/348 | 79.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.309 | 0.814 | 0.347 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.308 | 0.811 | 0.349 | 0.929 | 0.93 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs40): Brier 0.0865, ECE 0.0951, reservoir fraction 0.056.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 4 | 0.17 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 57 | 0.35 | 0.09 |
| 0.4-0.5 | 46 | 0.44 | 0.24 |
| 0.5-0.6 | 135 | 0.53 | 0.31 |
| 0.6-0.7 | 77 | 0.65 | 0.31 |
| 0.7-0.8 | 12 | 0.75 | 0.42 |
| 0.8-0.9 | 5 | 0.82 | 0.20 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0218 [-0.1515, +0.1395]
- lineament_between_candidate_and_nearest_well: +0.0021 [-0.0124, +0.1140]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0661 [+0.0000, +0.0856] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0067, +0.1025]

**ccs40 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0443 [-0.1515, +0.1306]
- lineament_between_candidate_and_nearest_well: -0.0053 [-0.0373, +0.0129]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
