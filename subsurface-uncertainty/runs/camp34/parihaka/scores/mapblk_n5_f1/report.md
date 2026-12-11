# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.649 | 7.709 | 0.693 | 0.645 | 0.29 | 290/290 | 88.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.495 | 1.275 | 0.559 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.495 | 1.273 | 0.560 | 0.975 | 0.88 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapblk): Brier 0.1331, ECE 0.1379, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.6-0.7 | 41 | 0.65 | 0.00 |
| 0.7-0.8 | 10 | 0.75 | 0.00 |
| 0.8-0.9 | 13 | 0.83 | 0.00 |
| 0.9-1.0 | 226 | 1.00 | 0.31 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2664 [-0.1970, +0.3636]
- lineament_between_candidate_and_nearest_well: -0.0336 [-0.0701, -0.0005] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2054 [+0.0001, +0.2236] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0160, +0.0071]

**ik_mapblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0610 [-0.2753, +0.1438]
- lineament_between_candidate_and_nearest_well: -0.0207 [-0.0701, -0.0004] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
