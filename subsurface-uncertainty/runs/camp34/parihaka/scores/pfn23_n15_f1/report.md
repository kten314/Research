# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.153 | 0.460 | 0.078 | 0.802 | 0.48 | 72/290 | 35.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn23): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 52 | 0.06 | 0.00 |
| 0.1-0.2 | 38 | 0.15 | 0.00 |
| 0.2-0.3 | 60 | 0.25 | 0.17 |
| 0.3-0.4 | 66 | 0.34 | 0.38 |
| 0.4-0.5 | 39 | 0.44 | 0.49 |
| 0.5-0.6 | 26 | 0.55 | 0.46 |
| 0.6-0.7 | 9 | 0.65 | 0.44 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0082 [-0.0640, +0.0906]
- lineament_between_candidate_and_nearest_well: -0.0491 [-0.0974, +0.0035]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**pfn23 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0068 [-0.0544, +0.0868]
- lineament_between_candidate_and_nearest_well: -0.0562 [-0.1100, +0.0030]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
