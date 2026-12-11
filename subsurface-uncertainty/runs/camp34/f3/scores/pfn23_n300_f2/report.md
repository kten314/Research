# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.028 | 0.110 | 0.027 | 0.987 | 1.00 | 85/348 | 5.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.259 | 0.710 | 0.264 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.226 | 0.645 | 0.264 | 0.889 | 0.94 | 336/348 | 99.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn23): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 246 | 0.01 | 0.02 |
| 0.1-0.2 | 10 | 0.16 | 0.20 |
| 0.2-0.3 | 4 | 0.26 | 0.00 |
| 0.3-0.4 | 3 | 0.34 | 0.00 |
| 0.4-0.5 | 4 | 0.45 | 0.50 |
| 0.6-0.7 | 3 | 0.67 | 0.33 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 11 | 0.85 | 1.00 |
| 0.9-1.0 | 62 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0089 [-0.0220, +0.0005]
- lineament_between_candidate_and_nearest_well: +0.0076 [-0.0183, +0.0391]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0293 [+0.0225, +0.0338] *
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0040, +0.0056]

**pfn23 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.0463, -0.0266] *
- lineament_between_candidate_and_nearest_well: +0.0070 [-0.0181, +0.0340]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
