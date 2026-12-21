# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.055 | 0.190 | 0.076 | 0.984 | 0.93 | 90/290 | 11.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.312 | 0.818 | 0.359 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.306 | 0.805 | 0.355 | 0.673 | 0.74 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik38): Brier 0.0454, ECE 0.0507, reservoir fraction 0.037.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.02 | 0.00 |
| 0.1-0.2 | 34 | 0.15 | 0.00 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 22 | 0.34 | 0.09 |
| 0.4-0.5 | 5 | 0.44 | 0.00 |
| 0.5-0.6 | 11 | 0.51 | 0.27 |
| 0.6-0.7 | 19 | 0.65 | 0.68 |
| 0.7-0.8 | 6 | 0.75 | 0.67 |
| 0.8-0.9 | 13 | 0.85 | 0.85 |
| 0.9-1.0 | 36 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0364, +0.0054]
- lineament_between_candidate_and_nearest_well: -0.0252 [-0.0537, +0.0057]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0474 [+0.0152, +0.0650] *
- lineament_between_candidate_and_nearest_well: +0.0172 [-0.0038, +0.0410]

**ik38 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0459 [-0.0723, -0.0119] *
- lineament_between_candidate_and_nearest_well: -0.0424 [-0.0588, +0.0013]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
