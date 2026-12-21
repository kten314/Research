# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.248 | 0.688 | 0.259 | 0.618 | 0.33 | 215/273 | 67.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik38): Brier 0.0611, ECE 0.0744, reservoir fraction 0.035.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 3 | 0.00 | 0.00 |
| 0.1-0.2 | 3 | 0.19 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 45 | 0.35 | 0.18 |
| 0.4-0.5 | 50 | 0.44 | 0.22 |
| 0.5-0.6 | 99 | 0.54 | 0.25 |
| 0.6-0.7 | 53 | 0.65 | 0.30 |
| 0.7-0.8 | 10 | 0.75 | 0.50 |
| 0.8-0.9 | 3 | 0.85 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0080 [-0.0108, +0.0186]
- lineament_between_candidate_and_nearest_well: -0.0158 [-0.0229, +0.0149]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ik38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0126 [-0.0087, +0.0237]
- lineament_between_candidate_and_nearest_well: -0.0176 [-0.0275, +0.0083]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
