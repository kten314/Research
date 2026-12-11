# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.140 | 0.445 | 0.168 | 0.903 | 0.65 | 122/273 | 23.0 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (tta27s): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 34 | 0.08 | 0.00 |
| 0.1-0.2 | 28 | 0.14 | 0.00 |
| 0.2-0.3 | 40 | 0.26 | 0.00 |
| 0.3-0.4 | 49 | 0.35 | 0.02 |
| 0.4-0.5 | 31 | 0.45 | 0.26 |
| 0.5-0.6 | 28 | 0.55 | 0.57 |
| 0.6-0.7 | 25 | 0.64 | 0.72 |
| 0.7-0.8 | 38 | 0.74 | 0.63 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0097 [-0.0354, +0.0270]
- lineament_between_candidate_and_nearest_well: -0.0240 [-0.0495, +0.0336]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**tta27s minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0456 [-0.0796, +0.0293]
- lineament_between_candidate_and_nearest_well: -0.0351 [-0.0665, +0.0191]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
