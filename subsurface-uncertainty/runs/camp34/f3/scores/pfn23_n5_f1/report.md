# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.214 | 0.593 | 0.279 | 0.878 | 0.78 | 234/334 | 59.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.308 | 0.811 | 0.340 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.306 | 0.807 | 0.338 | 0.844 | 0.85 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn23): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 34 | 0.07 | 0.00 |
| 0.1-0.2 | 40 | 0.14 | 0.00 |
| 0.2-0.3 | 16 | 0.23 | 0.00 |
| 0.3-0.4 | 7 | 0.35 | 0.14 |
| 0.4-0.5 | 15 | 0.43 | 0.13 |
| 0.5-0.6 | 33 | 0.56 | 0.15 |
| 0.6-0.7 | 90 | 0.65 | 0.19 |
| 0.7-0.8 | 61 | 0.75 | 0.44 |
| 0.8-0.9 | 28 | 0.86 | 0.89 |
| 0.9-1.0 | 10 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1330 [+0.0146, +0.1735] *
- lineament_between_candidate_and_nearest_well: -0.0071 [-0.0094, +0.0260]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0225 [-0.0122, +0.0807]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0100, +0.0236]

**pfn23 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1105 [-0.0071, +0.1475]
- lineament_between_candidate_and_nearest_well: -0.0008 [-0.0094, +0.0040]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
