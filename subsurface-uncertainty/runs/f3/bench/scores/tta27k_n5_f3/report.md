# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.103 | 0.348 | 0.198 | 0.986 | 0.98 | 172/330 | 30.0 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (tta27k): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 56 | 0.06 | 0.00 |
| 0.1-0.2 | 17 | 0.16 | 0.00 |
| 0.2-0.3 | 36 | 0.25 | 0.00 |
| 0.3-0.4 | 48 | 0.35 | 0.00 |
| 0.4-0.5 | 48 | 0.45 | 0.04 |
| 0.5-0.6 | 24 | 0.53 | 0.25 |
| 0.6-0.7 | 17 | 0.64 | 0.65 |
| 0.7-0.8 | 22 | 0.75 | 0.73 |
| 0.8-0.9 | 27 | 0.85 | 1.00 |
| 0.9-1.0 | 35 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0253 [-0.0793, +0.0669]
- lineament_between_candidate_and_nearest_well: -0.0240 [-0.0752, +0.0077]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**tta27k minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1881 [+0.0324, +0.2382] *
- lineament_between_candidate_and_nearest_well: -0.0098 [-0.0654, +0.0768]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
