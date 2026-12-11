# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.249 | 1.252 | 0.271 | 0.831 | 0.71 | 188/338 | 57.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs36): Brier 0.0482, ECE 0.0542, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 88 | 0.02 | 0.00 |
| 0.1-0.2 | 34 | 0.15 | 0.09 |
| 0.2-0.3 | 6 | 0.25 | 0.33 |
| 0.3-0.4 | 22 | 0.34 | 0.36 |
| 0.4-0.5 | 17 | 0.44 | 0.24 |
| 0.5-0.6 | 23 | 0.52 | 0.13 |
| 0.6-0.7 | 20 | 0.65 | 0.10 |
| 0.7-0.8 | 11 | 0.75 | 0.09 |
| 0.8-0.9 | 36 | 0.84 | 0.06 |
| 0.9-1.0 | 81 | 0.99 | 0.65 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0992 [-0.0029, +0.2937]
- lineament_between_candidate_and_nearest_well: +0.0087 [-0.0585, +0.0382]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**ccs36 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1068 [+0.0107, +0.3723] *
- lineament_between_candidate_and_nearest_well: -0.0063 [-0.0703, +0.0132]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
