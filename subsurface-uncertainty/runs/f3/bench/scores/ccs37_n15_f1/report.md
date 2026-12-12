# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.131 | 0.636 | 0.164 | 0.929 | 0.79 | 143/334 | 27.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs37): Brier 0.0457, ECE 0.0419, reservoir fraction 0.058.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 98 | 0.04 | 0.01 |
| 0.1-0.2 | 60 | 0.14 | 0.02 |
| 0.2-0.3 | 12 | 0.25 | 0.08 |
| 0.3-0.4 | 21 | 0.34 | 0.10 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 18 | 0.52 | 0.22 |
| 0.6-0.7 | 7 | 0.68 | 0.29 |
| 0.7-0.8 | 11 | 0.75 | 0.27 |
| 0.8-0.9 | 28 | 0.84 | 0.54 |
| 0.9-1.0 | 71 | 0.99 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0194 [-0.1204, +0.0291]
- lineament_between_candidate_and_nearest_well: +0.0163 [-0.0026, +0.0371]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ccs37 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0227 [-0.1104, +0.0123]
- lineament_between_candidate_and_nearest_well: +0.0127 [-0.0058, +0.0280]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
