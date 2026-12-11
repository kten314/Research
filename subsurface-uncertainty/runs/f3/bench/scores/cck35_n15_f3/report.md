# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.248 | 0.726 | 0.298 | 0.810 | 0.77 | 255/330 | 65.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (cck35): Brier 0.0904, ECE 0.0833, reservoir fraction 0.101.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 6 | 0.06 | 0.00 |
| 0.1-0.2 | 20 | 0.15 | 0.05 |
| 0.2-0.3 | 16 | 0.25 | 0.06 |
| 0.3-0.4 | 33 | 0.34 | 0.00 |
| 0.4-0.5 | 27 | 0.44 | 0.22 |
| 0.5-0.6 | 55 | 0.53 | 0.18 |
| 0.6-0.7 | 65 | 0.66 | 0.23 |
| 0.7-0.8 | 30 | 0.75 | 0.43 |
| 0.8-0.9 | 41 | 0.85 | 0.46 |
| 0.9-1.0 | 37 | 0.97 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0577 [+0.0052, +0.1373] *
- lineament_between_candidate_and_nearest_well: -0.0397 [-0.0539, +0.0314]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**cck35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1032 [-0.0134, +0.2536]
- lineament_between_candidate_and_nearest_well: -0.0478 [-0.1236, +0.0411]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
