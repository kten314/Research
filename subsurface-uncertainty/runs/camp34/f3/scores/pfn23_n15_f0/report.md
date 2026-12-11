# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.143 | 0.429 | 0.110 | 0.878 | 0.68 | 22/338 | 41.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn23): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.03 | 0.05 |
| 0.1-0.2 | 63 | 0.14 | 0.29 |
| 0.2-0.3 | 33 | 0.25 | 0.70 |
| 0.3-0.4 | 17 | 0.35 | 0.76 |
| 0.4-0.5 | 14 | 0.45 | 0.57 |
| 0.5-0.6 | 8 | 0.53 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0744 [-0.0020, +0.1918]
- lineament_between_candidate_and_nearest_well: +0.0022 [-0.0291, +0.0523]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**pfn23 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0114, +0.1084]
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0219, +0.0370]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
