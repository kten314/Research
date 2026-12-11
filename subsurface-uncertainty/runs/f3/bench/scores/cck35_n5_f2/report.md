# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.133 | 0.412 | 0.187 | 0.965 | 0.96 | 172/348 | 35.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.185 | 0.554 | 0.210 | 0.972 | 0.94 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (cck35): Brier 0.0620, ECE 0.0610, reservoir fraction 0.056.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 120 | 0.02 | 0.00 |
| 0.1-0.2 | 27 | 0.15 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 21 | 0.35 | 0.10 |
| 0.4-0.5 | 10 | 0.44 | 0.20 |
| 0.5-0.6 | 22 | 0.52 | 0.05 |
| 0.6-0.7 | 25 | 0.65 | 0.12 |
| 0.7-0.8 | 16 | 0.75 | 0.19 |
| 0.8-0.9 | 25 | 0.84 | 0.36 |
| 0.9-1.0 | 74 | 0.98 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1121 [+0.0154, +0.2068] *
- lineament_between_candidate_and_nearest_well: -0.0146 [-0.0175, +0.0112]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1199 [-0.1640, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0059, +0.0182]

**cck35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2320 [+0.0366, +0.2914] *
- lineament_between_candidate_and_nearest_well: -0.0158 [-0.0316, +0.0080]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
