# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.038 | 0.136 | 0.050 | 0.987 | 1.00 | 101/348 | 11.2 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27s): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 208 | 0.02 | 0.00 |
| 0.1-0.2 | 28 | 0.14 | 0.14 |
| 0.2-0.3 | 6 | 0.26 | 0.00 |
| 0.3-0.4 | 5 | 0.33 | 0.20 |
| 0.4-0.5 | 10 | 0.46 | 0.10 |
| 0.5-0.6 | 8 | 0.56 | 0.12 |
| 0.6-0.7 | 5 | 0.66 | 0.80 |
| 0.7-0.8 | 11 | 0.75 | 0.82 |
| 0.8-0.9 | 15 | 0.86 | 1.00 |
| 0.9-1.0 | 52 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0027 [-0.0363, +0.0184]
- lineament_between_candidate_and_nearest_well: +0.0054 [-0.0047, +0.0233]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**tta27s minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0635 [-0.0142, +0.0876]
- lineament_between_candidate_and_nearest_well: +0.0636 [-0.0095, +0.1070]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
