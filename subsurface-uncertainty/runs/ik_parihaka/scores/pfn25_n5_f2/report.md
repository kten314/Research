# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.138 | 0.434 | 0.147 | 0.886 | 0.62 | 116/273 | 28.6 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn25): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 43 | 0.08 | 0.00 |
| 0.1-0.2 | 27 | 0.14 | 0.00 |
| 0.2-0.3 | 43 | 0.25 | 0.00 |
| 0.3-0.4 | 44 | 0.35 | 0.20 |
| 0.4-0.5 | 41 | 0.45 | 0.24 |
| 0.5-0.6 | 22 | 0.56 | 0.68 |
| 0.6-0.7 | 23 | 0.64 | 0.57 |
| 0.7-0.8 | 28 | 0.74 | 0.64 |
| 0.8-0.9 | 2 | 0.82 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0135 [-0.0448, +0.0235]
- lineament_between_candidate_and_nearest_well: -0.0273 [-0.0553, +0.0386]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**pfn25 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0494 [-0.0890, +0.0257]
- lineament_between_candidate_and_nearest_well: -0.0384 [-0.0723, +0.0240]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
