# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.097 | 0.360 | 0.064 | 0.930 | 0.80 | 76/302 | 20.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs37): Brier 0.0475, ECE 0.0476, reservoir fraction 0.036.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 181 | 0.01 | 0.03 |
| 0.1-0.2 | 23 | 0.15 | 0.30 |
| 0.2-0.3 | 10 | 0.25 | 0.20 |
| 0.3-0.4 | 12 | 0.34 | 0.75 |
| 0.4-0.5 | 8 | 0.44 | 0.75 |
| 0.5-0.6 | 15 | 0.53 | 0.53 |
| 0.6-0.7 | 13 | 0.63 | 0.85 |
| 0.7-0.8 | 10 | 0.75 | 0.80 |
| 0.8-0.9 | 20 | 0.84 | 0.80 |
| 0.9-1.0 | 10 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0142 [-0.1033, +0.0429]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0374, +0.0233]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ccs37 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0007 [-0.0920, +0.0661]
- lineament_between_candidate_and_nearest_well: +0.0520 [-0.0004, +0.0647]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
