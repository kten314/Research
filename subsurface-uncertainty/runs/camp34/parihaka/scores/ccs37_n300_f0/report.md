# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.044 | 0.349 | 0.076 | 0.983 | 0.91 | 77/266 | 7.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.285 | 0.764 | 0.339 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.260 | 0.714 | 0.318 | 0.793 | 0.55 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs37): Brier 0.0457, ECE 0.0474, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 163 | 0.01 | 0.00 |
| 0.1-0.2 | 11 | 0.16 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.35 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 6 | 0.55 | 0.00 |
| 0.6-0.7 | 3 | 0.67 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |
| 0.8-0.9 | 5 | 0.84 | 1.00 |
| 0.9-1.0 | 56 | 0.98 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0068 [-0.0331, +0.0097]
- lineament_between_candidate_and_nearest_well: -0.0048 [-0.0164, +0.0048]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0026, +0.0284]
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0067, +0.0040]

**ccs37 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0243 [-0.0418, -0.0033] *
- lineament_between_candidate_and_nearest_well: -0.0026 [-0.0107, +0.0106]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
