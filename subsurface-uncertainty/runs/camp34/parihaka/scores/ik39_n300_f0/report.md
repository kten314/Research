# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.031 | 0.307 | 0.053 | 0.984 | 0.91 | 71/266 | 5.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.285 | 0.764 | 0.339 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.260 | 0.714 | 0.318 | 0.793 | 0.55 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik39): Brier 0.0423, ECE 0.0414, reservoir fraction 0.035.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 176 | 0.00 | 0.00 |
| 0.1-0.2 | 13 | 0.17 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.33 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 3 | 0.50 | 0.00 |
| 0.6-0.7 | 1 | 0.69 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.86 | 1.00 |
| 0.9-1.0 | 55 | 0.99 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0043 [-0.0276, +0.0099]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0069, +0.0066]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0026, +0.0284]
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0067, +0.0040]

**ik39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0218 [-0.0380, +0.0010]
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0087, +0.0125]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
