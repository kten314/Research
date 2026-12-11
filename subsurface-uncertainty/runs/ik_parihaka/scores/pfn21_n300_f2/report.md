# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.071 | 0.222 | 0.048 | 0.961 | 0.78 | 94/273 | 11.8 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.557 | 0.001 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.172 | 0.523 | 0.081 | 0.754 | 0.71 | 1/273 | 39.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn21): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.01 | 0.00 |
| 0.1-0.2 | 10 | 0.16 | 0.00 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 6 | 0.35 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 19 | 0.57 | 0.53 |
| 0.6-0.7 | 30 | 0.65 | 0.70 |
| 0.7-0.8 | 20 | 0.77 | 0.70 |
| 0.8-0.9 | 20 | 0.84 | 0.95 |
| 0.9-1.0 | 1 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0534 [+0.0000, +0.0766] *
- lineament_between_candidate_and_nearest_well: -0.0027 [-0.0153, +0.0107]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0118, +0.0350]
- lineament_between_candidate_and_nearest_well: -0.0366 [-0.0563, +0.0001]

**pfn21 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0326 [-0.0071, +0.0705]
- lineament_between_candidate_and_nearest_well: +0.0340 [-0.0001, +0.0549]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
