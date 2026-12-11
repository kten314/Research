# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.098 | 0.310 | 0.068 | 0.928 | 0.83 | 125/330 | 23.2 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (unetcwf_f3): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 150 | 0.02 | 0.00 |
| 0.1-0.2 | 18 | 0.15 | 0.22 |
| 0.2-0.3 | 24 | 0.25 | 0.12 |
| 0.3-0.4 | 13 | 0.35 | 0.38 |
| 0.4-0.5 | 26 | 0.46 | 0.35 |
| 0.5-0.6 | 11 | 0.56 | 0.36 |
| 0.6-0.7 | 13 | 0.66 | 0.92 |
| 0.7-0.8 | 22 | 0.74 | 0.68 |
| 0.8-0.9 | 35 | 0.84 | 0.89 |
| 0.9-1.0 | 18 | 0.92 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0084 [-0.0440, +0.0944]
- lineament_between_candidate_and_nearest_well: -0.0259 [-0.0655, +0.0278]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**unetcwf_f3 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0557 [-0.0591, +0.1523]
- lineament_between_candidate_and_nearest_well: +0.0310 [-0.0833, +0.1424]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
