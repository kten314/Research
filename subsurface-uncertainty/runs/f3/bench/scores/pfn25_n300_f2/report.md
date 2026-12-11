# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.034 | 0.140 | 0.044 | 0.982 | 1.00 | 86/348 | 6.2 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn25): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 242 | 0.01 | 0.02 |
| 0.1-0.2 | 15 | 0.14 | 0.07 |
| 0.2-0.3 | 2 | 0.24 | 0.00 |
| 0.3-0.4 | 3 | 0.35 | 0.00 |
| 0.4-0.5 | 7 | 0.46 | 0.43 |
| 0.5-0.6 | 7 | 0.58 | 0.86 |
| 0.6-0.7 | 2 | 0.67 | 1.00 |
| 0.7-0.8 | 11 | 0.76 | 1.00 |
| 0.8-0.9 | 18 | 0.85 | 1.00 |
| 0.9-1.0 | 41 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0306, +0.0023]
- lineament_between_candidate_and_nearest_well: +0.0087 [-0.0220, +0.0394]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**pfn25 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0079 [-0.0896, +0.0362]
- lineament_between_candidate_and_nearest_well: +0.0088 [-0.0492, +0.0403]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
