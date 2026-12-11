# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.095 | 0.331 | 0.172 | 0.952 | 0.94 | 120/348 | 23.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapmlv): Brier 0.0283, ECE 0.0238, reservoir fraction 0.056.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 15 | 0.05 | 0.00 |
| 0.1-0.2 | 80 | 0.16 | 0.00 |
| 0.2-0.3 | 58 | 0.25 | 0.05 |
| 0.3-0.4 | 75 | 0.35 | 0.11 |
| 0.4-0.5 | 27 | 0.44 | 0.04 |
| 0.5-0.6 | 18 | 0.52 | 0.39 |
| 0.6-0.7 | 10 | 0.66 | 0.60 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.84 | 0.89 |
| 0.9-1.0 | 43 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0188 [-0.0110, +0.0423]
- lineament_between_candidate_and_nearest_well: +0.0122 [-0.0117, +0.0333]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**ik_mapmlv minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0252 [-0.0755, +0.0776]
- lineament_between_candidate_and_nearest_well: +0.0123 [-0.0532, +0.0491]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
