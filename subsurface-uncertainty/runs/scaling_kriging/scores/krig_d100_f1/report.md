# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.033 | 0.397 | 0.036 | 0.947 | 0.98 | 61/290 | 6.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapblk): Brier 0.0327, ECE 0.0325, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 225 | 0.00 | 0.03 |
| 0.3-0.4 | 4 | 0.31 | 0.75 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.8-0.9 | 2 | 0.84 | 1.00 |
| 0.9-1.0 | 58 | 1.00 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0247 [-0.0513, +0.0187]
- lineament_between_candidate_and_nearest_well: -0.0558 [-0.0955, +0.0058]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ik_mapblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0043 [-0.1104, +0.0768]
- lineament_between_candidate_and_nearest_well: +0.0374 [-0.0497, +0.1042]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
