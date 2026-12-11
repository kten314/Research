# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.077 | 0.239 | 0.125 | 0.990 | 0.97 | 136/348 | 19.2 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (unetcwf_f3): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 168 | 0.02 | 0.00 |
| 0.1-0.2 | 17 | 0.15 | 0.00 |
| 0.2-0.3 | 12 | 0.26 | 0.00 |
| 0.3-0.4 | 15 | 0.36 | 0.00 |
| 0.4-0.5 | 7 | 0.46 | 0.14 |
| 0.5-0.6 | 11 | 0.55 | 0.09 |
| 0.6-0.7 | 9 | 0.64 | 0.00 |
| 0.7-0.8 | 18 | 0.75 | 0.11 |
| 0.8-0.9 | 9 | 0.84 | 0.56 |
| 0.9-1.0 | 82 | 0.95 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0239 [-0.0128, +0.0450]
- lineament_between_candidate_and_nearest_well: +0.0170 [-0.0021, +0.0397]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**unetcwf_f3 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0086 [-0.0275, +0.0478]
- lineament_between_candidate_and_nearest_well: +0.0382 [+0.0011, +0.0569] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
