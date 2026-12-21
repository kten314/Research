# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.059 | 0.179 | 0.046 | 0.977 | 0.88 | 67/290 | 12.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs39): Brier 0.0366, ECE 0.0339, reservoir fraction 0.037.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 183 | 0.01 | 0.00 |
| 0.1-0.2 | 17 | 0.15 | 0.24 |
| 0.2-0.3 | 10 | 0.25 | 0.30 |
| 0.3-0.4 | 13 | 0.35 | 0.54 |
| 0.4-0.5 | 10 | 0.44 | 0.60 |
| 0.5-0.6 | 14 | 0.52 | 0.57 |
| 0.6-0.7 | 8 | 0.65 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 0.80 |
| 0.8-0.9 | 12 | 0.85 | 1.00 |
| 0.9-1.0 | 18 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [-0.0292, +0.0739]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0521, +0.0043]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**ccs39 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0173 [-0.0069, +0.0515]
- lineament_between_candidate_and_nearest_well: +0.0349 [-0.0330, +0.0738]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
