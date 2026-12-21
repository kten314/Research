# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.230 | 0.651 | 0.274 | 0.773 | 0.42 | 188/273 | 49.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs38): Brier 0.0620, ECE 0.0751, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.02 | 0.00 |
| 0.1-0.2 | 10 | 0.16 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 59 | 0.35 | 0.02 |
| 0.4-0.5 | 23 | 0.44 | 0.13 |
| 0.5-0.6 | 59 | 0.53 | 0.32 |
| 0.6-0.7 | 64 | 0.66 | 0.36 |
| 0.7-0.8 | 21 | 0.75 | 0.33 |
| 0.8-0.9 | 21 | 0.83 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0131 [-0.0152, +0.0349]
- lineament_between_candidate_and_nearest_well: -0.0395 [-0.0549, +0.0184]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ccs38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0177 [-0.0135, +0.0468]
- lineament_between_candidate_and_nearest_well: -0.0413 [-0.0549, +0.0118]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
