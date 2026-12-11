# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.084 | 0.544 | 0.057 | 0.938 | 0.85 | 100/302 | 14.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (cck35): Brier 0.0524, ECE 0.0528, reservoir fraction 0.036.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 166 | 0.00 | 0.02 |
| 0.1-0.2 | 15 | 0.15 | 0.07 |
| 0.2-0.3 | 8 | 0.25 | 0.12 |
| 0.3-0.4 | 13 | 0.35 | 0.15 |
| 0.4-0.5 | 6 | 0.44 | 0.50 |
| 0.5-0.6 | 9 | 0.53 | 0.56 |
| 0.6-0.7 | 11 | 0.65 | 0.45 |
| 0.7-0.8 | 5 | 0.75 | 0.80 |
| 0.8-0.9 | 23 | 0.86 | 0.83 |
| 0.9-1.0 | 46 | 0.99 | 0.85 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0108 [-0.0552, +0.0755]
- lineament_between_candidate_and_nearest_well: +0.0015 [-0.0292, +0.0347]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**cck35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0352 [-0.0835, +0.0364]
- lineament_between_candidate_and_nearest_well: +0.0050 [-0.0196, +0.0306]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
