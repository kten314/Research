# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.269 | 0.714 | 0.282 | 0.583 | 0.55 | 242/330 | 76.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_maprecal): Brier 0.0866, ECE 0.0824, reservoir fraction 0.101.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 22 | 0.00 | 0.00 |
| 0.1-0.2 | 14 | 0.18 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 46 | 0.35 | 0.39 |
| 0.4-0.5 | 41 | 0.44 | 0.59 |
| 0.5-0.6 | 50 | 0.54 | 0.28 |
| 0.6-0.7 | 108 | 0.67 | 0.10 |
| 0.7-0.8 | 13 | 0.75 | 0.31 |
| 0.8-0.9 | 15 | 0.82 | 0.73 |
| 0.9-1.0 | 15 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1126 [+0.0669, +0.1497] *
- lineament_between_candidate_and_nearest_well: -0.0255 [-0.0452, +0.0026]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ik_maprecal minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1581 [+0.0374, +0.2660] *
- lineament_between_candidate_and_nearest_well: -0.0335 [-0.1051, +0.0239]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
