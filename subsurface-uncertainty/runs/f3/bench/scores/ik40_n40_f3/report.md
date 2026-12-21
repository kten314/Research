# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.168 | 0.704 | 0.189 | 0.881 | 0.89 | 161/330 | 37.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik40): Brier 0.0699, ECE 0.0588, reservoir fraction 0.101.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 72 | 0.03 | 0.04 |
| 0.1-0.2 | 42 | 0.15 | 0.12 |
| 0.2-0.3 | 24 | 0.25 | 0.12 |
| 0.3-0.4 | 31 | 0.34 | 0.03 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 23 | 0.52 | 0.09 |
| 0.6-0.7 | 14 | 0.65 | 0.07 |
| 0.7-0.8 | 7 | 0.75 | 0.00 |
| 0.8-0.9 | 33 | 0.86 | 0.61 |
| 0.9-1.0 | 76 | 0.97 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0071 [-0.0401, +0.0537]
- lineament_between_candidate_and_nearest_well: -0.0513 [-0.1484, +0.0148]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**ik40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0544 [-0.1666, +0.2099]
- lineament_between_candidate_and_nearest_well: +0.0057 [-0.1493, +0.1626]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
