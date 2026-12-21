# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.149 | 0.467 | 0.111 | 0.785 | 0.69 | 79/348 | 36.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs39): Brier 0.0563, ECE 0.0489, reservoir fraction 0.056.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 25 | 0.02 | 0.04 |
| 0.1-0.2 | 88 | 0.16 | 0.12 |
| 0.2-0.3 | 51 | 0.25 | 0.12 |
| 0.3-0.4 | 105 | 0.34 | 0.21 |
| 0.4-0.5 | 30 | 0.44 | 0.30 |
| 0.5-0.6 | 31 | 0.52 | 0.68 |
| 0.6-0.7 | 11 | 0.66 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0063 [-0.0270, +0.0504]
- lineament_between_candidate_and_nearest_well: +0.0041 [-0.0009, +0.0120]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**ccs39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1136 [+0.0164, +0.1396] *
- lineament_between_candidate_and_nearest_well: +0.0028 [-0.0081, +0.0061]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
