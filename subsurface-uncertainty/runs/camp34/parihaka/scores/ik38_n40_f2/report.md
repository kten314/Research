# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.104 | 0.808 | 0.120 | 0.931 | 0.80 | 91/273 | 15.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik38): Brier 0.0539, ECE 0.0590, reservoir fraction 0.035.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 116 | 0.01 | 0.01 |
| 0.1-0.2 | 25 | 0.15 | 0.08 |
| 0.2-0.3 | 17 | 0.25 | 0.00 |
| 0.3-0.4 | 24 | 0.33 | 0.12 |
| 0.4-0.5 | 9 | 0.44 | 0.11 |
| 0.5-0.6 | 9 | 0.53 | 0.44 |
| 0.6-0.7 | 5 | 0.62 | 1.00 |
| 0.8-0.9 | 2 | 0.88 | 0.00 |
| 0.9-1.0 | 66 | 0.99 | 0.77 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0379 [-0.0105, +0.1186]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0197, +0.0444]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**ik38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [-0.0206, +0.1111]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0173, +0.0399]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
