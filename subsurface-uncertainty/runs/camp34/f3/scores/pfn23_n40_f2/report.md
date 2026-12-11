# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.049 | 0.192 | 0.108 | 0.991 | 1.00 | 82/348 | 8.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn23): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 179 | 0.05 | 0.00 |
| 0.1-0.2 | 57 | 0.13 | 0.02 |
| 0.2-0.3 | 21 | 0.24 | 0.38 |
| 0.3-0.4 | 9 | 0.35 | 0.22 |
| 0.4-0.5 | 12 | 0.44 | 0.58 |
| 0.5-0.6 | 11 | 0.54 | 1.00 |
| 0.6-0.7 | 9 | 0.66 | 1.00 |
| 0.7-0.8 | 10 | 0.75 | 1.00 |
| 0.8-0.9 | 30 | 0.85 | 1.00 |
| 0.9-1.0 | 10 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0095 [-0.0393, +0.0216]
- lineament_between_candidate_and_nearest_well: -0.0034 [-0.0162, +0.0085]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**pfn23 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0224 [-0.0488, +0.0044]
- lineament_between_candidate_and_nearest_well: -0.0070 [-0.0199, +0.0072]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
