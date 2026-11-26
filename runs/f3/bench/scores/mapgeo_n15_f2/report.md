# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapgeo | 0.191 | 0.718 | 0.286 | 0.874 | 0.89 | 215/348 | 57.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapgeo): Brier 0.0505, ECE 0.0531, reservoir fraction 0.056.

Reliability (ik_mapgeo):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 52 | 0.01 | 0.12 |
| 0.1-0.2 | 20 | 0.16 | 0.00 |
| 0.2-0.3 | 30 | 0.25 | 0.00 |
| 0.3-0.4 | 31 | 0.34 | 0.03 |
| 0.4-0.5 | 24 | 0.44 | 0.00 |
| 0.5-0.6 | 47 | 0.53 | 0.17 |
| 0.6-0.7 | 50 | 0.67 | 0.22 |
| 0.7-0.8 | 34 | 0.75 | 0.06 |
| 0.9-1.0 | 60 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapgeo** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0821 [+0.0262, +0.1136] *
- lineament_between_candidate_and_nearest_well: +0.0332 [+0.0052, +0.0474] *

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ik_mapgeo minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0668 [+0.0030, +0.1044] *
- lineament_between_candidate_and_nearest_well: +0.0544 [+0.0049, +0.0740] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
