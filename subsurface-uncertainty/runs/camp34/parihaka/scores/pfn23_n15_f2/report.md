# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.144 | 0.404 | 0.114 | 0.854 | 0.58 | 131/273 | 30.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn23): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 128 | 0.02 | 0.00 |
| 0.1-0.2 | 5 | 0.14 | 0.00 |
| 0.2-0.3 | 2 | 0.26 | 1.00 |
| 0.3-0.4 | 7 | 0.35 | 0.43 |
| 0.4-0.5 | 13 | 0.45 | 0.23 |
| 0.5-0.6 | 20 | 0.56 | 0.45 |
| 0.6-0.7 | 39 | 0.65 | 0.38 |
| 0.7-0.8 | 44 | 0.75 | 0.68 |
| 0.8-0.9 | 15 | 0.83 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0439, +0.1284]
- lineament_between_candidate_and_nearest_well: -0.0497 [-0.0686, -0.0005] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**pfn23 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0279 [-0.0469, +0.1422]
- lineament_between_candidate_and_nearest_well: -0.0515 [-0.0683, +0.0007]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
