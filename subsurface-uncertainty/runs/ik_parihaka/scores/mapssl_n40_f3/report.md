# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.088 | 0.326 | 0.065 | 0.944 | 0.78 | 78/302 | 21.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapssl): Brier 0.0511, ECE 0.0534, reservoir fraction 0.036.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 184 | 0.00 | 0.02 |
| 0.1-0.2 | 9 | 0.17 | 0.22 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 28 | 0.35 | 0.64 |
| 0.4-0.5 | 9 | 0.44 | 0.56 |
| 0.5-0.6 | 13 | 0.52 | 0.69 |
| 0.6-0.7 | 18 | 0.63 | 0.67 |
| 0.7-0.8 | 4 | 0.75 | 0.50 |
| 0.8-0.9 | 14 | 0.85 | 0.93 |
| 0.9-1.0 | 20 | 0.98 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0097 [-0.0894, +0.0450]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0353, +0.0166]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ik_mapssl minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0053 [-0.0773, +0.0666]
- lineament_between_candidate_and_nearest_well: +0.0495 [-0.0017, +0.0665]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
