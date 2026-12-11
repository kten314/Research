# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.041 | 0.132 | 0.069 | 0.997 | 0.98 | 92/290 | 8.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapseisblk): Brier 0.0532, ECE 0.0552, reservoir fraction 0.037.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 189 | 0.00 | 0.00 |
| 0.1-0.2 | 3 | 0.17 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.35 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 6 | 0.53 | 0.00 |
| 0.6-0.7 | 26 | 0.66 | 0.54 |
| 0.7-0.8 | 22 | 0.75 | 1.00 |
| 0.8-0.9 | 23 | 0.84 | 1.00 |
| 0.9-1.0 | 11 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0223 [+0.0000, +0.0335]
- lineament_between_candidate_and_nearest_well: +0.0047 [+0.0000, +0.0080]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**ik_mapseisblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0836 [-0.0008, +0.1527]
- lineament_between_candidate_and_nearest_well: -0.0081 [-0.0274, +0.0031]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
