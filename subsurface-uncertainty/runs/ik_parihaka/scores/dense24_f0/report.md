# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 689 (dense).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_dense | 0.019 | 0.260 | 0.019 | 0.988 | 0.92 | 63/266 | 2.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.017 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.082 | 0.865 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_dense): Brier 0.0341, ECE 0.0347, reservoir fraction 0.035.

Reliability (ik_dense):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.00 | 0.00 |
| 0.9-1.0 | 63 | 1.00 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_dense** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0089 [+0.0000, +0.0375]
- lineament_between_candidate_and_nearest_well: +0.0003 [-0.0021, +0.0092]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0217 [+0.0024, +0.0784] *
- lineament_between_candidate_and_nearest_well: -0.0449 [-0.0760, +0.0033]

**ik_dense minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0129 [-0.0492, +0.0045]
- lineament_between_candidate_and_nearest_well: +0.0452 [-0.0033, +0.0750]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
