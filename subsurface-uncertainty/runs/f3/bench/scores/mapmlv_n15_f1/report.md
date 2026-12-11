# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.174 | 1.264 | 0.208 | 0.873 | 0.63 | 136/334 | 28.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapmlv): Brier 0.0534, ECE 0.0474, reservoir fraction 0.058.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 21 | 0.05 | 0.00 |
| 0.1-0.2 | 55 | 0.17 | 0.00 |
| 0.2-0.3 | 45 | 0.25 | 0.00 |
| 0.3-0.4 | 77 | 0.34 | 0.12 |
| 0.4-0.5 | 11 | 0.44 | 0.45 |
| 0.5-0.6 | 14 | 0.52 | 0.36 |
| 0.6-0.7 | 29 | 0.65 | 0.59 |
| 0.7-0.8 | 11 | 0.75 | 0.55 |
| 0.8-0.9 | 12 | 0.84 | 0.75 |
| 0.9-1.0 | 59 | 1.00 | 0.61 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0184 [-0.0623, +0.0559]
- lineament_between_candidate_and_nearest_well: -0.0011 [-0.0333, +0.0377]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**ik_mapmlv minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0151 [-0.0543, +0.0391]
- lineament_between_candidate_and_nearest_well: -0.0047 [-0.0385, +0.0208]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
