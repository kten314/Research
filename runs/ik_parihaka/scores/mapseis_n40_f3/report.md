# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.092 | 0.916 | 0.091 | 0.903 | 0.83 | 82/302 | 15.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapseis): Brier 0.0643, ECE 0.0662, reservoir fraction 0.036.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 213 | 0.00 | 0.05 |
| 0.2-0.3 | 4 | 0.25 | 0.75 |
| 0.3-0.4 | 3 | 0.33 | 0.67 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 14 | 0.51 | 0.86 |
| 0.6-0.7 | 5 | 0.64 | 0.80 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.84 | 0.85 |
| 0.9-1.0 | 45 | 1.00 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0203 [-0.1189, +0.0406]
- lineament_between_candidate_and_nearest_well: +0.0003 [-0.0427, +0.0278]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik_mapseis minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0053 [-0.1170, +0.0715]
- lineament_between_candidate_and_nearest_well: +0.0529 [+0.0002, +0.0634] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
