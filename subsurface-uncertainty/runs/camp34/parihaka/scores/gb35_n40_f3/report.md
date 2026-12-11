# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.256 | 0.864 | 0.237 | 0.697 | 0.45 | 129/302 | 46.8 | gb35: logit@10 |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (gb35): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 115 | 0.02 | 0.14 |
| 0.1-0.2 | 23 | 0.16 | 0.35 |
| 0.2-0.3 | 22 | 0.25 | 0.14 |
| 0.3-0.4 | 13 | 0.35 | 0.08 |
| 0.4-0.5 | 10 | 0.45 | 0.30 |
| 0.5-0.6 | 13 | 0.56 | 0.31 |
| 0.6-0.7 | 16 | 0.66 | 0.56 |
| 0.7-0.8 | 20 | 0.75 | 0.35 |
| 0.8-0.9 | 21 | 0.84 | 0.57 |
| 0.9-1.0 | 49 | 0.96 | 0.39 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1100 [-0.1718, +0.0700]
- lineament_between_candidate_and_nearest_well: -0.0189 [-0.0315, -0.0049] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**gb35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1328 [-0.1840, +0.0534]
- lineament_between_candidate_and_nearest_well: -0.0147 [-0.0302, +0.0003]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
