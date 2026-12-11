# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| c26 | 0.134 | 0.388 | 0.156 | 0.874 | 0.75 | 160/338 | 46.8 | c26: generator realizations scored on Kaggle; per-candidate P and block volumes transferred |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (c26): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (c26):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 105 | 0.01 | 0.00 |
| 0.1-0.2 | 20 | 0.15 | 0.05 |
| 0.2-0.3 | 13 | 0.25 | 0.23 |
| 0.3-0.4 | 40 | 0.35 | 0.25 |
| 0.4-0.5 | 37 | 0.44 | 0.16 |
| 0.5-0.6 | 48 | 0.53 | 0.15 |
| 0.6-0.7 | 27 | 0.65 | 0.26 |
| 0.7-0.8 | 10 | 0.75 | 0.60 |
| 0.8-0.9 | 27 | 0.84 | 1.00 |
| 0.9-1.0 | 11 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**c26** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0168 [-0.0273, +0.1061]
- lineament_between_candidate_and_nearest_well: +0.0024 [-0.0431, +0.0227]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**c26 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [-0.0137, +0.1801]
- lineament_between_candidate_and_nearest_well: -0.0126 [-0.0548, +0.0061]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
