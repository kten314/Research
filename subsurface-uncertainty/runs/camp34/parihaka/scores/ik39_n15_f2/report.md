# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.154 | 0.437 | 0.122 | 0.810 | 0.38 | 132/273 | 28.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik39): Brier 0.0572, ECE 0.0635, reservoir fraction 0.035.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 100 | 0.02 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.35 | 0.18 |
| 0.4-0.5 | 15 | 0.44 | 0.67 |
| 0.5-0.6 | 38 | 0.54 | 0.50 |
| 0.6-0.7 | 54 | 0.66 | 0.48 |
| 0.7-0.8 | 9 | 0.75 | 0.22 |
| 0.8-0.9 | 10 | 0.84 | 0.40 |
| 0.9-1.0 | 6 | 0.95 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0273 [-0.0271, +0.0880]
- lineament_between_candidate_and_nearest_well: -0.0637 [-0.0741, -0.0038] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ik39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0319 [-0.0255, +0.1025]
- lineament_between_candidate_and_nearest_well: -0.0654 [-0.0744, -0.0020] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
