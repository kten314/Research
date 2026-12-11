# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.098 | 0.304 | 0.091 | 0.942 | 0.76 | 118/273 | 20.4 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn21): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 133 | 0.03 | 0.00 |
| 0.1-0.2 | 2 | 0.16 | 0.00 |
| 0.2-0.3 | 10 | 0.24 | 0.00 |
| 0.3-0.4 | 9 | 0.35 | 0.00 |
| 0.4-0.5 | 19 | 0.46 | 0.00 |
| 0.5-0.6 | 17 | 0.56 | 0.53 |
| 0.6-0.7 | 25 | 0.66 | 0.60 |
| 0.7-0.8 | 38 | 0.75 | 0.66 |
| 0.8-0.9 | 20 | 0.83 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0458 [-0.0206, +0.0973]
- lineament_between_candidate_and_nearest_well: -0.0186 [-0.0275, +0.0186]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**pfn21 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0106 [-0.0071, +0.0708]
- lineament_between_candidate_and_nearest_well: +0.0024 [-0.0018, +0.0276]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
