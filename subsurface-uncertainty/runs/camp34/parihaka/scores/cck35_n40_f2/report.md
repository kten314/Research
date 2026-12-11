# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.105 | 0.799 | 0.098 | 0.932 | 0.75 | 69/273 | 15.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (cck35): Brier 0.0569, ECE 0.0597, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 192 | 0.01 | 0.04 |
| 0.1-0.2 | 12 | 0.15 | 0.58 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.8-0.9 | 5 | 0.85 | 0.80 |
| 0.9-1.0 | 63 | 0.98 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0616 [-0.0000, +0.1221]
- lineament_between_candidate_and_nearest_well: +0.0038 [-0.0477, +0.0438]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**cck35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0522 [-0.0101, +0.1063]
- lineament_between_candidate_and_nearest_well: +0.0027 [-0.0452, +0.0393]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
