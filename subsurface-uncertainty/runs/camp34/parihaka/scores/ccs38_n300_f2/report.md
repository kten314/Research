# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.141 | 0.937 | 0.174 | 0.949 | 0.78 | 120/273 | 21.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.299 | 0.793 | 0.338 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.271 | 0.735 | 0.355 | 0.847 | 0.73 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs38): Brier 0.0442, ECE 0.0431, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.01 | 0.00 |
| 0.1-0.2 | 13 | 0.16 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 7 | 0.35 | 0.00 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.54 | 0.00 |
| 0.6-0.7 | 6 | 0.67 | 0.00 |
| 0.7-0.8 | 7 | 0.75 | 0.00 |
| 0.8-0.9 | 13 | 0.86 | 0.54 |
| 0.9-1.0 | 85 | 0.98 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1133 [-0.0018, +0.1579]
- lineament_between_candidate_and_nearest_well: +0.0016 [-0.0460, +0.0282]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [+0.0242, +0.0390] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0013, +0.0061]

**ccs38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0848 [-0.0407, +0.1277]
- lineament_between_candidate_and_nearest_well: -0.0004 [-0.0499, +0.0251]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
