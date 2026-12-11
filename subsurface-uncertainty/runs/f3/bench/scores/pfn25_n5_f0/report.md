# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.135 | 0.424 | 0.074 | 0.837 | 0.63 | 63/338 | 32.0 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn25): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 73 | 0.07 | 0.00 |
| 0.1-0.2 | 53 | 0.16 | 0.06 |
| 0.2-0.3 | 87 | 0.25 | 0.17 |
| 0.3-0.4 | 61 | 0.35 | 0.33 |
| 0.4-0.5 | 26 | 0.45 | 0.54 |
| 0.5-0.6 | 22 | 0.55 | 0.68 |
| 0.6-0.7 | 16 | 0.65 | 0.69 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0044 [-0.0356, +0.0641]
- lineament_between_candidate_and_nearest_well: +0.0028 [-0.0272, +0.0406]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**pfn25 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0345 [-0.0034, +0.0558]
- lineament_between_candidate_and_nearest_well: -0.0518 [-0.1069, -0.0024] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
