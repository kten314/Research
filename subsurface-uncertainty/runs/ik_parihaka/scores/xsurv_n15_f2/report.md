# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.231 | 0.683 | 0.229 | 0.725 | 0.47 | 158/273 | 45.4 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.193 | 0.576 | 0.088 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.190 | 0.570 | 0.089 | 0.733 | 0.47 | 2/273 | 40.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (xsurv): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 17 | 0.05 | 0.06 |
| 0.1-0.2 | 27 | 0.14 | 0.07 |
| 0.2-0.3 | 48 | 0.25 | 0.10 |
| 0.3-0.4 | 23 | 0.35 | 0.04 |
| 0.4-0.5 | 46 | 0.45 | 0.33 |
| 0.5-0.6 | 19 | 0.56 | 0.21 |
| 0.6-0.7 | 23 | 0.64 | 0.35 |
| 0.7-0.8 | 29 | 0.76 | 0.41 |
| 0.8-0.9 | 25 | 0.85 | 0.48 |
| 0.9-1.0 | 16 | 0.94 | 0.44 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0457 [-0.0366, +0.0926]
- lineament_between_candidate_and_nearest_well: -0.0229 [-0.0386, +0.0317]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0352 [-0.0167, +0.0842]
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0347, +0.0007]

**xsurv minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0105 [-0.0248, +0.0741]
- lineament_between_candidate_and_nearest_well: -0.0018 [-0.0177, +0.0325]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
