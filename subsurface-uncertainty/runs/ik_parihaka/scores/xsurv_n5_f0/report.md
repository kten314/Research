# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.186 | 0.552 | 0.261 | 0.863 | 0.64 | 155/266 | 42.8 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (xsurv): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 9 | 0.06 | 0.00 |
| 0.1-0.2 | 21 | 0.15 | 0.05 |
| 0.2-0.3 | 44 | 0.25 | 0.05 |
| 0.3-0.4 | 37 | 0.35 | 0.03 |
| 0.4-0.5 | 46 | 0.45 | 0.09 |
| 0.5-0.6 | 28 | 0.55 | 0.25 |
| 0.6-0.7 | 22 | 0.65 | 0.32 |
| 0.7-0.8 | 25 | 0.75 | 0.36 |
| 0.8-0.9 | 16 | 0.85 | 0.69 |
| 0.9-1.0 | 18 | 0.94 | 0.89 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0367 [-0.0704, +0.0956]
- lineament_between_candidate_and_nearest_well: -0.0117 [-0.0223, +0.0427]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**xsurv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1303 [-0.0716, +0.2867]
- lineament_between_candidate_and_nearest_well: +0.0702 [-0.0172, +0.0977]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
