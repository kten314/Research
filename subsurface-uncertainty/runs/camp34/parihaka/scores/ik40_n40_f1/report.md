# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.044 | 0.149 | 0.066 | 0.992 | 1.00 | 66/290 | 6.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.312 | 0.818 | 0.359 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.306 | 0.805 | 0.355 | 0.673 | 0.74 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik40): Brier 0.0374, ECE 0.0376, reservoir fraction 0.037.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 184 | 0.01 | 0.00 |
| 0.1-0.2 | 24 | 0.15 | 0.12 |
| 0.2-0.3 | 8 | 0.25 | 0.12 |
| 0.3-0.4 | 8 | 0.34 | 0.50 |
| 0.4-0.5 | 11 | 0.44 | 0.64 |
| 0.5-0.6 | 9 | 0.53 | 1.00 |
| 0.6-0.7 | 9 | 0.65 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.84 | 1.00 |
| 0.9-1.0 | 13 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0276 [-0.0481, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0067 [-0.0208, +0.0200]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0474 [+0.0152, +0.0650] *
- lineament_between_candidate_and_nearest_well: +0.0172 [-0.0038, +0.0410]

**ik40 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0750 [-0.1103, -0.0152] *
- lineament_between_candidate_and_nearest_well: -0.0239 [-0.0504, +0.0235]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
