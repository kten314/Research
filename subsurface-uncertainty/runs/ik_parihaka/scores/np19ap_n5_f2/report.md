# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.182 | 0.547 | 0.103 | 0.697 | 0.40 | 2/273 | 39.0 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (np19ap): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 92 | 0.06 | 0.09 |
| 0.1-0.2 | 122 | 0.15 | 0.30 |
| 0.2-0.3 | 52 | 0.24 | 0.35 |
| 0.3-0.4 | 5 | 0.34 | 0.60 |
| 0.4-0.5 | 2 | 0.41 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1156 [-0.1717, +0.0203]
- lineament_between_candidate_and_nearest_well: -0.0441 [-0.0844, +0.0013]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**np19ap minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1515 [-0.2245, +0.0263]
- lineament_between_candidate_and_nearest_well: -0.0552 [-0.1073, +0.0039]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
