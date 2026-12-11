# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.088 | 1.161 | 0.090 | 0.917 | 0.72 | 99/302 | 11.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapblk): Brier 0.0643, ECE 0.0655, reservoir fraction 0.036.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 202 | 0.00 | 0.02 |
| 0.3-0.4 | 1 | 0.31 | 0.00 |
| 0.5-0.6 | 4 | 0.52 | 0.50 |
| 0.6-0.7 | 3 | 0.65 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.88 | 1.00 |
| 0.9-1.0 | 86 | 1.00 | 0.77 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0002 [-0.0612, +0.1302]
- lineament_between_candidate_and_nearest_well: -0.0156 [-0.0539, +0.0227]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**ik_mapblk minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0242 [-0.0895, +0.0928]
- lineament_between_candidate_and_nearest_well: -0.0121 [-0.0434, +0.0186]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
