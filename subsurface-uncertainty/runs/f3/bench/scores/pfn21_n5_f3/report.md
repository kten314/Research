# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.156 | 0.470 | 0.197 | 0.918 | 0.83 | 224/330 | 50.8 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn21): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 56 | 0.09 | 0.00 |
| 0.1-0.2 | 32 | 0.11 | 0.00 |
| 0.3-0.4 | 17 | 0.37 | 0.00 |
| 0.4-0.5 | 57 | 0.45 | 0.07 |
| 0.5-0.6 | 70 | 0.55 | 0.36 |
| 0.6-0.7 | 51 | 0.65 | 0.49 |
| 0.7-0.8 | 34 | 0.74 | 0.88 |
| 0.8-0.9 | 13 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0347 [-0.0863, +0.1129]
- lineament_between_candidate_and_nearest_well: -0.0269 [-0.0891, +0.0162]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**pfn21 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1975 [+0.0231, +0.2451] *
- lineament_between_candidate_and_nearest_well: -0.0127 [-0.0716, +0.0609]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
