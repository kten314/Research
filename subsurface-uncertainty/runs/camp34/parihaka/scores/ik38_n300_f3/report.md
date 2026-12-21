# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.121 | 0.642 | 0.142 | 0.949 | 0.83 | 139/302 | 22.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik38): Brier 0.0519, ECE 0.0505, reservoir fraction 0.036.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 139 | 0.00 | 0.00 |
| 0.1-0.2 | 11 | 0.14 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 9 | 0.36 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 13 | 0.54 | 0.08 |
| 0.6-0.7 | 14 | 0.66 | 0.21 |
| 0.7-0.8 | 11 | 0.75 | 0.27 |
| 0.8-0.9 | 28 | 0.85 | 0.64 |
| 0.9-1.0 | 71 | 0.98 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0164 [-0.0615, +0.0987]
- lineament_between_candidate_and_nearest_well: +0.0100 [-0.0248, +0.0504]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**ik38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0408 [-0.0898, +0.0613]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0143, +0.0530]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
