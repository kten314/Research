# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.078 | 0.290 | 0.141 | 0.977 | 0.94 | 114/330 | 13.8 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn25): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 61 | 0.06 | 0.00 |
| 0.1-0.2 | 91 | 0.15 | 0.00 |
| 0.2-0.3 | 46 | 0.24 | 0.04 |
| 0.3-0.4 | 18 | 0.35 | 0.28 |
| 0.4-0.5 | 16 | 0.46 | 0.31 |
| 0.5-0.6 | 22 | 0.55 | 0.59 |
| 0.6-0.7 | 32 | 0.65 | 0.88 |
| 0.7-0.8 | 25 | 0.75 | 1.00 |
| 0.8-0.9 | 14 | 0.84 | 1.00 |
| 0.9-1.0 | 5 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0106 [-0.0405, +0.0455]
- lineament_between_candidate_and_nearest_well: -0.0162 [-0.0348, +0.0061]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**pfn25 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0368 [-0.0900, +0.1618]
- lineament_between_candidate_and_nearest_well: +0.0408 [-0.0585, +0.1382]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
