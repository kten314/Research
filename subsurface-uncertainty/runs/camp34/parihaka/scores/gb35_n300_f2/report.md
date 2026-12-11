# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.153 | 0.502 | 0.188 | 0.896 | 0.65 | 132/273 | 26.0 | gb35: logit@0.1 |
| prior | 0.299 | 0.793 | 0.338 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.271 | 0.735 | 0.355 | 0.847 | 0.73 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (gb35): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 79 | 0.06 | 0.00 |
| 0.1-0.2 | 42 | 0.13 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.36 | 0.00 |
| 0.4-0.5 | 11 | 0.45 | 0.09 |
| 0.5-0.6 | 11 | 0.55 | 0.00 |
| 0.6-0.7 | 17 | 0.65 | 0.65 |
| 0.7-0.8 | 21 | 0.76 | 0.43 |
| 0.8-0.9 | 39 | 0.85 | 0.69 |
| 0.9-1.0 | 33 | 0.95 | 0.58 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0669 [-0.0118, +0.0873]
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0382, +0.0248]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [+0.0242, +0.0390] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0013, +0.0061]

**gb35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0385 [-0.0507, +0.0637]
- lineament_between_candidate_and_nearest_well: -0.0082 [-0.0403, +0.0247]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
