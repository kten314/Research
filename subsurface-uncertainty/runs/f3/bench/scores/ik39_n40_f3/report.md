# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.167 | 0.636 | 0.189 | 0.880 | 0.88 | 161/330 | 38.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik39): Brier 0.0740, ECE 0.0612, reservoir fraction 0.101.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 66 | 0.03 | 0.05 |
| 0.1-0.2 | 47 | 0.15 | 0.13 |
| 0.2-0.3 | 20 | 0.25 | 0.10 |
| 0.3-0.4 | 36 | 0.34 | 0.06 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 23 | 0.52 | 0.04 |
| 0.6-0.7 | 17 | 0.65 | 0.06 |
| 0.7-0.8 | 7 | 0.75 | 0.14 |
| 0.8-0.9 | 35 | 0.86 | 0.63 |
| 0.9-1.0 | 71 | 0.97 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0025 [-0.0458, +0.0513]
- lineament_between_candidate_and_nearest_well: -0.0484 [-0.1460, +0.0174]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ik39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0499 [-0.1673, +0.2075]
- lineament_between_candidate_and_nearest_well: +0.0085 [-0.1459, +0.1645]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
