# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.069 | 0.223 | 0.057 | 0.960 | 0.84 | 73/338 | 18.0 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (unetcwf_f3): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 233 | 0.03 | 0.01 |
| 0.1-0.2 | 14 | 0.14 | 0.57 |
| 0.2-0.3 | 14 | 0.23 | 0.50 |
| 0.3-0.4 | 4 | 0.34 | 0.50 |
| 0.4-0.5 | 11 | 0.46 | 0.55 |
| 0.5-0.6 | 6 | 0.57 | 0.50 |
| 0.6-0.7 | 8 | 0.63 | 0.50 |
| 0.7-0.8 | 13 | 0.75 | 0.77 |
| 0.8-0.9 | 9 | 0.85 | 1.00 |
| 0.9-1.0 | 26 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0639 [-0.1203, +0.0163]
- lineament_between_candidate_and_nearest_well: +0.0249 [+0.0036, +0.0436] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**unetcwf_f3 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0563 [-0.1066, +0.0794]
- lineament_between_candidate_and_nearest_well: +0.0099 [-0.0178, +0.0372]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
