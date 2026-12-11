# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.195 | 0.579 | 0.121 | 0.510 | 0.26 | 74/338 | 58.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapblk): Brier 0.0543, ECE 0.0628, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 7 | 0.05 | 0.00 |
| 0.1-0.2 | 66 | 0.17 | 0.26 |
| 0.2-0.3 | 61 | 0.25 | 0.25 |
| 0.3-0.4 | 130 | 0.34 | 0.22 |
| 0.4-0.5 | 41 | 0.44 | 0.22 |
| 0.5-0.6 | 30 | 0.53 | 0.23 |
| 0.6-0.7 | 2 | 0.62 | 0.50 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0638 [+0.0157, +0.1401] *
- lineament_between_candidate_and_nearest_well: -0.0060 [-0.0231, +0.0219]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**ik_mapblk minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0246 [-0.0046, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0077 [-0.0184, +0.0226]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
