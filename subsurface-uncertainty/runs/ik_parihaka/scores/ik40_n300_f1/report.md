# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.036 | 0.120 | 0.036 | 0.991 | 0.98 | 78/290 | 7.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik40): Brier 0.0256, ECE 0.0205, reservoir fraction 0.037.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 182 | 0.01 | 0.00 |
| 0.1-0.2 | 18 | 0.15 | 0.06 |
| 0.2-0.3 | 5 | 0.25 | 0.20 |
| 0.3-0.4 | 7 | 0.35 | 0.29 |
| 0.4-0.5 | 5 | 0.44 | 0.40 |
| 0.5-0.6 | 6 | 0.54 | 0.33 |
| 0.6-0.7 | 10 | 0.66 | 0.60 |
| 0.7-0.8 | 10 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.84 | 0.94 |
| 0.9-1.0 | 29 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0012 [-0.0096, +0.0071]
- lineament_between_candidate_and_nearest_well: -0.0352 [-0.0428, +0.0001]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**ik40 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0195 [-0.0670, +0.0039]
- lineament_between_candidate_and_nearest_well: +0.0086 [-0.0518, +0.0640]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
