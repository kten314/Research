# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.218 | 0.629 | 0.168 | 0.753 | 0.53 | 255/330 | 63.2 | gb35: logit@0.01 |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (gb35): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.3-0.4 | 75 | 0.38 | 0.00 |
| 0.4-0.5 | 182 | 0.47 | 0.33 |
| 0.5-0.6 | 73 | 0.53 | 0.51 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0031 [-0.0480, +0.0188]
- lineament_between_candidate_and_nearest_well: +0.0031 [-0.0014, +0.0080]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**gb35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0283, +0.0059]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0034, +0.0069]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
