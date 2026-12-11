# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.099 | 0.926 | 0.100 | 0.934 | 0.76 | 70/273 | 15.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapblk): Brier 0.0701, ECE 0.0748, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 183 | 0.00 | 0.01 |
| 0.1-0.2 | 18 | 0.12 | 0.56 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 1 | 0.31 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 0.60 |
| 0.8-0.9 | 4 | 0.84 | 1.00 |
| 0.9-1.0 | 61 | 1.00 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0532 [+0.0000, +0.1064]
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0587, +0.0427]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**ik_mapblk minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0437 [-0.0101, +0.0906]
- lineament_between_candidate_and_nearest_well: -0.0015 [-0.0555, +0.0382]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
