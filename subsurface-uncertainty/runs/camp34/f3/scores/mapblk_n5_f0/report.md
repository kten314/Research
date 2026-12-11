# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.231 | 3.188 | 0.231 | 0.500 | 0.50 | 0/338 | 46.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.231 | 3.188 | 0.231 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.231 | 3.188 | 0.231 | 0.500 | 0.50 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapblk): Brier 0.0374, ECE 0.0383, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 338 | 0.00 | 0.23 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1329 [-0.1184, +0.2502]
- lineament_between_candidate_and_nearest_well: +0.0317 [+0.0006, +0.0776] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1329 [-0.1184, +0.2502]
- lineament_between_candidate_and_nearest_well: +0.0317 [+0.0006, +0.0776] *

**ik_mapblk minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
