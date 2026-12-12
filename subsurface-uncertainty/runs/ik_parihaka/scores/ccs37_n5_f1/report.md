# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.109 | 0.698 | 0.152 | 0.870 | 0.84 | 100/290 | 21.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs37): Brier 0.0549, ECE 0.0612, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 89 | 0.01 | 0.10 |
| 0.1-0.2 | 53 | 0.15 | 0.00 |
| 0.2-0.3 | 24 | 0.25 | 0.00 |
| 0.3-0.4 | 24 | 0.34 | 0.00 |
| 0.4-0.5 | 15 | 0.44 | 0.13 |
| 0.5-0.6 | 28 | 0.53 | 0.39 |
| 0.6-0.7 | 19 | 0.65 | 0.63 |
| 0.7-0.8 | 16 | 0.75 | 0.88 |
| 0.8-0.9 | 20 | 0.83 | 1.00 |
| 0.9-1.0 | 2 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0068, +0.0511]
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0104, +0.0135]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**ccs37 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0821 [+0.0091, +0.1359] *
- lineament_between_candidate_and_nearest_well: -0.0163 [-0.0293, -0.0035] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
