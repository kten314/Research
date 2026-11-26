# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.182 | 1.091 | 0.208 | 0.842 | 0.60 | 141/334 | 34.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapml): Brier 0.0557, ECE 0.0482, reservoir fraction 0.058.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 10 | 0.06 | 0.00 |
| 0.1-0.2 | 70 | 0.16 | 0.03 |
| 0.2-0.3 | 42 | 0.25 | 0.05 |
| 0.3-0.4 | 71 | 0.34 | 0.13 |
| 0.4-0.5 | 22 | 0.44 | 0.27 |
| 0.5-0.6 | 19 | 0.54 | 0.42 |
| 0.6-0.7 | 25 | 0.67 | 0.52 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 17 | 0.84 | 0.65 |
| 0.9-1.0 | 53 | 0.99 | 0.58 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0496 [+0.0073, +0.0663] *
- lineament_between_candidate_and_nearest_well: +0.0048 [-0.0239, +0.0619]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ik_mapml minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0420 [+0.0087, +0.0749] *
- lineament_between_candidate_and_nearest_well: -0.0091 [-0.0352, +0.0068]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
