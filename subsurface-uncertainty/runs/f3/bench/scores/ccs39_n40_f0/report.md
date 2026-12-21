# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.117 | 0.586 | 0.103 | 0.836 | 0.71 | 79/338 | 28.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs39): Brier 0.0321, ECE 0.0316, reservoir fraction 0.037.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 171 | 0.01 | 0.09 |
| 0.1-0.2 | 40 | 0.16 | 0.12 |
| 0.2-0.3 | 19 | 0.25 | 0.16 |
| 0.3-0.4 | 29 | 0.34 | 0.14 |
| 0.4-0.5 | 7 | 0.44 | 0.14 |
| 0.5-0.6 | 12 | 0.53 | 0.17 |
| 0.6-0.7 | 12 | 0.65 | 0.33 |
| 0.7-0.8 | 3 | 0.75 | 0.33 |
| 0.8-0.9 | 12 | 0.86 | 0.83 |
| 0.9-1.0 | 33 | 0.97 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0234 [-0.0854, +0.0870]
- lineament_between_candidate_and_nearest_well: +0.0294 [+0.0087, +0.0376] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**ccs39 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0158 [-0.0643, +0.1261]
- lineament_between_candidate_and_nearest_well: +0.0145 [-0.0104, +0.0283]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
