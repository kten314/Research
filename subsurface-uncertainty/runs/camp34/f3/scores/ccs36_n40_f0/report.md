# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.159 | 0.907 | 0.182 | 0.901 | 0.66 | 143/338 | 31.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs36): Brier 0.0380, ECE 0.0427, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 113 | 0.03 | 0.00 |
| 0.1-0.2 | 55 | 0.15 | 0.02 |
| 0.2-0.3 | 9 | 0.25 | 0.22 |
| 0.3-0.4 | 18 | 0.34 | 0.11 |
| 0.4-0.5 | 11 | 0.44 | 0.27 |
| 0.5-0.6 | 8 | 0.53 | 0.12 |
| 0.6-0.7 | 15 | 0.66 | 0.33 |
| 0.7-0.8 | 11 | 0.75 | 0.55 |
| 0.8-0.9 | 26 | 0.85 | 0.50 |
| 0.9-1.0 | 72 | 0.98 | 0.62 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0425 [+0.0147, +0.1173] *
- lineament_between_candidate_and_nearest_well: +0.0232 [-0.0184, +0.0742]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**ccs36 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0055 [-0.0221, +0.0642]
- lineament_between_candidate_and_nearest_well: +0.0400 [-0.0095, +0.1063]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
