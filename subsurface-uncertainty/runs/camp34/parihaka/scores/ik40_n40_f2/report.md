# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.095 | 0.375 | 0.059 | 0.927 | 0.75 | 68/273 | 16.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik40): Brier 0.0481, ECE 0.0511, reservoir fraction 0.035.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 164 | 0.01 | 0.01 |
| 0.1-0.2 | 25 | 0.14 | 0.24 |
| 0.2-0.3 | 8 | 0.25 | 0.50 |
| 0.3-0.4 | 8 | 0.32 | 0.50 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.8-0.9 | 34 | 0.85 | 0.79 |
| 0.9-1.0 | 33 | 0.95 | 0.73 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0501 [-0.0016, +0.1117]
- lineament_between_candidate_and_nearest_well: +0.0059 [-0.0348, +0.0383]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**ik40 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0406 [-0.0117, +0.0982]
- lineament_between_candidate_and_nearest_well: +0.0047 [-0.0323, +0.0338]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
