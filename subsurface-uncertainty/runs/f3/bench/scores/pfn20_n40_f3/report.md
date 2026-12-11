# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.087 | 0.320 | 0.186 | 0.981 | 0.95 | 130/330 | 15.2 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn20): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 28 | 0.08 | 0.00 |
| 0.1-0.2 | 62 | 0.15 | 0.00 |
| 0.2-0.3 | 64 | 0.25 | 0.02 |
| 0.3-0.4 | 44 | 0.33 | 0.02 |
| 0.4-0.5 | 18 | 0.44 | 0.11 |
| 0.5-0.6 | 13 | 0.54 | 0.23 |
| 0.6-0.7 | 25 | 0.64 | 0.72 |
| 0.7-0.8 | 31 | 0.75 | 0.87 |
| 0.8-0.9 | 32 | 0.85 | 1.00 |
| 0.9-1.0 | 13 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0058 [-0.0141, +0.0293]
- lineament_between_candidate_and_nearest_well: -0.0241 [-0.0677, +0.0053]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**pfn20 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0531 [-0.1282, +0.1855]
- lineament_between_candidate_and_nearest_well: +0.0329 [-0.0862, +0.1521]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
