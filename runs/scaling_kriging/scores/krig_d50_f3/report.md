# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.120 | 0.402 | 0.121 | 0.927 | 0.72 | 34/302 | 34.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapblk): Brier 0.0425, ECE 0.0424, reservoir fraction 0.036.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 183 | 0.01 | 0.02 |
| 0.1-0.2 | 20 | 0.16 | 0.30 |
| 0.2-0.3 | 11 | 0.25 | 0.73 |
| 0.3-0.4 | 54 | 0.35 | 0.69 |
| 0.4-0.5 | 14 | 0.44 | 0.57 |
| 0.5-0.6 | 7 | 0.54 | 1.00 |
| 0.6-0.7 | 7 | 0.65 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.88 | 1.00 |
| 0.9-1.0 | 2 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0318 [+0.0004, +0.1232] *
- lineament_between_candidate_and_nearest_well: +0.0002 [-0.0484, +0.0362]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik_mapblk minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0122 [-0.0015, +0.0456]
- lineament_between_candidate_and_nearest_well: +0.0314 [-0.0114, +0.0687]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
