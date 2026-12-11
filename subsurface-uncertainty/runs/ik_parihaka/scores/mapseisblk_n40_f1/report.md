# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.093 | 0.951 | 0.083 | 0.901 | 0.79 | 82/290 | 15.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.190 | 0.569 | 0.084 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.548 | 0.113 | 0.898 | 0.67 | 7/290 | 37.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapseisblk): Brier 0.0493, ECE 0.0499, reservoir fraction 0.037.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 193 | 0.00 | 0.04 |
| 0.1-0.2 | 6 | 0.18 | 0.17 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.36 | 0.38 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 7 | 0.51 | 0.43 |
| 0.6-0.7 | 12 | 0.66 | 0.83 |
| 0.7-0.8 | 7 | 0.75 | 0.57 |
| 0.8-0.9 | 6 | 0.85 | 1.00 |
| 0.9-1.0 | 47 | 1.00 | 0.77 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0149 [-0.1278, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0427 [-0.1078, +0.0142]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0159 [-0.0264, +0.0567]
- lineament_between_candidate_and_nearest_well: -0.0661 [-0.1009, -0.0002] *

**ik_mapseisblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0010 [-0.1013, +0.0317]
- lineament_between_candidate_and_nearest_well: +0.0234 [-0.0878, +0.0922]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
