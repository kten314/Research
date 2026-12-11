# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.218 | 1.748 | 0.192 | 0.744 | 0.42 | 83/273 | 35.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (cck35): Brier 0.0671, ECE 0.0697, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 163 | 0.00 | 0.10 |
| 0.1-0.2 | 11 | 0.16 | 0.27 |
| 0.2-0.3 | 7 | 0.25 | 0.71 |
| 0.3-0.4 | 9 | 0.35 | 0.44 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 12 | 0.52 | 0.58 |
| 0.6-0.7 | 14 | 0.66 | 0.50 |
| 0.7-0.8 | 6 | 0.75 | 0.50 |
| 0.8-0.9 | 12 | 0.83 | 0.42 |
| 0.9-1.0 | 37 | 0.98 | 0.41 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0230 [-0.1098, +0.2093]
- lineament_between_candidate_and_nearest_well: -0.0522 [-0.0758, +0.0337]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**cck35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0275 [-0.1113, +0.2211]
- lineament_between_candidate_and_nearest_well: -0.0540 [-0.0756, +0.0363]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
