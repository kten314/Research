# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.113 | 0.472 | 0.056 | 0.893 | 0.72 | 91/302 | 23.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs39): Brier 0.0548, ECE 0.0581, reservoir fraction 0.036.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.01 | 0.03 |
| 0.1-0.2 | 22 | 0.16 | 0.18 |
| 0.2-0.3 | 16 | 0.25 | 0.44 |
| 0.3-0.4 | 11 | 0.35 | 0.36 |
| 0.4-0.5 | 9 | 0.44 | 0.56 |
| 0.5-0.6 | 19 | 0.52 | 0.63 |
| 0.6-0.7 | 23 | 0.65 | 0.65 |
| 0.7-0.8 | 9 | 0.75 | 0.56 |
| 0.8-0.9 | 14 | 0.84 | 0.57 |
| 0.9-1.0 | 17 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0320 [-0.0914, +0.1012]
- lineament_between_candidate_and_nearest_well: -0.0145 [-0.0346, -0.0006] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ccs39 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0548 [-0.1188, +0.0735]
- lineament_between_candidate_and_nearest_well: -0.0103 [-0.0332, +0.0050]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
