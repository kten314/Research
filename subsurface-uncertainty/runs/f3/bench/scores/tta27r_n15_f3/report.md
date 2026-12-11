# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27r | 0.096 | 0.346 | 0.214 | 0.991 | 1.00 | 153/330 | 22.4 | tta27r: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27r): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27r):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.08 | 0.00 |
| 0.1-0.2 | 69 | 0.15 | 0.00 |
| 0.2-0.3 | 55 | 0.25 | 0.00 |
| 0.3-0.4 | 44 | 0.35 | 0.00 |
| 0.4-0.5 | 31 | 0.44 | 0.00 |
| 0.5-0.6 | 21 | 0.54 | 0.33 |
| 0.6-0.7 | 26 | 0.65 | 0.69 |
| 0.7-0.8 | 32 | 0.74 | 0.91 |
| 0.8-0.9 | 37 | 0.84 | 1.00 |
| 0.9-1.0 | 6 | 0.91 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27r** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [-0.0114, +0.0380]
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0214, +0.0155]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**tta27r minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0584 [-0.0142, +0.1584]
- lineament_between_candidate_and_nearest_well: -0.0209 [-0.0720, +0.0247]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
