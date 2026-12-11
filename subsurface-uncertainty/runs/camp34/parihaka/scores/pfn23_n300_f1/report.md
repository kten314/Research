# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.034 | 0.122 | 0.062 | 0.997 | 1.00 | 60/290 | 7.0 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.272 | 0.738 | 0.299 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.241 | 0.674 | 0.313 | 0.875 | 0.84 | 283/290 | 85.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn23): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 190 | 0.02 | 0.00 |
| 0.1-0.2 | 23 | 0.14 | 0.09 |
| 0.2-0.3 | 8 | 0.24 | 0.38 |
| 0.3-0.4 | 9 | 0.34 | 0.67 |
| 0.4-0.5 | 4 | 0.47 | 0.75 |
| 0.5-0.6 | 5 | 0.56 | 1.00 |
| 0.6-0.7 | 5 | 0.67 | 1.00 |
| 0.7-0.8 | 4 | 0.74 | 1.00 |
| 0.8-0.9 | 12 | 0.86 | 1.00 |
| 0.9-1.0 | 30 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0156 [-0.0064, +0.0463]
- lineament_between_candidate_and_nearest_well: -0.0254 [-0.0603, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0333 [+0.0267, +0.0373] *
- lineament_between_candidate_and_nearest_well: +0.0014 [-0.0062, +0.0081]

**pfn23 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0177 [-0.0428, +0.0179]
- lineament_between_candidate_and_nearest_well: -0.0268 [-0.0683, -0.0012] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
