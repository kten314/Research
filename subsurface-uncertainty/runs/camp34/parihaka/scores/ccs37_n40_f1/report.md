# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.097 | 0.300 | 0.145 | 0.971 | 0.91 | 122/290 | 20.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.312 | 0.818 | 0.359 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.306 | 0.805 | 0.355 | 0.673 | 0.74 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs37): Brier 0.0508, ECE 0.0545, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 97 | 0.02 | 0.00 |
| 0.1-0.2 | 42 | 0.15 | 0.00 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 18 | 0.33 | 0.00 |
| 0.4-0.5 | 10 | 0.44 | 0.00 |
| 0.5-0.6 | 14 | 0.54 | 0.29 |
| 0.6-0.7 | 22 | 0.66 | 0.27 |
| 0.7-0.8 | 14 | 0.75 | 0.43 |
| 0.8-0.9 | 28 | 0.83 | 0.71 |
| 0.9-1.0 | 34 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0418 [-0.0087, +0.0551]
- lineament_between_candidate_and_nearest_well: -0.0602 [-0.1111, +0.0009]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0474 [+0.0152, +0.0650] *
- lineament_between_candidate_and_nearest_well: +0.0172 [-0.0038, +0.0410]

**ccs37 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0056 [-0.0378, +0.0138]
- lineament_between_candidate_and_nearest_well: -0.0773 [-0.1162, -0.0019] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
