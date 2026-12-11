# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.088 | 0.281 | 0.074 | 0.935 | 0.75 | 85/338 | 18.8 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (unetcwf_f3): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 164 | 0.03 | 0.01 |
| 0.1-0.2 | 66 | 0.14 | 0.06 |
| 0.2-0.3 | 16 | 0.26 | 0.38 |
| 0.3-0.4 | 7 | 0.37 | 0.71 |
| 0.4-0.5 | 14 | 0.45 | 0.64 |
| 0.5-0.6 | 24 | 0.54 | 0.75 |
| 0.6-0.7 | 9 | 0.66 | 0.78 |
| 0.7-0.8 | 26 | 0.75 | 0.69 |
| 0.8-0.9 | 9 | 0.85 | 0.78 |
| 0.9-1.0 | 3 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0101 [-0.0381, +0.1031]
- lineament_between_candidate_and_nearest_well: +0.0168 [+0.0008, +0.0488] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**unetcwf_f3 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0490 [-0.0470, +0.1394]
- lineament_between_candidate_and_nearest_well: -0.0378 [-0.0845, +0.0001]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
