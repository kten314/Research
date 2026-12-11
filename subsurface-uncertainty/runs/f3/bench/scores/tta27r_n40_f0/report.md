# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.091 | 0.312 | 0.049 | 0.885 | 0.76 | 68/338 | 22.0 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (tta27r): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 167 | 0.02 | 0.05 |
| 0.1-0.2 | 52 | 0.15 | 0.15 |
| 0.2-0.3 | 36 | 0.25 | 0.19 |
| 0.3-0.4 | 15 | 0.35 | 0.13 |
| 0.4-0.5 | 11 | 0.44 | 0.27 |
| 0.5-0.6 | 6 | 0.56 | 0.50 |
| 0.6-0.7 | 5 | 0.64 | 0.40 |
| 0.7-0.8 | 9 | 0.74 | 0.78 |
| 0.8-0.9 | 6 | 0.85 | 1.00 |
| 0.9-1.0 | 31 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0374 [-0.0811, +0.0481]
- lineament_between_candidate_and_nearest_well: +0.0262 [+0.0042, +0.0410] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**tta27r minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0298 [-0.0667, +0.0971]
- lineament_between_candidate_and_nearest_well: +0.0113 [-0.0149, +0.0321]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
