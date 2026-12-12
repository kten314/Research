# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.034 | 0.154 | 0.098 | 0.988 | 0.92 | 63/266 | 2.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.298 | 0.790 | 0.357 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.286 | 0.765 | 0.346 | 0.783 | 0.74 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs37): Brier 0.0478, ECE 0.0504, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.03 | 0.00 |
| 0.1-0.2 | 54 | 0.14 | 0.00 |
| 0.2-0.3 | 13 | 0.25 | 0.00 |
| 0.3-0.4 | 10 | 0.33 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.56 | 1.00 |
| 0.6-0.7 | 10 | 0.67 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 32 | 0.84 | 0.91 |
| 0.9-1.0 | 13 | 0.95 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0021, +0.0185]
- lineament_between_candidate_and_nearest_well: -0.0014 [-0.0180, +0.0065]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [+0.0095, +0.0335] *
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0001, +0.0231]

**ccs37 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0115 [-0.0300, +0.0068]
- lineament_between_candidate_and_nearest_well: -0.0095 [-0.0313, +0.0053]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
