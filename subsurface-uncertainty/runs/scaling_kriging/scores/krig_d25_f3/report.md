# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.150 | 1.549 | 0.149 | 0.797 | 0.75 | 58/302 | 28.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapblk): Brier 0.0562, ECE 0.0587, reservoir fraction 0.036.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 213 | 0.00 | 0.12 |
| 0.1-0.2 | 6 | 0.17 | 0.33 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.33 | 0.65 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 12 | 0.52 | 0.67 |
| 0.6-0.7 | 1 | 0.69 | 0.00 |
| 0.7-0.8 | 4 | 0.75 | 0.75 |
| 0.8-0.9 | 3 | 0.81 | 0.33 |
| 0.9-1.0 | 35 | 1.00 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0581 [+0.0001, +0.2159] *
- lineament_between_candidate_and_nearest_well: +0.0001 [-0.0340, +0.0306]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik_mapblk minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0385 [-0.0018, +0.1356]
- lineament_between_candidate_and_nearest_well: +0.0312 [-0.0170, +0.0665]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
