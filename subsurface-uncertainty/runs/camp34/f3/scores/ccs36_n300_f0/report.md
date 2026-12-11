# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.121 | 0.648 | 0.130 | 0.908 | 0.82 | 116/338 | 27.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs36): Brier 0.0348, ECE 0.0412, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 149 | 0.01 | 0.03 |
| 0.1-0.2 | 36 | 0.15 | 0.06 |
| 0.2-0.3 | 9 | 0.25 | 0.22 |
| 0.3-0.4 | 28 | 0.34 | 0.11 |
| 0.4-0.5 | 10 | 0.44 | 0.20 |
| 0.5-0.6 | 11 | 0.52 | 0.27 |
| 0.6-0.7 | 15 | 0.65 | 0.27 |
| 0.7-0.8 | 5 | 0.75 | 0.00 |
| 0.8-0.9 | 10 | 0.84 | 0.10 |
| 0.9-1.0 | 65 | 1.00 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0163 [-0.0732, +0.0745]
- lineament_between_candidate_and_nearest_well: +0.0092 [-0.0506, +0.0702]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**ccs36 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0244 [-0.0989, +0.0293]
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0477, +0.0710]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
