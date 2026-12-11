# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_map | 0.187 | 0.645 | 0.109 | 0.671 | 0.40 | 16/302 | 48.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_map): Brier 0.0534, ECE 0.0623, reservoir fraction 0.036.

Reliability (ik_map):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 83 | 0.01 | 0.05 |
| 0.1-0.2 | 108 | 0.18 | 0.39 |
| 0.2-0.3 | 33 | 0.25 | 0.21 |
| 0.3-0.4 | 62 | 0.34 | 0.35 |
| 0.4-0.5 | 11 | 0.44 | 0.18 |
| 0.5-0.6 | 4 | 0.53 | 1.00 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_map** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0546 [+0.0091, +0.1206] *
- lineament_between_candidate_and_nearest_well: -0.0171 [-0.0671, +0.0355]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik_map minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0350 [+0.0260, +0.0426] *
- lineament_between_candidate_and_nearest_well: +0.0141 [-0.0138, +0.0407]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
