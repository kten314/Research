# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.135 | 0.821 | 0.156 | 0.945 | 0.80 | 141/302 | 23.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs38): Brier 0.0534, ECE 0.0521, reservoir fraction 0.036.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 142 | 0.00 | 0.00 |
| 0.1-0.2 | 10 | 0.14 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.35 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 12 | 0.54 | 0.17 |
| 0.6-0.7 | 7 | 0.68 | 0.14 |
| 0.7-0.8 | 9 | 0.75 | 0.44 |
| 0.8-0.9 | 26 | 0.84 | 0.31 |
| 0.9-1.0 | 85 | 0.99 | 0.79 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0138 [-0.0765, +0.1348]
- lineament_between_candidate_and_nearest_well: +0.0030 [-0.0434, +0.0411]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**ccs38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.1048, +0.0975]
- lineament_between_candidate_and_nearest_well: +0.0065 [-0.0330, +0.0467]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
