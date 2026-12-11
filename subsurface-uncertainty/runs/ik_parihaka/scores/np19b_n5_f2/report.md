# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19b | 0.229 | 0.777 | 0.159 | 0.541 | 0.29 | 75/273 | 48.2 | np19b: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19b): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19b):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 91 | 0.03 | 0.21 |
| 0.1-0.2 | 46 | 0.15 | 0.17 |
| 0.2-0.3 | 34 | 0.25 | 0.32 |
| 0.3-0.4 | 27 | 0.35 | 0.26 |
| 0.4-0.5 | 24 | 0.45 | 0.29 |
| 0.5-0.6 | 16 | 0.55 | 0.38 |
| 0.6-0.7 | 25 | 0.64 | 0.36 |
| 0.7-0.8 | 5 | 0.73 | 0.00 |
| 0.8-0.9 | 2 | 0.86 | 0.00 |
| 0.9-1.0 | 3 | 0.93 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19b** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0771 [-0.1160, +0.0359]
- lineament_between_candidate_and_nearest_well: -0.0339 [-0.0668, +0.0293]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**np19b minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1130 [-0.1601, +0.0372]
- lineament_between_candidate_and_nearest_well: -0.0450 [-0.0844, +0.0147]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
