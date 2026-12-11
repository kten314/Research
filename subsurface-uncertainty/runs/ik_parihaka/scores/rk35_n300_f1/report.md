# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.031 | 0.203 | 0.033 | 0.980 | 0.98 | 66/290 | 5.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (rk35): Brier 0.0338, ECE 0.0339, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 212 | 0.00 | 0.01 |
| 0.1-0.2 | 8 | 0.16 | 0.38 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 3 | 0.35 | 0.33 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 2 | 0.53 | 0.50 |
| 0.6-0.7 | 5 | 0.69 | 0.80 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.84 | 1.00 |
| 0.9-1.0 | 47 | 1.00 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0003 [-0.0098, +0.0052]
- lineament_between_candidate_and_nearest_well: -0.0327 [-0.0580, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**rk35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0211 [-0.0729, +0.0095]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0506, +0.0464]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
