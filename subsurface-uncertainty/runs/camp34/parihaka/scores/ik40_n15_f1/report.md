# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.165 | 0.510 | 0.109 | 0.786 | 0.45 | 15/290 | 42.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik40): Brier 0.0486, ECE 0.0545, reservoir fraction 0.037.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 149 | 0.02 | 0.07 |
| 0.1-0.2 | 51 | 0.15 | 0.41 |
| 0.2-0.3 | 28 | 0.25 | 0.46 |
| 0.3-0.4 | 47 | 0.34 | 0.43 |
| 0.4-0.5 | 11 | 0.44 | 0.36 |
| 0.5-0.6 | 4 | 0.52 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0296 [-0.0946, +0.0563]
- lineament_between_candidate_and_nearest_well: -0.1028 [-0.1872, +0.0008]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**ik40 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0311 [-0.0967, +0.0544]
- lineament_between_candidate_and_nearest_well: -0.1099 [-0.1998, +0.0006]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
