# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.329 | 3.197 | 0.374 | 0.852 | 1.00 | 242/330 | 58.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapblk): Brier 0.1084, ECE 0.1074, reservoir fraction 0.101.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 87 | 0.00 | 0.00 |
| 0.1-0.2 | 1 | 0.12 | 0.00 |
| 0.5-0.6 | 13 | 0.54 | 0.00 |
| 0.6-0.7 | 30 | 0.69 | 0.00 |
| 0.7-0.8 | 18 | 0.75 | 0.00 |
| 0.8-0.9 | 12 | 0.85 | 0.00 |
| 0.9-1.0 | 169 | 1.00 | 0.57 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1654 [-0.0000, +0.3776]
- lineament_between_candidate_and_nearest_well: -0.0082 [-0.0459, +0.0386]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**ik_mapblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1621 [-0.0213, +0.3755]
- lineament_between_candidate_and_nearest_well: -0.0095 [-0.0489, +0.0389]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
