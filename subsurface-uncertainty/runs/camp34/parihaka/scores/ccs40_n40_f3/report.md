# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.112 | 0.466 | 0.062 | 0.897 | 0.72 | 87/302 | 25.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs40): Brier 0.0514, ECE 0.0538, reservoir fraction 0.036.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 166 | 0.01 | 0.03 |
| 0.1-0.2 | 24 | 0.16 | 0.21 |
| 0.2-0.3 | 12 | 0.25 | 0.50 |
| 0.3-0.4 | 13 | 0.36 | 0.54 |
| 0.4-0.5 | 10 | 0.44 | 0.50 |
| 0.5-0.6 | 21 | 0.54 | 0.52 |
| 0.6-0.7 | 17 | 0.66 | 0.76 |
| 0.7-0.8 | 9 | 0.75 | 0.56 |
| 0.8-0.9 | 13 | 0.85 | 0.62 |
| 0.9-1.0 | 17 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0312 [-0.0917, +0.0948]
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0397, -0.0017] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ccs40 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0540 [-0.1191, +0.0671]
- lineament_between_candidate_and_nearest_well: -0.0126 [-0.0383, +0.0039]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
