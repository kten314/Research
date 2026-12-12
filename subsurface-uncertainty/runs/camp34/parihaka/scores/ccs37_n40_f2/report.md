# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.106 | 0.389 | 0.091 | 0.904 | 0.80 | 77/273 | 18.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs37): Brier 0.0510, ECE 0.0588, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 71 | 0.04 | 0.01 |
| 0.1-0.2 | 66 | 0.15 | 0.05 |
| 0.2-0.3 | 20 | 0.25 | 0.05 |
| 0.3-0.4 | 39 | 0.33 | 0.23 |
| 0.4-0.5 | 9 | 0.44 | 0.22 |
| 0.5-0.6 | 15 | 0.54 | 0.60 |
| 0.6-0.7 | 34 | 0.66 | 0.79 |
| 0.7-0.8 | 10 | 0.75 | 0.80 |
| 0.8-0.9 | 9 | 0.83 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0286 [-0.0086, +0.0691]
- lineament_between_candidate_and_nearest_well: +0.0063 [-0.0265, +0.0305]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**ccs37 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [-0.0187, +0.0533]
- lineament_between_candidate_and_nearest_well: +0.0052 [-0.0240, +0.0260]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
