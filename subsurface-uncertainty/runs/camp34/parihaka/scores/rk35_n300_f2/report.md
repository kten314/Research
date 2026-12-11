# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.078 | 0.786 | 0.086 | 0.949 | 0.84 | 91/273 | 11.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.299 | 0.793 | 0.338 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.271 | 0.735 | 0.355 | 0.847 | 0.73 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (rk35): Brier 0.0469, ECE 0.0477, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 173 | 0.00 | 0.01 |
| 0.1-0.2 | 5 | 0.12 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.35 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.00 |
| 0.6-0.7 | 5 | 0.65 | 0.60 |
| 0.8-0.9 | 8 | 0.83 | 0.38 |
| 0.9-1.0 | 72 | 1.00 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0385 [-0.0089, +0.0875]
- lineament_between_candidate_and_nearest_well: +0.0061 [-0.0150, +0.0291]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [+0.0242, +0.0390] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0013, +0.0061]

**rk35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0101 [-0.0408, +0.0640]
- lineament_between_candidate_and_nearest_well: +0.0041 [-0.0175, +0.0239]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
