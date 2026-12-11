# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.111 | 0.376 | 0.198 | 0.939 | 0.94 | 136/348 | 29.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapmlv): Brier 0.0314, ECE 0.0279, reservoir fraction 0.056.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 1 | 0.06 | 0.00 |
| 0.1-0.2 | 51 | 0.16 | 0.00 |
| 0.2-0.3 | 70 | 0.25 | 0.04 |
| 0.3-0.4 | 90 | 0.35 | 0.08 |
| 0.4-0.5 | 41 | 0.44 | 0.07 |
| 0.5-0.6 | 20 | 0.52 | 0.35 |
| 0.6-0.7 | 19 | 0.66 | 0.68 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 12 | 0.85 | 0.92 |
| 0.9-1.0 | 39 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0016 [-0.0617, +0.0362]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0247, +0.0182]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**ik_mapmlv minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0679 [-0.0408, +0.1057]
- lineament_between_candidate_and_nearest_well: +0.0508 [-0.0076, +0.0949]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
