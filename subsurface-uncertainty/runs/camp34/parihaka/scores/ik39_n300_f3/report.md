# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.098 | 0.402 | 0.088 | 0.946 | 0.82 | 130/302 | 21.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik39): Brier 0.0497, ECE 0.0483, reservoir fraction 0.036.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 148 | 0.00 | 0.00 |
| 0.1-0.2 | 10 | 0.16 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 10 | 0.35 | 0.10 |
| 0.4-0.5 | 11 | 0.44 | 0.09 |
| 0.5-0.6 | 16 | 0.54 | 0.31 |
| 0.6-0.7 | 17 | 0.65 | 0.41 |
| 0.7-0.8 | 12 | 0.75 | 0.58 |
| 0.8-0.9 | 29 | 0.85 | 0.79 |
| 0.9-1.0 | 45 | 0.97 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0129 [-0.0543, +0.0819]
- lineament_between_candidate_and_nearest_well: +0.0064 [-0.0254, +0.0369]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**ik39 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0373 [-0.0826, +0.0445]
- lineament_between_candidate_and_nearest_well: +0.0098 [-0.0149, +0.0393]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
