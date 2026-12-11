# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.204 | 0.595 | 0.161 | 0.728 | 0.45 | 129/273 | 43.8 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.311 | 0.817 | 0.355 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.310 | 0.815 | 0.355 | 0.895 | 0.65 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (xsurv): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 49 | 0.05 | 0.02 |
| 0.1-0.2 | 29 | 0.14 | 0.17 |
| 0.2-0.3 | 40 | 0.24 | 0.15 |
| 0.3-0.4 | 26 | 0.35 | 0.27 |
| 0.4-0.5 | 32 | 0.45 | 0.25 |
| 0.5-0.6 | 18 | 0.56 | 0.28 |
| 0.6-0.7 | 21 | 0.65 | 0.48 |
| 0.7-0.8 | 34 | 0.74 | 0.41 |
| 0.8-0.9 | 18 | 0.84 | 0.50 |
| 0.9-1.0 | 6 | 0.92 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.1317, +0.1423]
- lineament_between_candidate_and_nearest_well: -0.0492 [-0.0718, +0.0111]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0359 [-0.0060, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0111 [-0.0026, +0.0356]

**xsurv minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0452 [-0.1820, +0.1442]
- lineament_between_candidate_and_nearest_well: -0.0603 [-0.0925, +0.0114]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
