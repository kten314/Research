# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.113 | 0.420 | 0.166 | 0.954 | 0.94 | 169/330 | 31.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapblk): Brier 0.0922, ECE 0.0911, reservoir fraction 0.101.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 59 | 0.01 | 0.02 |
| 0.1-0.2 | 28 | 0.17 | 0.00 |
| 0.2-0.3 | 21 | 0.25 | 0.00 |
| 0.3-0.4 | 53 | 0.34 | 0.04 |
| 0.4-0.5 | 18 | 0.44 | 0.11 |
| 0.5-0.6 | 61 | 0.51 | 0.21 |
| 0.6-0.7 | 10 | 0.68 | 0.70 |
| 0.7-0.8 | 6 | 0.75 | 0.67 |
| 0.8-0.9 | 10 | 0.82 | 0.80 |
| 0.9-1.0 | 64 | 1.00 | 0.94 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0179 [-0.0609, +0.0593]
- lineament_between_candidate_and_nearest_well: +0.0169 [+0.0018, +0.0256] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**ik_mapblk minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0164 [-0.0711, +0.0844]
- lineament_between_candidate_and_nearest_well: +0.0128 [-0.0208, +0.0227]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
