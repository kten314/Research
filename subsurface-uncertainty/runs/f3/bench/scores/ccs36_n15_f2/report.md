# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.108 | 0.338 | 0.182 | 0.966 | 0.96 | 151/348 | 31.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs36): Brier 0.0312, ECE 0.0354, reservoir fraction 0.056.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 69 | 0.03 | 0.00 |
| 0.1-0.2 | 65 | 0.16 | 0.02 |
| 0.2-0.3 | 26 | 0.25 | 0.08 |
| 0.3-0.4 | 37 | 0.34 | 0.08 |
| 0.4-0.5 | 16 | 0.44 | 0.00 |
| 0.5-0.6 | 21 | 0.52 | 0.05 |
| 0.6-0.7 | 14 | 0.66 | 0.00 |
| 0.7-0.8 | 13 | 0.75 | 0.00 |
| 0.8-0.9 | 17 | 0.86 | 0.82 |
| 0.9-1.0 | 70 | 0.97 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0748 [+0.0085, +0.1165] *
- lineament_between_candidate_and_nearest_well: +0.0155 [-0.0029, +0.0267]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**ccs36 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0596 [-0.0088, +0.1193]
- lineament_between_candidate_and_nearest_well: +0.0367 [-0.0005, +0.0533]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
