# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.161 | 0.493 | 0.132 | 0.804 | 0.35 | 133/273 | 27.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik40): Brier 0.0554, ECE 0.0609, reservoir fraction 0.035.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 103 | 0.01 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.36 | 0.12 |
| 0.4-0.5 | 14 | 0.44 | 0.71 |
| 0.5-0.6 | 36 | 0.54 | 0.53 |
| 0.6-0.7 | 46 | 0.65 | 0.52 |
| 0.7-0.8 | 10 | 0.75 | 0.10 |
| 0.8-0.9 | 17 | 0.83 | 0.29 |
| 0.9-1.0 | 10 | 0.96 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0274 [-0.0315, +0.0904]
- lineament_between_candidate_and_nearest_well: -0.0702 [-0.0821, -0.0032] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ik40 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0320 [-0.0299, +0.1050]
- lineament_between_candidate_and_nearest_well: -0.0719 [-0.0821, -0.0015] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
