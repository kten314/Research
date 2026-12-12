# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.170 | 0.497 | 0.243 | 0.908 | 0.97 | 204/330 | 51.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs37): Brier 0.0668, ECE 0.0551, reservoir fraction 0.101.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 19 | 0.04 | 0.11 |
| 0.1-0.2 | 51 | 0.15 | 0.04 |
| 0.2-0.3 | 26 | 0.25 | 0.08 |
| 0.3-0.4 | 30 | 0.34 | 0.10 |
| 0.4-0.5 | 16 | 0.44 | 0.00 |
| 0.5-0.6 | 50 | 0.53 | 0.08 |
| 0.6-0.7 | 41 | 0.65 | 0.05 |
| 0.7-0.8 | 9 | 0.75 | 0.22 |
| 0.8-0.9 | 25 | 0.86 | 0.76 |
| 0.9-1.0 | 63 | 0.97 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0596 [-0.0464, +0.1506]
- lineament_between_candidate_and_nearest_well: -0.0106 [-0.0229, +0.0077]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**ccs37 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0563 [-0.0542, +0.1702]
- lineament_between_candidate_and_nearest_well: -0.0119 [-0.0260, +0.0080]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
