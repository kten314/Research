# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.082 | 0.289 | 0.107 | 0.948 | 0.71 | 96/273 | 12.6 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn23): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.02 | 0.00 |
| 0.1-0.2 | 15 | 0.14 | 0.00 |
| 0.2-0.3 | 18 | 0.23 | 0.00 |
| 0.3-0.4 | 10 | 0.35 | 0.10 |
| 0.4-0.5 | 9 | 0.43 | 0.11 |
| 0.5-0.6 | 4 | 0.53 | 0.25 |
| 0.6-0.7 | 3 | 0.66 | 0.67 |
| 0.7-0.8 | 4 | 0.76 | 0.75 |
| 0.8-0.9 | 7 | 0.87 | 1.00 |
| 0.9-1.0 | 69 | 0.94 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0559 [+0.0002, +0.1233] *
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0051, +0.0203]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**pfn23 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0397 [-0.0028, +0.1021]
- lineament_between_candidate_and_nearest_well: +0.0148 [-0.0109, +0.0372]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
