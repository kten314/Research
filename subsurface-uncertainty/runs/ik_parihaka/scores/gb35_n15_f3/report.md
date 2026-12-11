# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.150 | 0.455 | 0.103 | 0.850 | 0.73 | 46/302 | 32.6 | gb35: logit@1 |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (gb35): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.03 | 0.07 |
| 0.1-0.2 | 49 | 0.14 | 0.29 |
| 0.2-0.3 | 32 | 0.24 | 0.38 |
| 0.3-0.4 | 22 | 0.34 | 0.50 |
| 0.4-0.5 | 18 | 0.43 | 0.78 |
| 0.5-0.6 | 15 | 0.54 | 0.80 |
| 0.6-0.7 | 9 | 0.64 | 0.56 |
| 0.7-0.8 | 2 | 0.73 | 1.00 |
| 0.8-0.9 | 2 | 0.85 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0258 [-0.0184, +0.1064]
- lineament_between_candidate_and_nearest_well: -0.0112 [-0.0636, +0.0464]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**gb35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0062 [-0.0185, +0.0417]
- lineament_between_candidate_and_nearest_well: +0.0200 [-0.0028, +0.0843]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
