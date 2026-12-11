# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.230 | 2.122 | 0.217 | 0.739 | 0.59 | 99/330 | 45.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapseisblk): Brier 0.1000, ECE 0.0961, reservoir fraction 0.101.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 185 | 0.01 | 0.13 |
| 0.1-0.2 | 28 | 0.15 | 0.50 |
| 0.2-0.3 | 7 | 0.25 | 0.14 |
| 0.3-0.4 | 11 | 0.35 | 0.55 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 5 | 0.53 | 0.40 |
| 0.6-0.7 | 7 | 0.66 | 0.29 |
| 0.7-0.8 | 4 | 0.75 | 0.50 |
| 0.8-0.9 | 18 | 0.86 | 0.61 |
| 0.9-1.0 | 61 | 0.99 | 0.56 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0790 [-0.1272, +0.1158]
- lineament_between_candidate_and_nearest_well: -0.0623 [-0.1106, +0.0344]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ik_mapseisblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0838 [-0.0171, +0.2230]
- lineament_between_candidate_and_nearest_well: -0.0481 [-0.0848, +0.0344]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
