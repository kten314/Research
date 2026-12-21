# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.120 | 0.346 | 0.071 | 0.891 | 0.58 | 86/302 | 31.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik40): Brier 0.0483, ECE 0.0516, reservoir fraction 0.036.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 143 | 0.02 | 0.00 |
| 0.1-0.2 | 23 | 0.15 | 0.17 |
| 0.2-0.3 | 22 | 0.25 | 0.27 |
| 0.3-0.4 | 28 | 0.35 | 0.71 |
| 0.4-0.5 | 17 | 0.44 | 0.53 |
| 0.5-0.6 | 31 | 0.53 | 0.42 |
| 0.6-0.7 | 14 | 0.66 | 0.79 |
| 0.7-0.8 | 14 | 0.75 | 0.71 |
| 0.8-0.9 | 7 | 0.83 | 0.86 |
| 0.9-1.0 | 3 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0328 [-0.0893, +0.1016]
- lineament_between_candidate_and_nearest_well: +0.0024 [-0.0177, +0.0272]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ik40 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0556 [-0.1167, +0.0825]
- lineament_between_candidate_and_nearest_well: +0.0067 [-0.0164, +0.0329]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
