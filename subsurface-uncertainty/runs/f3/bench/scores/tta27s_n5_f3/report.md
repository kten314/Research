# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.121 | 0.404 | 0.241 | 0.986 | 1.00 | 190/330 | 37.2 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27s): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 7 | 0.09 | 0.00 |
| 0.1-0.2 | 49 | 0.13 | 0.00 |
| 0.2-0.3 | 27 | 0.26 | 0.00 |
| 0.3-0.4 | 57 | 0.35 | 0.00 |
| 0.4-0.5 | 70 | 0.45 | 0.04 |
| 0.5-0.6 | 31 | 0.54 | 0.42 |
| 0.6-0.7 | 25 | 0.65 | 0.68 |
| 0.7-0.8 | 26 | 0.75 | 1.00 |
| 0.8-0.9 | 37 | 0.84 | 1.00 |
| 0.9-1.0 | 1 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0285 [-0.0594, +0.0723]
- lineament_between_candidate_and_nearest_well: -0.0194 [-0.0642, +0.0093]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**tta27s minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1913 [+0.0451, +0.2325] *
- lineament_between_candidate_and_nearest_well: -0.0052 [-0.0537, +0.0741]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
