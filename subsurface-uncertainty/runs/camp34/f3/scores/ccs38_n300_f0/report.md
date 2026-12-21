# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.092 | 0.578 | 0.096 | 0.871 | 0.82 | 81/338 | 22.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs38): Brier 0.0228, ECE 0.0213, reservoir fraction 0.037.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 199 | 0.01 | 0.08 |
| 0.1-0.2 | 31 | 0.15 | 0.16 |
| 0.2-0.3 | 16 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.34 | 0.00 |
| 0.4-0.5 | 10 | 0.44 | 0.10 |
| 0.5-0.6 | 6 | 0.52 | 0.17 |
| 0.6-0.7 | 7 | 0.64 | 0.43 |
| 0.7-0.8 | 5 | 0.75 | 0.20 |
| 0.8-0.9 | 15 | 0.86 | 0.87 |
| 0.9-1.0 | 38 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0023 [-0.0481, +0.0419]
- lineament_between_candidate_and_nearest_well: +0.0194 [-0.0246, +0.0595]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**ccs38 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0384 [-0.0759, -0.0061] *
- lineament_between_candidate_and_nearest_well: +0.0198 [-0.0217, +0.0604]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
