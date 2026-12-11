# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.081 | 0.730 | 0.091 | 0.952 | 0.78 | 81/273 | 9.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapseisblk): Brier 0.0605, ECE 0.0641, reservoir fraction 0.035.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 151 | 0.00 | 0.00 |
| 0.1-0.2 | 11 | 0.16 | 0.00 |
| 0.2-0.3 | 10 | 0.25 | 0.00 |
| 0.3-0.4 | 20 | 0.32 | 0.20 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.5-0.6 | 5 | 0.54 | 0.80 |
| 0.6-0.7 | 1 | 0.69 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 12 | 0.84 | 0.75 |
| 0.9-1.0 | 59 | 1.00 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0579 [+0.0000, +0.1285]
- lineament_between_candidate_and_nearest_well: +0.0097 [-0.0039, +0.0213]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**ik_mapseisblk minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0417 [-0.0031, +0.1072]
- lineament_between_candidate_and_nearest_well: +0.0163 [-0.0078, +0.0384]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
