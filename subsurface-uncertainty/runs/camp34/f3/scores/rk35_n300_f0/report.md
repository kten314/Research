# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.100 | 0.692 | 0.125 | 0.892 | 0.82 | 84/338 | 23.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (rk35): Brier 0.0271, ECE 0.0325, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 224 | 0.01 | 0.09 |
| 0.1-0.2 | 28 | 0.16 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 1 | 0.38 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 12 | 0.55 | 0.00 |
| 0.6-0.7 | 7 | 0.64 | 0.00 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 60 | 1.00 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0114 [-0.0340, +0.0599]
- lineament_between_candidate_and_nearest_well: +0.0171 [-0.0232, +0.0546]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**rk35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0293 [-0.0658, +0.0107]
- lineament_between_candidate_and_nearest_well: +0.0174 [-0.0203, +0.0554]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
