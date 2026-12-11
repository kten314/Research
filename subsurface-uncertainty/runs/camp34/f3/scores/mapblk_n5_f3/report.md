# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.105 | 0.319 | 0.156 | 0.930 | 1.00 | 173/330 | 38.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapblk): Brier 0.0786, ECE 0.0667, reservoir fraction 0.101.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 88 | 0.00 | 0.00 |
| 0.3-0.4 | 69 | 0.38 | 0.12 |
| 0.4-0.5 | 100 | 0.44 | 0.16 |
| 0.5-0.6 | 6 | 0.54 | 1.00 |
| 0.6-0.7 | 2 | 0.69 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 59 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0825 [-0.1261, +0.1263]
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0114, +0.0450]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**ik_mapblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1300 [-0.2322, +0.4739]
- lineament_between_candidate_and_nearest_well: -0.0500 [-0.0682, +0.0027]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
