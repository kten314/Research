# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.175 | 0.621 | 0.185 | 0.891 | 0.85 | 168/334 | 39.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (cck35): Brier 0.0378, ECE 0.0393, reservoir fraction 0.058.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 108 | 0.02 | 0.01 |
| 0.1-0.2 | 28 | 0.15 | 0.04 |
| 0.2-0.3 | 15 | 0.25 | 0.13 |
| 0.3-0.4 | 15 | 0.33 | 0.20 |
| 0.4-0.5 | 13 | 0.44 | 0.31 |
| 0.5-0.6 | 20 | 0.54 | 0.50 |
| 0.6-0.7 | 26 | 0.66 | 0.19 |
| 0.7-0.8 | 16 | 0.75 | 0.06 |
| 0.8-0.9 | 25 | 0.83 | 0.08 |
| 0.9-1.0 | 68 | 0.99 | 0.85 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1040 [+0.0345, +0.1690] *
- lineament_between_candidate_and_nearest_well: +0.0037 [-0.0257, +0.0201]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**cck35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0829 [-0.0116, +0.2001]
- lineament_between_candidate_and_nearest_well: +0.0047 [-0.0388, +0.0140]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
