# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.081 | 0.257 | 0.155 | 0.996 | 1.00 | 43/290 | 16.2 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn21): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 172 | 0.05 | 0.00 |
| 0.1-0.2 | 40 | 0.14 | 0.05 |
| 0.2-0.3 | 19 | 0.25 | 0.47 |
| 0.3-0.4 | 16 | 0.34 | 1.00 |
| 0.4-0.5 | 11 | 0.46 | 1.00 |
| 0.5-0.6 | 19 | 0.55 | 1.00 |
| 0.6-0.7 | 7 | 0.65 | 1.00 |
| 0.7-0.8 | 6 | 0.72 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0085 [-0.0399, +0.0322]
- lineament_between_candidate_and_nearest_well: -0.0651 [-0.1205, +0.0073]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**pfn21 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0204 [-0.0513, +0.0794]
- lineament_between_candidate_and_nearest_well: +0.0281 [-0.0376, +0.0782]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
