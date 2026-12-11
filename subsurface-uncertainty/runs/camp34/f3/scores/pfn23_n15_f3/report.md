# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.107 | 0.351 | 0.120 | 0.939 | 0.79 | 139/330 | 19.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn23): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 91 | 0.05 | 0.00 |
| 0.1-0.2 | 37 | 0.14 | 0.00 |
| 0.2-0.3 | 24 | 0.25 | 0.00 |
| 0.3-0.4 | 36 | 0.35 | 0.06 |
| 0.4-0.5 | 18 | 0.43 | 0.28 |
| 0.5-0.6 | 30 | 0.55 | 0.50 |
| 0.6-0.7 | 44 | 0.65 | 0.80 |
| 0.7-0.8 | 46 | 0.74 | 0.78 |
| 0.8-0.9 | 4 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0415 [-0.0948, -0.0105] *
- lineament_between_candidate_and_nearest_well: +0.0188 [+0.0051, +0.0247] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**pfn23 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0399 [-0.0702, +0.0112]
- lineament_between_candidate_and_nearest_well: +0.0148 [-0.0176, +0.0218]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
