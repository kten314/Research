# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.085 | 0.314 | 0.194 | 0.991 | 1.00 | 144/330 | 18.8 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn23): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 29 | 0.08 | 0.00 |
| 0.1-0.2 | 74 | 0.15 | 0.00 |
| 0.2-0.3 | 45 | 0.25 | 0.00 |
| 0.3-0.4 | 36 | 0.35 | 0.00 |
| 0.4-0.5 | 27 | 0.44 | 0.04 |
| 0.5-0.6 | 16 | 0.55 | 0.31 |
| 0.6-0.7 | 22 | 0.66 | 0.59 |
| 0.7-0.8 | 30 | 0.75 | 0.90 |
| 0.8-0.9 | 36 | 0.86 | 1.00 |
| 0.9-1.0 | 15 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0113 [-0.0144, +0.0365]
- lineament_between_candidate_and_nearest_well: -0.0135 [-0.0230, +0.0146]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**pfn23 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0568 [-0.0163, +0.1569]
- lineament_between_candidate_and_nearest_well: -0.0215 [-0.0715, +0.0237]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
