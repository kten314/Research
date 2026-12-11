# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.127 | 0.405 | 0.079 | 0.849 | 0.62 | 78/290 | 24.2 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.184 | 0.554 | 0.022 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.165 | 0.509 | 0.120 | 0.809 | 0.71 | 10/290 | 37.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (xsurv): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 68 | 0.05 | 0.03 |
| 0.1-0.2 | 38 | 0.14 | 0.11 |
| 0.2-0.3 | 77 | 0.25 | 0.10 |
| 0.3-0.4 | 29 | 0.35 | 0.24 |
| 0.4-0.5 | 36 | 0.46 | 0.47 |
| 0.5-0.6 | 17 | 0.56 | 0.59 |
| 0.6-0.7 | 11 | 0.63 | 0.73 |
| 0.7-0.8 | 9 | 0.74 | 1.00 |
| 0.8-0.9 | 5 | 0.85 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0020 [-0.0543, +0.0545]
- lineament_between_candidate_and_nearest_well: -0.0604 [-0.1114, -0.0207] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0115, +0.0696]
- lineament_between_candidate_and_nearest_well: -0.0438 [-0.1044, +0.0101]

**xsurv minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0188 [-0.0469, +0.0058]
- lineament_between_candidate_and_nearest_well: -0.0166 [-0.0653, -0.0001] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
