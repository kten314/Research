# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.071 | 0.245 | 0.089 | 0.954 | 0.73 | 91/273 | 9.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.299 | 0.793 | 0.338 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.271 | 0.735 | 0.355 | 0.847 | 0.73 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn23): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 158 | 0.01 | 0.00 |
| 0.1-0.2 | 12 | 0.15 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.32 | 0.00 |
| 0.4-0.5 | 5 | 0.46 | 0.20 |
| 0.5-0.6 | 3 | 0.53 | 0.33 |
| 0.6-0.7 | 3 | 0.64 | 0.67 |
| 0.7-0.8 | 3 | 0.76 | 1.00 |
| 0.8-0.9 | 20 | 0.86 | 0.95 |
| 0.9-1.0 | 57 | 0.94 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0521 [-0.0003, +0.1021]
- lineament_between_candidate_and_nearest_well: +0.0084 [-0.0074, +0.0292]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [+0.0242, +0.0390] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0013, +0.0061]

**pfn23 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0237 [-0.0392, +0.0785]
- lineament_between_candidate_and_nearest_well: +0.0064 [-0.0095, +0.0257]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
