# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.110 | 0.794 | 0.111 | 0.921 | 0.69 | 68/273 | 16.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (rk35): Brier 0.0522, ECE 0.0544, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 182 | 0.00 | 0.02 |
| 0.1-0.2 | 10 | 0.15 | 0.50 |
| 0.2-0.3 | 6 | 0.25 | 0.50 |
| 0.3-0.4 | 7 | 0.34 | 0.57 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 12 | 0.52 | 1.00 |
| 0.6-0.7 | 8 | 0.64 | 0.62 |
| 0.7-0.8 | 3 | 0.75 | 0.33 |
| 0.8-0.9 | 4 | 0.88 | 0.75 |
| 0.9-1.0 | 38 | 1.00 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0384 [+0.0000, +0.0962]
- lineament_between_candidate_and_nearest_well: +0.0133 [-0.0319, +0.0515]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**rk35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0290 [-0.0101, +0.0804]
- lineament_between_candidate_and_nearest_well: +0.0121 [-0.0294, +0.0470]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
