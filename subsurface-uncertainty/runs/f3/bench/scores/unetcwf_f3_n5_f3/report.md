# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.076 | 0.247 | 0.067 | 0.961 | 0.88 | 107/330 | 16.0 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (unetcwf_f3): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 164 | 0.02 | 0.00 |
| 0.1-0.2 | 28 | 0.13 | 0.00 |
| 0.2-0.3 | 9 | 0.26 | 0.22 |
| 0.3-0.4 | 22 | 0.36 | 0.45 |
| 0.4-0.5 | 12 | 0.46 | 0.58 |
| 0.5-0.6 | 20 | 0.56 | 0.65 |
| 0.6-0.7 | 20 | 0.66 | 0.75 |
| 0.7-0.8 | 29 | 0.75 | 0.90 |
| 0.8-0.9 | 23 | 0.83 | 0.91 |
| 0.9-1.0 | 3 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0372 [-0.0809, +0.0092]
- lineament_between_candidate_and_nearest_well: -0.0028 [-0.0365, +0.0297]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**unetcwf_f3 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1256 [+0.0030, +0.1538] *
- lineament_between_candidate_and_nearest_well: +0.0114 [-0.0347, +0.0799]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
