# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.123 | 0.395 | 0.146 | 0.852 | 0.78 | 116/338 | 36.2 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn20): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 141 | 0.02 | 0.09 |
| 0.1-0.2 | 38 | 0.14 | 0.18 |
| 0.2-0.3 | 24 | 0.25 | 0.08 |
| 0.3-0.4 | 18 | 0.37 | 0.00 |
| 0.4-0.5 | 33 | 0.45 | 0.09 |
| 0.5-0.6 | 17 | 0.55 | 0.06 |
| 0.6-0.7 | 12 | 0.65 | 0.33 |
| 0.7-0.8 | 12 | 0.74 | 0.58 |
| 0.8-0.9 | 14 | 0.86 | 0.93 |
| 0.9-1.0 | 29 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0267 [-0.0243, +0.0821]
- lineament_between_candidate_and_nearest_well: +0.0133 [-0.0471, +0.0702]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**pfn20 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0409 [-0.0213, +0.1159]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0404, +0.0355]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
