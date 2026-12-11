# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.083 | 0.271 | 0.091 | 0.954 | 0.83 | 123/348 | 22.0 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (tta27s): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 167 | 0.06 | 0.00 |
| 0.1-0.2 | 27 | 0.14 | 0.15 |
| 0.2-0.3 | 17 | 0.24 | 0.06 |
| 0.3-0.4 | 14 | 0.35 | 0.21 |
| 0.4-0.5 | 14 | 0.45 | 0.21 |
| 0.5-0.6 | 16 | 0.55 | 0.38 |
| 0.6-0.7 | 21 | 0.65 | 0.52 |
| 0.7-0.8 | 22 | 0.75 | 0.50 |
| 0.8-0.9 | 12 | 0.85 | 0.92 |
| 0.9-1.0 | 38 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0574 [-0.0145, +0.1029]
- lineament_between_candidate_and_nearest_well: +0.0115 [-0.0024, +0.0313]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**tta27s minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0422 [-0.0254, +0.1057]
- lineament_between_candidate_and_nearest_well: +0.0327 [-0.0024, +0.0480]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
