# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.075 | 0.269 | 0.130 | 0.978 | 0.92 | 134/330 | 15.8 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn23): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 82 | 0.04 | 0.00 |
| 0.1-0.2 | 65 | 0.14 | 0.00 |
| 0.2-0.3 | 27 | 0.24 | 0.04 |
| 0.3-0.4 | 22 | 0.35 | 0.00 |
| 0.4-0.5 | 20 | 0.46 | 0.15 |
| 0.5-0.6 | 16 | 0.55 | 0.44 |
| 0.6-0.7 | 24 | 0.65 | 0.79 |
| 0.7-0.8 | 15 | 0.75 | 0.67 |
| 0.8-0.9 | 31 | 0.85 | 0.94 |
| 0.9-1.0 | 28 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0015 [-0.0223, +0.0281]
- lineament_between_candidate_and_nearest_well: -0.0265 [-0.0653, +0.0049]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**pfn23 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0459 [-0.1182, +0.1687]
- lineament_between_candidate_and_nearest_well: +0.0304 [-0.0885, +0.1486]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
