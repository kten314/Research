# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.132 | 0.397 | 0.113 | 0.885 | 0.63 | 133/302 | 27.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik38): Brier 0.0557, ECE 0.0632, reservoir fraction 0.036.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 85 | 0.04 | 0.00 |
| 0.1-0.2 | 59 | 0.14 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.33 |
| 0.3-0.4 | 19 | 0.35 | 0.26 |
| 0.4-0.5 | 12 | 0.44 | 0.50 |
| 0.5-0.6 | 29 | 0.53 | 0.41 |
| 0.6-0.7 | 29 | 0.65 | 0.59 |
| 0.7-0.8 | 19 | 0.75 | 0.47 |
| 0.8-0.9 | 27 | 0.83 | 0.52 |
| 0.9-1.0 | 17 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0373 [-0.0834, +0.1281]
- lineament_between_candidate_and_nearest_well: -0.0067 [-0.0174, +0.0060]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ik38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0601 [-0.1120, +0.1004]
- lineament_between_candidate_and_nearest_well: -0.0025 [-0.0160, +0.0118]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
