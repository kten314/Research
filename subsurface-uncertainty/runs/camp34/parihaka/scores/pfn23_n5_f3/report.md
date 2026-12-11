# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.225 | 0.697 | 0.156 | 0.478 | 0.25 | 0/302 | 49.2 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn23): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 135 | 0.08 | 0.28 |
| 0.1-0.2 | 156 | 0.14 | 0.26 |
| 0.2-0.3 | 11 | 0.22 | 0.27 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1503 [+0.0015, +0.2762] *
- lineament_between_candidate_and_nearest_well: -0.0623 [-0.0904, +0.0435]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1948 [+0.0000, +0.3617]
- lineament_between_candidate_and_nearest_well: -0.0917 [-0.1316, +0.0449]

**pfn23 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0445 [-0.0855, +0.0011]
- lineament_between_candidate_and_nearest_well: +0.0294 [-0.0014, +0.0412]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
