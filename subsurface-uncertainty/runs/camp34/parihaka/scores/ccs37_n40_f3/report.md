# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.111 | 0.393 | 0.093 | 0.919 | 0.78 | 120/302 | 23.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs37): Brier 0.0658, ECE 0.0744, reservoir fraction 0.036.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 69 | 0.04 | 0.00 |
| 0.1-0.2 | 72 | 0.15 | 0.04 |
| 0.2-0.3 | 17 | 0.25 | 0.06 |
| 0.3-0.4 | 24 | 0.35 | 0.17 |
| 0.4-0.5 | 17 | 0.44 | 0.29 |
| 0.5-0.6 | 25 | 0.54 | 0.36 |
| 0.6-0.7 | 21 | 0.67 | 0.67 |
| 0.7-0.8 | 14 | 0.75 | 0.71 |
| 0.8-0.9 | 20 | 0.85 | 0.80 |
| 0.9-1.0 | 23 | 0.96 | 0.87 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0274 [-0.0692, +0.1103]
- lineament_between_candidate_and_nearest_well: -0.0232 [-0.0391, -0.0067] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ccs37 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0502 [-0.0966, +0.0832]
- lineament_between_candidate_and_nearest_well: -0.0190 [-0.0378, -0.0011] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
