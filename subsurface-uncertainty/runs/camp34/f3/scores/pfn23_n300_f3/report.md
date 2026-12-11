# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.076 | 0.249 | 0.130 | 0.991 | 1.00 | 134/330 | 15.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.268 | 0.729 | 0.246 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.247 | 0.686 | 0.258 | 0.928 | 0.88 | 327/330 | 92.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn23): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 117 | 0.04 | 0.00 |
| 0.1-0.2 | 49 | 0.14 | 0.00 |
| 0.2-0.3 | 15 | 0.24 | 0.00 |
| 0.3-0.4 | 15 | 0.35 | 0.07 |
| 0.4-0.5 | 8 | 0.45 | 0.12 |
| 0.5-0.6 | 6 | 0.57 | 0.00 |
| 0.6-0.7 | 9 | 0.66 | 0.33 |
| 0.7-0.8 | 8 | 0.75 | 0.12 |
| 0.8-0.9 | 8 | 0.86 | 0.38 |
| 0.9-1.0 | 95 | 0.99 | 0.93 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0154 [-0.0160, +0.0872]
- lineament_between_candidate_and_nearest_well: -0.0290 [-0.0711, +0.0157]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [+0.0152, +0.0391] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0056, +0.0109]

**pfn23 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0133 [-0.0420, +0.0511]
- lineament_between_candidate_and_nearest_well: -0.0300 [-0.0715, +0.0115]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
