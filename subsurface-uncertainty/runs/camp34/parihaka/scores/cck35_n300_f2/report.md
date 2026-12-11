# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.082 | 0.292 | 0.081 | 0.958 | 0.82 | 102/273 | 14.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.299 | 0.793 | 0.338 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.271 | 0.735 | 0.355 | 0.847 | 0.73 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (cck35): Brier 0.0446, ECE 0.0444, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 154 | 0.00 | 0.00 |
| 0.1-0.2 | 10 | 0.16 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 6 | 0.35 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.22 |
| 0.5-0.6 | 3 | 0.54 | 0.00 |
| 0.6-0.7 | 9 | 0.65 | 0.44 |
| 0.7-0.8 | 9 | 0.75 | 0.56 |
| 0.8-0.9 | 32 | 0.86 | 0.75 |
| 0.9-1.0 | 40 | 0.97 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0594 [-0.0001, +0.0889]
- lineament_between_candidate_and_nearest_well: +0.0075 [-0.0090, +0.0275]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [+0.0242, +0.0390] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0013, +0.0061]

**cck35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0310 [-0.0391, +0.0654]
- lineament_between_candidate_and_nearest_well: +0.0055 [-0.0121, +0.0223]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
