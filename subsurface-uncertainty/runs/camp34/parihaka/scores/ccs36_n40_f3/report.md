# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.113 | 0.667 | 0.077 | 0.907 | 0.75 | 111/302 | 21.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs36): Brier 0.0696, ECE 0.0749, reservoir fraction 0.036.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 158 | 0.02 | 0.03 |
| 0.1-0.2 | 14 | 0.15 | 0.14 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 13 | 0.33 | 0.23 |
| 0.4-0.5 | 9 | 0.44 | 0.11 |
| 0.5-0.6 | 11 | 0.52 | 0.55 |
| 0.6-0.7 | 16 | 0.66 | 0.50 |
| 0.7-0.8 | 8 | 0.75 | 0.62 |
| 0.8-0.9 | 21 | 0.85 | 0.67 |
| 0.9-1.0 | 46 | 0.98 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.0830, +0.1571]
- lineament_between_candidate_and_nearest_well: -0.0226 [-0.0477, -0.0001] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ccs36 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0518 [-0.1104, +0.1308]
- lineament_between_candidate_and_nearest_well: -0.0184 [-0.0463, +0.0054]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
