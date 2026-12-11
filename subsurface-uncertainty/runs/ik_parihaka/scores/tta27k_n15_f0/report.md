# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.077 | 0.216 | 0.123 | 0.981 | 0.91 | 47/266 | 11.6 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (tta27k): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.02 | 0.00 |
| 0.1-0.2 | 2 | 0.19 | 1.00 |
| 0.2-0.3 | 7 | 0.23 | 1.00 |
| 0.3-0.4 | 7 | 0.35 | 1.00 |
| 0.4-0.5 | 19 | 0.45 | 1.00 |
| 0.5-0.6 | 28 | 0.56 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0090 [-0.1125, +0.0555]
- lineament_between_candidate_and_nearest_well: -0.0279 [-0.0656, +0.0001]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**tta27k minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0140 [-0.0501, +0.1250]
- lineament_between_candidate_and_nearest_well: +0.0159 [-0.0001, +0.0399]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
