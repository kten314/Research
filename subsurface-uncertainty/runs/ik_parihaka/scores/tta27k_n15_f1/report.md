# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.085 | 0.269 | 0.130 | 0.983 | 0.97 | 43/290 | 16.2 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (tta27k): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 160 | 0.04 | 0.00 |
| 0.1-0.2 | 55 | 0.14 | 0.11 |
| 0.2-0.3 | 19 | 0.25 | 0.53 |
| 0.3-0.4 | 12 | 0.35 | 0.83 |
| 0.4-0.5 | 10 | 0.45 | 1.00 |
| 0.5-0.6 | 20 | 0.54 | 1.00 |
| 0.6-0.7 | 4 | 0.64 | 1.00 |
| 0.7-0.8 | 6 | 0.74 | 1.00 |
| 0.8-0.9 | 4 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0235 [-0.0667, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0656 [-0.1221, +0.0079]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**tta27k minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0054 [-0.0848, +0.0564]
- lineament_between_candidate_and_nearest_well: +0.0277 [-0.0327, +0.0766]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
