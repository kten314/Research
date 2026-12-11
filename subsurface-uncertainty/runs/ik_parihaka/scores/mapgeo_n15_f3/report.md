# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapgeo | 0.169 | 0.476 | 0.128 | 0.752 | 0.35 | 61/302 | 51.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapgeo): Brier 0.0574, ECE 0.0644, reservoir fraction 0.036.

Reliability (ik_mapgeo):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 114 | 0.01 | 0.03 |
| 0.1-0.2 | 40 | 0.18 | 0.38 |
| 0.2-0.3 | 24 | 0.25 | 0.29 |
| 0.3-0.4 | 63 | 0.33 | 0.56 |
| 0.4-0.5 | 19 | 0.44 | 0.21 |
| 0.5-0.6 | 34 | 0.51 | 0.29 |
| 0.6-0.7 | 4 | 0.66 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapgeo** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0456 [+0.0111, +0.1303] *
- lineament_between_candidate_and_nearest_well: -0.0191 [-0.0530, +0.0081]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik_mapgeo minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0260 [+0.0102, +0.0537] *
- lineament_between_candidate_and_nearest_well: +0.0120 [-0.0430, +0.0588]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
