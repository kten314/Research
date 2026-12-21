# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.182 | 0.547 | 0.175 | 0.758 | 0.66 | 157/334 | 53.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik38): Brier 0.0531, ECE 0.0651, reservoir fraction 0.058.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.06 | 0.00 |
| 0.1-0.2 | 25 | 0.18 | 0.12 |
| 0.2-0.3 | 50 | 0.25 | 0.08 |
| 0.3-0.4 | 100 | 0.35 | 0.18 |
| 0.4-0.5 | 45 | 0.44 | 0.16 |
| 0.5-0.6 | 50 | 0.53 | 0.26 |
| 0.6-0.7 | 41 | 0.65 | 0.63 |
| 0.7-0.8 | 9 | 0.75 | 0.44 |
| 0.8-0.9 | 11 | 0.84 | 1.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0199 [-0.0220, +0.0531]
- lineament_between_candidate_and_nearest_well: -0.0063 [-0.0277, +0.0277]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**ik38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [-0.0257, +0.0583]
- lineament_between_candidate_and_nearest_well: -0.0047 [-0.0252, +0.0217]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
