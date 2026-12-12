# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.023 | 0.209 | 0.036 | 0.986 | 0.92 | 63/266 | 2.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ccs37): Brier 0.0290, ECE 0.0312, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 182 | 0.00 | 0.00 |
| 0.1-0.2 | 13 | 0.15 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 4 | 0.33 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 16 | 0.86 | 0.94 |
| 0.9-1.0 | 44 | 0.98 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0064 [-0.0030, +0.0273]
- lineament_between_candidate_and_nearest_well: +0.0001 [-0.0036, +0.0118]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**ccs37 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0170 [-0.0680, +0.0112]
- lineament_between_candidate_and_nearest_well: +0.0395 [-0.0008, +0.0673]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
