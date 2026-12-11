# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.302 | 0.834 | 0.314 | 0.640 | 0.39 | 285/330 | 81.2 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.222 | 0.648 | 0.119 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.628 | 0.112 | 0.825 | 0.61 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (xsurv): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 1 | 0.08 | 0.00 |
| 0.1-0.2 | 3 | 0.16 | 0.00 |
| 0.2-0.3 | 13 | 0.25 | 0.23 |
| 0.3-0.4 | 28 | 0.35 | 0.11 |
| 0.4-0.5 | 49 | 0.46 | 0.20 |
| 0.5-0.6 | 59 | 0.56 | 0.29 |
| 0.6-0.7 | 59 | 0.64 | 0.22 |
| 0.7-0.8 | 72 | 0.74 | 0.40 |
| 0.8-0.9 | 32 | 0.85 | 0.41 |
| 0.9-1.0 | 14 | 0.95 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0520 [-0.0211, +0.0867]
- lineament_between_candidate_and_nearest_well: +0.0121 [-0.0151, +0.0683]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1562, +0.1485]
- lineament_between_candidate_and_nearest_well: -0.0569 [-0.1478, +0.0450]

**xsurv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0993 [-0.1760, +0.2429]
- lineament_between_candidate_and_nearest_well: +0.0691 [-0.0519, +0.1894]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
