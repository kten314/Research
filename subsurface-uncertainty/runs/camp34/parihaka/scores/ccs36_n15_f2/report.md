# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.106 | 0.306 | 0.048 | 0.907 | 0.67 | 79/273 | 24.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs36): Brier 0.0628, ECE 0.0658, reservoir fraction 0.035.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 136 | 0.00 | 0.00 |
| 0.1-0.2 | 21 | 0.16 | 0.14 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 29 | 0.35 | 0.59 |
| 0.4-0.5 | 12 | 0.44 | 0.42 |
| 0.5-0.6 | 33 | 0.53 | 0.52 |
| 0.6-0.7 | 25 | 0.66 | 0.64 |
| 0.7-0.8 | 8 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0349 [-0.0176, +0.1075]
- lineament_between_candidate_and_nearest_well: -0.0305 [-0.0660, +0.0041]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ccs36 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0395 [-0.0207, +0.1222]
- lineament_between_candidate_and_nearest_well: -0.0322 [-0.0760, +0.0067]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
