# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.034 | 0.152 | 0.098 | 0.998 | 1.00 | 106/330 | 5.6 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn21): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 109 | 0.05 | 0.00 |
| 0.1-0.2 | 75 | 0.14 | 0.00 |
| 0.2-0.3 | 24 | 0.24 | 0.00 |
| 0.3-0.4 | 16 | 0.34 | 0.12 |
| 0.4-0.5 | 12 | 0.46 | 0.33 |
| 0.5-0.6 | 9 | 0.56 | 0.67 |
| 0.6-0.7 | 2 | 0.64 | 1.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 8 | 0.86 | 1.00 |
| 0.9-1.0 | 72 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0121 [-0.0426, +0.0032]
- lineament_between_candidate_and_nearest_well: +0.0009 [-0.0030, +0.0180]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**pfn21 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0091 [-0.1215, +0.0981]
- lineament_between_candidate_and_nearest_well: -0.0137 [-0.0446, +0.0253]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
