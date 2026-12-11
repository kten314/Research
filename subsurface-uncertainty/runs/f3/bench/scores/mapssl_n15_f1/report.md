# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.160 | 1.447 | 0.143 | 0.820 | 0.72 | 92/334 | 32.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapssl): Brier 0.0481, ECE 0.0429, reservoir fraction 0.058.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 205 | 0.00 | 0.09 |
| 0.1-0.2 | 22 | 0.15 | 0.27 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 11 | 0.35 | 0.45 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.54 | 0.40 |
| 0.6-0.7 | 8 | 0.69 | 0.50 |
| 0.7-0.8 | 3 | 0.75 | 0.33 |
| 0.8-0.9 | 10 | 0.86 | 0.40 |
| 0.9-1.0 | 65 | 0.99 | 0.71 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0098 [-0.1461, +0.0888]
- lineament_between_candidate_and_nearest_well: +0.0258 [+0.0094, +0.0367] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ik_mapssl minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0131 [-0.1324, +0.0720]
- lineament_between_candidate_and_nearest_well: +0.0222 [-0.0009, +0.0325]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
