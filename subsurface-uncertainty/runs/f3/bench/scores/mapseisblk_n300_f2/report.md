# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.035 | 0.367 | 0.057 | 0.949 | 0.99 | 87/348 | 6.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapseisblk): Brier 0.0207, ECE 0.0188, reservoir fraction 0.056.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 225 | 0.01 | 0.03 |
| 0.1-0.2 | 12 | 0.17 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 16 | 0.32 | 0.00 |
| 0.4-0.5 | 5 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.50 | 1.00 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.9-1.0 | 77 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0017 [-0.0258, +0.0254]
- lineament_between_candidate_and_nearest_well: +0.0100 [-0.0212, +0.0416]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**ik_mapseisblk minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0047 [-0.0966, +0.0606]
- lineament_between_candidate_and_nearest_well: +0.0102 [-0.0548, +0.0428]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
