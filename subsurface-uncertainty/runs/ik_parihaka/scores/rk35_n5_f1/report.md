# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.429 | 5.608 | 0.433 | 0.567 | 0.29 | 141/290 | 58.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (rk35): Brier 0.0804, ECE 0.0811, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 140 | 0.00 | 0.19 |
| 0.1-0.2 | 5 | 0.15 | 0.60 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.31 | 0.50 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 3 | 0.54 | 0.00 |
| 0.6-0.7 | 2 | 0.69 | 0.00 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.9-1.0 | 131 | 1.00 | 0.30 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0754 [-0.1829, +0.1989]
- lineament_between_candidate_and_nearest_well: -0.0224 [-0.0474, +0.0408]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**rk35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1368 [-0.1837, +0.3214]
- lineament_between_candidate_and_nearest_well: -0.0351 [-0.0732, +0.0107]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
