# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.092 | 0.293 | 0.177 | 0.995 | 1.00 | 36/290 | 20.4 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn20): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.06 | 0.00 |
| 0.1-0.2 | 52 | 0.15 | 0.02 |
| 0.2-0.3 | 28 | 0.24 | 0.43 |
| 0.3-0.4 | 20 | 0.35 | 1.00 |
| 0.4-0.5 | 17 | 0.45 | 1.00 |
| 0.5-0.6 | 10 | 0.55 | 1.00 |
| 0.6-0.7 | 7 | 0.65 | 1.00 |
| 0.7-0.8 | 3 | 0.72 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0210 [-0.0647, +0.0310]
- lineament_between_candidate_and_nearest_well: -0.0691 [-0.1279, +0.0058]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**pfn20 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0079 [-0.0755, +0.0571]
- lineament_between_candidate_and_nearest_well: +0.0241 [-0.0313, +0.0708]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
