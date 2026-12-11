# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.090 | 0.310 | 0.110 | 0.941 | 0.73 | 89/273 | 11.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn23): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 133 | 0.02 | 0.00 |
| 0.1-0.2 | 15 | 0.15 | 0.00 |
| 0.2-0.3 | 13 | 0.25 | 0.00 |
| 0.3-0.4 | 21 | 0.35 | 0.14 |
| 0.4-0.5 | 13 | 0.44 | 0.31 |
| 0.5-0.6 | 8 | 0.52 | 0.88 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 12 | 0.86 | 0.83 |
| 0.9-1.0 | 56 | 0.93 | 0.73 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0322 [-0.0008, +0.0980]
- lineament_between_candidate_and_nearest_well: +0.0154 [-0.0133, +0.0400]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**pfn23 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0227 [-0.0119, +0.0822]
- lineament_between_candidate_and_nearest_well: +0.0143 [-0.0108, +0.0355]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
