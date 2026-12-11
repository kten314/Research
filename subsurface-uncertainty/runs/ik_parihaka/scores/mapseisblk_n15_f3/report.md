# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.167 | 0.906 | 0.156 | 0.828 | 0.63 | 30/302 | 40.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapseisblk): Brier 0.0480, ECE 0.0528, reservoir fraction 0.036.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 191 | 0.00 | 0.08 |
| 0.1-0.2 | 41 | 0.14 | 0.61 |
| 0.2-0.3 | 8 | 0.25 | 0.38 |
| 0.3-0.4 | 32 | 0.33 | 0.56 |
| 0.4-0.5 | 9 | 0.44 | 0.33 |
| 0.5-0.6 | 11 | 0.52 | 0.73 |
| 0.6-0.7 | 4 | 0.67 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 4 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0504 [+0.0028, +0.1800] *
- lineament_between_candidate_and_nearest_well: -0.0111 [-0.0702, +0.0336]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik_mapseisblk minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0308 [+0.0015, +0.1029] *
- lineament_between_candidate_and_nearest_well: +0.0200 [-0.0140, +0.0487]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
