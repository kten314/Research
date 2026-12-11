# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.073 | 0.274 | 0.201 | 0.987 | 0.91 | 63/266 | 2.0 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (pfn21): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 82 | 0.08 | 0.00 |
| 0.1-0.2 | 60 | 0.14 | 0.00 |
| 0.2-0.3 | 61 | 0.23 | 0.00 |
| 0.4-0.5 | 19 | 0.47 | 1.00 |
| 0.5-0.6 | 34 | 0.54 | 0.85 |
| 0.6-0.7 | 10 | 0.63 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0549, +0.0200]
- lineament_between_candidate_and_nearest_well: -0.0320 [-0.0384, +0.0028]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**pfn21 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0793 [+0.0033, +0.1547] *
- lineament_between_candidate_and_nearest_well: +0.0499 [-0.0067, +0.0616]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
