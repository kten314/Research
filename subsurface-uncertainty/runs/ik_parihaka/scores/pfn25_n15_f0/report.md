# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.086 | 0.280 | 0.189 | 0.991 | 0.91 | 31/266 | 17.2 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn25): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 116 | 0.06 | 0.00 |
| 0.1-0.2 | 86 | 0.13 | 0.00 |
| 0.2-0.3 | 8 | 0.27 | 0.88 |
| 0.3-0.4 | 25 | 0.35 | 0.84 |
| 0.4-0.5 | 20 | 0.45 | 0.95 |
| 0.5-0.6 | 7 | 0.54 | 1.00 |
| 0.6-0.7 | 2 | 0.66 | 1.00 |
| 0.7-0.8 | 2 | 0.71 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0107 [-0.1063, +0.0593]
- lineament_between_candidate_and_nearest_well: -0.0157 [-0.0370, +0.0008]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**pfn25 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0124 [-0.0463, +0.1266]
- lineament_between_candidate_and_nearest_well: +0.0282 [-0.0002, +0.0685]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
