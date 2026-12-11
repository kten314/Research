# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.130 | 0.396 | 0.107 | 0.904 | 0.77 | 46/302 | 30.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn23): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 182 | 0.03 | 0.04 |
| 0.1-0.2 | 35 | 0.14 | 0.34 |
| 0.2-0.3 | 19 | 0.25 | 0.68 |
| 0.3-0.4 | 18 | 0.34 | 0.61 |
| 0.4-0.5 | 17 | 0.43 | 0.82 |
| 0.5-0.6 | 11 | 0.53 | 0.64 |
| 0.6-0.7 | 8 | 0.66 | 0.88 |
| 0.7-0.8 | 8 | 0.75 | 0.88 |
| 0.8-0.9 | 4 | 0.82 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0619 [-0.0166, +0.1317]
- lineament_between_candidate_and_nearest_well: -0.0026 [-0.0121, +0.0325]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**pfn23 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0457 [-0.0237, +0.1059]
- lineament_between_candidate_and_nearest_well: +0.0057 [-0.0184, +0.0345]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
