# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.078 | 0.256 | 0.069 | 0.948 | 0.82 | 58/338 | 19.0 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (unetcwf_f3): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 243 | 0.03 | 0.03 |
| 0.1-0.2 | 21 | 0.16 | 0.57 |
| 0.2-0.3 | 11 | 0.26 | 0.64 |
| 0.3-0.4 | 5 | 0.35 | 0.20 |
| 0.4-0.5 | 10 | 0.43 | 0.60 |
| 0.5-0.6 | 6 | 0.54 | 0.50 |
| 0.6-0.7 | 9 | 0.64 | 1.00 |
| 0.7-0.8 | 9 | 0.76 | 1.00 |
| 0.8-0.9 | 5 | 0.86 | 1.00 |
| 0.9-1.0 | 19 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0094 [-0.0255, +0.0110]
- lineament_between_candidate_and_nearest_well: +0.0234 [+0.0061, +0.0406] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**unetcwf_f3 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0051 [-0.0170, +0.0396]
- lineament_between_candidate_and_nearest_well: +0.0227 [+0.0023, +0.0377] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
