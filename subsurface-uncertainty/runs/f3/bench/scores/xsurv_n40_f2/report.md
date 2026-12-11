# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.276 | 0.759 | 0.344 | 0.781 | 0.57 | 295/348 | 84.8 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (xsurv): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.05 | 0.00 |
| 0.1-0.2 | 3 | 0.16 | 0.00 |
| 0.2-0.3 | 25 | 0.26 | 0.00 |
| 0.3-0.4 | 21 | 0.36 | 0.10 |
| 0.4-0.5 | 52 | 0.45 | 0.06 |
| 0.5-0.6 | 61 | 0.56 | 0.16 |
| 0.6-0.7 | 56 | 0.64 | 0.29 |
| 0.7-0.8 | 81 | 0.75 | 0.32 |
| 0.8-0.9 | 35 | 0.84 | 0.69 |
| 0.9-1.0 | 10 | 0.94 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0503 [-0.0068, +0.0797]
- lineament_between_candidate_and_nearest_well: +0.0282 [-0.0002, +0.0513]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**xsurv minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1165 [+0.0011, +0.1734] *
- lineament_between_candidate_and_nearest_well: +0.0864 [-0.0199, +0.1566]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
