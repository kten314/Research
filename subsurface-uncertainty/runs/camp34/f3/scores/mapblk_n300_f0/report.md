# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.134 | 0.727 | 0.174 | 0.823 | 0.78 | 109/338 | 34.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapblk): Brier 0.0388, ECE 0.0444, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 129 | 0.01 | 0.07 |
| 0.1-0.2 | 46 | 0.15 | 0.26 |
| 0.2-0.3 | 21 | 0.25 | 0.05 |
| 0.3-0.4 | 33 | 0.36 | 0.00 |
| 0.4-0.5 | 25 | 0.44 | 0.00 |
| 0.5-0.6 | 10 | 0.52 | 0.20 |
| 0.6-0.7 | 9 | 0.66 | 0.11 |
| 0.7-0.8 | 5 | 0.75 | 0.00 |
| 0.9-1.0 | 60 | 0.99 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0495 [-0.0119, +0.1091]
- lineament_between_candidate_and_nearest_well: -0.0037 [-0.0483, +0.0454]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**ik_mapblk minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0087 [-0.0398, +0.0610]
- lineament_between_candidate_and_nearest_well: -0.0034 [-0.0454, +0.0463]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
