# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19c | 0.290 | 0.905 | 0.258 | 0.560 | 0.26 | 68/330 | 67.4 | np19c: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19c): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19c):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 149 | 0.03 | 0.26 |
| 0.1-0.2 | 65 | 0.14 | 0.43 |
| 0.2-0.3 | 29 | 0.25 | 0.21 |
| 0.3-0.4 | 19 | 0.35 | 0.32 |
| 0.4-0.5 | 10 | 0.45 | 0.40 |
| 0.5-0.6 | 9 | 0.56 | 0.11 |
| 0.6-0.7 | 12 | 0.65 | 0.42 |
| 0.7-0.8 | 13 | 0.75 | 0.23 |
| 0.8-0.9 | 11 | 0.85 | 0.27 |
| 0.9-1.0 | 13 | 0.94 | 0.15 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19c** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0313 [-0.1407, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0244 [-0.0667, +0.0238]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**np19c minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0142 [-0.0244, +0.0348]
- lineament_between_candidate_and_nearest_well: -0.0324 [-0.0605, -0.0099] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
