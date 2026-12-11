# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.076 | 0.252 | 0.081 | 0.959 | 0.78 | 81/273 | 11.6 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn20): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 146 | 0.01 | 0.00 |
| 0.1-0.2 | 20 | 0.14 | 0.00 |
| 0.2-0.3 | 21 | 0.25 | 0.14 |
| 0.3-0.4 | 5 | 0.35 | 0.60 |
| 0.4-0.5 | 3 | 0.43 | 0.33 |
| 0.5-0.6 | 4 | 0.52 | 0.75 |
| 0.6-0.7 | 3 | 0.65 | 1.00 |
| 0.7-0.8 | 1 | 0.74 | 1.00 |
| 0.8-0.9 | 24 | 0.87 | 0.62 |
| 0.9-1.0 | 46 | 0.94 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0425 [-0.0127, +0.1130]
- lineament_between_candidate_and_nearest_well: +0.0094 [-0.0043, +0.0181]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**pfn20 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0264 [-0.0030, +0.0928]
- lineament_between_candidate_and_nearest_well: +0.0160 [-0.0049, +0.0372]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
