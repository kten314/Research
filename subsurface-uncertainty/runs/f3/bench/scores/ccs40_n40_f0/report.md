# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.116 | 0.741 | 0.080 | 0.825 | 0.69 | 76/338 | 27.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs40): Brier 0.0268, ECE 0.0236, reservoir fraction 0.037.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 195 | 0.01 | 0.09 |
| 0.1-0.2 | 37 | 0.15 | 0.16 |
| 0.2-0.3 | 14 | 0.25 | 0.14 |
| 0.3-0.4 | 16 | 0.33 | 0.19 |
| 0.4-0.5 | 7 | 0.44 | 0.29 |
| 0.5-0.6 | 12 | 0.52 | 0.33 |
| 0.6-0.7 | 12 | 0.66 | 0.42 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 25 | 0.85 | 0.80 |
| 0.9-1.0 | 18 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0268 [-0.0907, +0.0837]
- lineament_between_candidate_and_nearest_well: +0.0304 [+0.0093, +0.0396] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**ccs40 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0192 [-0.0721, +0.1206]
- lineament_between_candidate_and_nearest_well: +0.0155 [-0.0098, +0.0314]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
