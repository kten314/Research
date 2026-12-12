# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.188 | 0.653 | 0.151 | 0.802 | 0.62 | 4/302 | 48.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs37): Brier 0.0508, ECE 0.0621, reservoir fraction 0.036.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 138 | 0.04 | 0.09 |
| 0.1-0.2 | 115 | 0.15 | 0.29 |
| 0.2-0.3 | 27 | 0.25 | 0.74 |
| 0.3-0.4 | 18 | 0.32 | 0.83 |
| 0.4-0.5 | 3 | 0.44 | 0.67 |
| 0.5-0.6 | 1 | 0.56 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0298 [-0.1419, +0.0710]
- lineament_between_candidate_and_nearest_well: +0.0032 [-0.0313, +0.0982]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**ccs37 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0084 [-0.0421, +0.0602]
- lineament_between_candidate_and_nearest_well: -0.0126 [-0.0504, +0.0044]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
