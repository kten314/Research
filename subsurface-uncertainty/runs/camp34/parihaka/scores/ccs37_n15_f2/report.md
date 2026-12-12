# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.123 | 0.367 | 0.081 | 0.871 | 0.60 | 99/273 | 26.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs37): Brier 0.0563, ECE 0.0635, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.03 | 0.00 |
| 0.1-0.2 | 32 | 0.16 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.00 |
| 0.3-0.4 | 29 | 0.35 | 0.48 |
| 0.4-0.5 | 13 | 0.44 | 0.62 |
| 0.5-0.6 | 57 | 0.53 | 0.46 |
| 0.6-0.7 | 27 | 0.65 | 0.63 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0311 [-0.0139, +0.0918]
- lineament_between_candidate_and_nearest_well: -0.0354 [-0.0453, +0.0021]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ccs37 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0356 [-0.0167, +0.1065]
- lineament_between_candidate_and_nearest_well: -0.0371 [-0.0551, +0.0047]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
