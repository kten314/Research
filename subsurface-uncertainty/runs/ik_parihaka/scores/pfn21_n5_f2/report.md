# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.109 | 0.372 | 0.184 | 0.951 | 0.76 | 83/273 | 11.4 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn21): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 113 | 0.15 | 0.00 |
| 0.2-0.3 | 38 | 0.24 | 0.00 |
| 0.3-0.4 | 38 | 0.35 | 0.13 |
| 0.4-0.5 | 14 | 0.42 | 0.64 |
| 0.5-0.6 | 58 | 0.56 | 0.72 |
| 0.6-0.7 | 12 | 0.61 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0169 [-0.0448, +0.0307]
- lineament_between_candidate_and_nearest_well: -0.0266 [-0.0449, +0.0125]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**pfn21 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0528 [-0.0987, +0.0352]
- lineament_between_candidate_and_nearest_well: -0.0377 [-0.0607, +0.0036]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
