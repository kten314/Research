# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.190 | 2.353 | 0.195 | 0.706 | 0.60 | 51/290 | 33.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapseisblk): Brier 0.0626, ECE 0.0633, reservoir fraction 0.037.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 225 | 0.00 | 0.15 |
| 0.1-0.2 | 6 | 0.16 | 0.17 |
| 0.2-0.3 | 5 | 0.25 | 1.00 |
| 0.3-0.4 | 3 | 0.35 | 0.67 |
| 0.5-0.6 | 3 | 0.50 | 0.00 |
| 0.6-0.7 | 5 | 0.64 | 0.20 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |
| 0.9-1.0 | 42 | 1.00 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0077 [-0.0853, +0.0708]
- lineament_between_candidate_and_nearest_well: -0.1116 [-0.2055, +0.0522]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ik_mapseisblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0213 [-0.0640, +0.0701]
- lineament_between_candidate_and_nearest_well: -0.0184 [-0.0719, +0.0522]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
