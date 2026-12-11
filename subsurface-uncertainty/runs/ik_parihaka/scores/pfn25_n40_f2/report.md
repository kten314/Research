# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.079 | 0.259 | 0.098 | 0.945 | 0.73 | 94/273 | 11.8 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn25): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 141 | 0.02 | 0.00 |
| 0.1-0.2 | 13 | 0.17 | 0.00 |
| 0.2-0.3 | 10 | 0.24 | 0.10 |
| 0.3-0.4 | 15 | 0.35 | 0.00 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 5 | 0.55 | 0.40 |
| 0.6-0.7 | 8 | 0.64 | 0.88 |
| 0.7-0.8 | 20 | 0.76 | 0.90 |
| 0.8-0.9 | 42 | 0.85 | 0.71 |
| 0.9-1.0 | 11 | 0.92 | 0.73 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0474 [+0.0000, +0.1018] *
- lineament_between_candidate_and_nearest_well: +0.0068 [-0.0049, +0.0168]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**pfn25 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0312 [-0.0030, +0.0806]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0119, +0.0363]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
