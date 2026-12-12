# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.168 | 0.568 | 0.219 | 0.960 | 0.96 | 182/348 | 38.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs37): Brier 0.0623, ECE 0.0617, reservoir fraction 0.056.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 125 | 0.02 | 0.00 |
| 0.1-0.2 | 23 | 0.15 | 0.04 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.35 | 0.00 |
| 0.4-0.5 | 8 | 0.44 | 0.38 |
| 0.5-0.6 | 15 | 0.54 | 0.20 |
| 0.6-0.7 | 23 | 0.67 | 0.00 |
| 0.7-0.8 | 17 | 0.75 | 0.00 |
| 0.8-0.9 | 26 | 0.84 | 0.08 |
| 0.9-1.0 | 93 | 0.98 | 0.85 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1435 [+0.0204, +0.2423] *
- lineament_between_candidate_and_nearest_well: -0.0186 [-0.0214, +0.0158]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**ccs37 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2634 [+0.0602, +0.3256] *
- lineament_between_candidate_and_nearest_well: -0.0198 [-0.0331, +0.0126]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
