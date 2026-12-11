# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.085 | 0.296 | 0.095 | 0.958 | 0.82 | 104/273 | 14.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (rk35): Brier 0.0597, ECE 0.0645, reservoir fraction 0.035.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 143 | 0.00 | 0.00 |
| 0.1-0.2 | 5 | 0.19 | 0.00 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 16 | 0.34 | 0.00 |
| 0.4-0.5 | 24 | 0.44 | 0.21 |
| 0.5-0.6 | 34 | 0.51 | 0.74 |
| 0.6-0.7 | 26 | 0.63 | 0.73 |
| 0.7-0.8 | 6 | 0.75 | 0.83 |
| 0.8-0.9 | 6 | 0.82 | 1.00 |
| 0.9-1.0 | 8 | 1.00 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0476 [-0.0051, +0.0896]
- lineament_between_candidate_and_nearest_well: -0.0225 [-0.0384, +0.0217]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**rk35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0124 [-0.0074, +0.0808]
- lineament_between_candidate_and_nearest_well: -0.0014 [-0.0136, +0.0337]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
