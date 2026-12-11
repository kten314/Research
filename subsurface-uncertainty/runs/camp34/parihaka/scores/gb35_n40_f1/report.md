# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| gb35 | 0.185 | 0.548 | 0.249 | 0.891 | 0.72 | 193/290 | 51.2 | gb35: logit@0.1 |
| prior | 0.312 | 0.818 | 0.359 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.306 | 0.805 | 0.355 | 0.673 | 0.74 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (gb35): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (gb35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.09 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.00 |
| 0.2-0.3 | 26 | 0.27 | 0.04 |
| 0.3-0.4 | 41 | 0.36 | 0.02 |
| 0.4-0.5 | 58 | 0.44 | 0.05 |
| 0.5-0.6 | 40 | 0.55 | 0.15 |
| 0.6-0.7 | 43 | 0.64 | 0.47 |
| 0.7-0.8 | 41 | 0.75 | 0.71 |
| 0.8-0.9 | 9 | 0.85 | 0.89 |
| 0.9-1.0 | 2 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**gb35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0313, +0.0604]
- lineament_between_candidate_and_nearest_well: -0.0178 [-0.0753, +0.0281]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0474 [+0.0152, +0.0650] *
- lineament_between_candidate_and_nearest_well: +0.0172 [-0.0038, +0.0410]

**gb35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0122 [-0.0580, +0.0149]
- lineament_between_candidate_and_nearest_well: -0.0350 [-0.0800, +0.0014]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
