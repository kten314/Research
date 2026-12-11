# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.170 | 0.507 | 0.147 | 0.832 | 0.44 | 97/338 | 36.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn23): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 188 | 0.02 | 0.04 |
| 0.1-0.2 | 24 | 0.15 | 0.29 |
| 0.2-0.3 | 14 | 0.25 | 0.43 |
| 0.3-0.4 | 15 | 0.34 | 0.53 |
| 0.4-0.5 | 11 | 0.46 | 0.73 |
| 0.5-0.6 | 4 | 0.55 | 0.50 |
| 0.6-0.7 | 10 | 0.66 | 0.80 |
| 0.7-0.8 | 12 | 0.75 | 0.25 |
| 0.8-0.9 | 33 | 0.85 | 0.39 |
| 0.9-1.0 | 27 | 0.94 | 0.56 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0162 [-0.0095, +0.0544]
- lineament_between_candidate_and_nearest_well: +0.0401 [-0.0020, +0.0917]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**pfn23 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0208 [-0.0572, +0.0306]
- lineament_between_candidate_and_nearest_well: +0.0569 [+0.0040, +0.1197] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
