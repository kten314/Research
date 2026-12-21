# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.032 | 0.305 | 0.049 | 0.986 | 0.91 | 71/266 | 5.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.285 | 0.764 | 0.339 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.260 | 0.714 | 0.318 | 0.793 | 0.55 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs39): Brier 0.0430, ECE 0.0421, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 180 | 0.00 | 0.00 |
| 0.1-0.2 | 9 | 0.15 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.38 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.55 | 0.00 |
| 0.6-0.7 | 1 | 0.62 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |
| 0.9-1.0 | 62 | 0.99 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0071 [-0.0394, +0.0107]
- lineament_between_candidate_and_nearest_well: -0.0041 [-0.0147, +0.0070]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0026, +0.0284]
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0067, +0.0040]

**ccs39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0246 [-0.0450, -0.0022] *
- lineament_between_candidate_and_nearest_well: -0.0019 [-0.0089, +0.0123]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
