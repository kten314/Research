# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.083 | 0.300 | 0.182 | 0.991 | 1.00 | 138/330 | 17.4 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn21): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 53 | 0.07 | 0.00 |
| 0.1-0.2 | 61 | 0.14 | 0.00 |
| 0.2-0.3 | 39 | 0.25 | 0.00 |
| 0.3-0.4 | 38 | 0.34 | 0.03 |
| 0.4-0.5 | 12 | 0.44 | 0.17 |
| 0.5-0.6 | 16 | 0.55 | 0.00 |
| 0.6-0.7 | 35 | 0.64 | 0.54 |
| 0.7-0.8 | 18 | 0.74 | 0.94 |
| 0.8-0.9 | 37 | 0.85 | 1.00 |
| 0.9-1.0 | 21 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0057 [-0.0120, +0.0317]
- lineament_between_candidate_and_nearest_well: -0.0259 [-0.0690, +0.0068]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**pfn21 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0531 [-0.1434, +0.1855]
- lineament_between_candidate_and_nearest_well: +0.0311 [-0.0912, +0.1544]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
